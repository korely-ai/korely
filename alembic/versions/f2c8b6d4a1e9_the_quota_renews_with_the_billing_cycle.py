"""the Cloud's quota renews with the account's own period, not the calendar month

Revision ID: f2c8b6d4a1e9
Revises: a3d7f9c1e5b2
Create Date: 2026-12-06 12:00:00

Since 1.0.44 (the founder's decision of 6 Dec 2026) an account's writes,
queries and top-ups are counted per usage period of its own
(hosted/quotas.period): its Polar subscription's billing cycle, else a month
from the moment it was made. Until now they were counted per UTC calendar
month (`month`, YYYYMM).

- `hosted_accounts.period_start` (the anchor of the account's monthly
  periods, or Polar's current_period_start) and `period_end` (Polar's
  current_period_end, empty here). Every existing account is anchored on its
  `created_at`; a paid one gets Polar's period from its next subscription
  event, or from the daily reconciliation.
- `hosted_usage_months` and `hosted_topups` are keyed by the start of the
  period (`period_start`) instead of `month`. Each row of a past month is
  keyed by the 1st of its month, UTC (history, kept 13 months as before).
  The rows of THIS month go to the period each account is in at migration
  time, which ends after now: this month's counts and top-ups stay counted,
  once, until the account's period ends. A tenant with no hosted account
  keeps calendar months (quotas.CALENDAR), so its row of this month is keyed
  by the 1st, as its past ones.

The account's current period is the one quotas.period_at gives, computed
here in SQL, in UTC: anchor + k months, PostgreSQL clamping the day to the
end of a shorter month as quotas.add_months does. That key can meet no row
of a past month: a period holding now starts after the 1st of last month,
and starts on a 1st only when that 1st is this month's.

The tables are small (one row per account and month, one per top-up); every
statement runs in one transaction under e5c9a2f7d3b1's bounded lock waits
(`with_the_lock`), as a3d7f9c1e5b2 does.

The downgrade gives back `month`, the UTC month of each period's start,
summing two periods of one account that start in the same month (a period
of before the migration and the one after it, say).
"""
import importlib.util
import os

import sqlalchemy as sa
from alembic import op

revision = "f2c8b6d4a1e9"
down_revision = "a3d7f9c1e5b2"
branch_labels = None
depends_on = None

_USAGE_PK = "hosted_usage_months_pkey"
_TOPUP_INDEX_BEFORE = "idx_hosted_topups_tenant_month"
_TOPUP_INDEX = "idx_hosted_topups_tenant_period"

# The start of the monthly period from `anchor` that holds now(), as
# quotas._months_from computes it: k whole months, one fewer when the k-th
# is still to come. In UTC (SET LOCAL TimeZone below), so a month is added
# to the UTC day and time, as Python adds it.
_K = ("((extract(year FROM now()) - extract(year FROM {a})) * 12 "
      "+ extract(month FROM now()) - extract(month FROM {a}))::int")
_CURRENT_START = ("CASE WHEN {a} + make_interval(months => " + _K + ") > now() "
                  "THEN {a} + make_interval(months => " + _K + " - 1) "
                  "ELSE {a} + make_interval(months => " + _K + ") END")


def _with_the_lock(conn, do) -> None:
    """e5c9a2f7d3b1's `with_the_lock`, the one helper of the bounded lock
    waits, loaded from its file (a migration's module is not importable by
    name)."""
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location(
        "e5c9a2f7d3b1", os.path.join(here, "e5c9a2f7d3b1_a_long_memory_has_a_vector_for_each_window.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.with_the_lock(conn, do)


def upgrade() -> None:
    def change() -> None:
        op.execute("SET LOCAL TimeZone = 'UTC'")
        op.add_column("hosted_accounts", sa.Column("period_start", sa.DateTime(timezone=True),
                                                   nullable=False, server_default=sa.func.now()))
        op.add_column("hosted_accounts", sa.Column("period_end", sa.DateTime(timezone=True),
                                                   nullable=True))
        op.execute("UPDATE hosted_accounts SET period_start = created_at")
        for table in ("hosted_usage_months", "hosted_topups"):
            op.add_column(table, sa.Column("period_start", sa.DateTime(timezone=True), nullable=True))
            op.execute(f"UPDATE {table} SET period_start = to_timestamp(month || '01', 'YYYYMMDD')")
            current = _CURRENT_START.format(a="a.period_start")
            op.execute(f"UPDATE {table} t SET period_start = {current} FROM hosted_accounts a "
                       f"WHERE a.tenant_id = t.tenant_id AND t.month = to_char(now(), 'YYYYMM')")
            op.alter_column(table, "period_start", nullable=False)
        op.drop_constraint(_USAGE_PK, "hosted_usage_months", type_="primary")
        op.create_primary_key(_USAGE_PK, "hosted_usage_months", ["tenant_id", "period_start"])
        op.drop_column("hosted_usage_months", "month")
        op.drop_index(_TOPUP_INDEX_BEFORE, table_name="hosted_topups")
        op.drop_column("hosted_topups", "month")
        op.create_index(_TOPUP_INDEX, "hosted_topups", ["tenant_id", "period_start"])

    _with_the_lock(op.get_bind(), change)


def downgrade() -> None:
    def change() -> None:
        op.execute("SET LOCAL TimeZone = 'UTC'")
        for table in ("hosted_usage_months", "hosted_topups"):
            op.add_column(table, sa.Column("month", sa.String(6), nullable=True))
            op.execute(f"UPDATE {table} SET month = to_char(period_start, 'YYYYMM')")
            op.alter_column(table, "month", nullable=False)
        # Two periods of one account that start in one month become one row.
        op.execute("CREATE TEMPORARY TABLE _usage_by_month ON COMMIT DROP AS "
                   "SELECT tenant_id, month, sum(writes)::int AS writes, "
                   "sum(queries)::int AS queries FROM hosted_usage_months "
                   "GROUP BY tenant_id, month")
        op.execute("DELETE FROM hosted_usage_months")
        op.drop_constraint(_USAGE_PK, "hosted_usage_months", type_="primary")
        op.drop_column("hosted_usage_months", "period_start")
        op.execute("INSERT INTO hosted_usage_months (tenant_id, month, writes, queries) "
                   "SELECT tenant_id, month, writes, queries FROM _usage_by_month")
        op.create_primary_key(_USAGE_PK, "hosted_usage_months", ["tenant_id", "month"])
        op.drop_index(_TOPUP_INDEX, table_name="hosted_topups")
        op.drop_column("hosted_topups", "period_start")
        op.create_index(_TOPUP_INDEX_BEFORE, "hosted_topups", ["tenant_id", "month"])
        op.drop_column("hosted_accounts", "period_end")
        op.drop_column("hosted_accounts", "period_start")

    _with_the_lock(op.get_bind(), change)
