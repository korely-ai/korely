# Changelog

Releases of Korely Agent, newest first. Each entry says what changes for
somebody upgrading from the release before it: what to do before and after,
and what the store will answer differently.

Korely Agent's public history starts at 1.0.2; the releases before it were private.

## 1.0.45

### Before and after upgrading

- **Before: nothing to do.** Two settings are new, both unset by default, and an install that does not
  set them sends and answers exactly as 1.0.44: `OPENROUTER_PROVIDER`
  (OpenRouter's `provider` object in JSON: which hosts may run the writer's
  calls) and `OPENROUTER_REASONING` (OpenRouter's `reasoning` object, for a
  model that is not a gpt-oss). They are read only when the writer's address
  is OpenRouter's, from `.env` or from the Models page; any other host gets
  neither. A line that is not a JSON object, or a `provider` object without
  `allow_fallbacks` as a JSON boolean, stops the service at start, with the
  name of the setting: OpenRouter's own default is `true`, so a pinned host
  that is down would otherwise hand the writes to another host.
- **After: each call to OpenRouter with `OPENROUTER_PROVIDER` set logs, at
  INFO, the name of the host that answered** (`[llm] OpenRouter host for
  <model>: <host>`), never a word of the call. The object is sent as written:
  `allow_fallbacks` stays what you wrote. See [install](docs/guide/install.md)
  and [limits](docs/guide/limits.md) (a pinned host that cannot answer stops
  the writes).
- No migration, no change to the API's answers.

### Security

- Who can read or write what does not change. With `OPENROUTER_PROVIDER`
  set, the memories' text goes only to the hosts it allows
  (`"allow_fallbacks": false`); unset, OpenRouter picks the host as before.

## 1.0.44

On an install of one's own nothing changes but the README: every other change
of this release is the Cloud's, below.

### Before and after upgrading

- **Before and after: nothing to do on an install of one's own.** No answer
  of its API changes and no setting is new there. One migration runs
  (`f2c8b6d4a1e9`): it changes only the Cloud's own tables
  (`hosted_accounts`, `hosted_usage_months`, `hosted_topups`), which are
  empty on an install of one's own, so it changes no row there.

### Security

- Who can read or write what does not change on an install of one's own.

### README: a memory that lasts from one session to the next

- **Before and after: nothing to do.** The README's top section now shows
  what Korely is for: an agent saves as it goes, and a new session, with no
  memory of its own, reads it back. It has a new diagram
  (`docs/assets/between-sessions.svg`, drawn from
  `docs/assets/diagrams/between-sessions.excalidraw` by
  `scripts/make_diagrams.sh`) and the new-session recording, which was further
  down. The diagram and recording of several agents sharing one memory are no
  longer on the README (the files stay in `docs/assets`). The README also
  carries the badge of the MCP server's Glama listing.

## 1.0.43

On an install of one's own nothing changes: every change of this release is
the Cloud's, below.

### Before and after upgrading

- **Before and after: nothing to do on an install of one's own.** No answer
  of its API changes, no setting is new there, and no migration of its own
  tables runs.

### Security

- Who can read or write what does not change on an install of one's own:
  no code it runs changes.

## 1.0.42

The operator's vocabulary runs from the shell (`manage reclassify-relations`
and `review-vocabulary`) are recorded under the stage `operator`, as the
other review runs are. The 1.0.8 entry says where its changes were
published. On the Cloud, a budget notification from Google pulls its brake
only once the budget is spent, the links of the account emails can open
a page of the dashboard, and the Cloud sends those emails itself, in
Korely's words.

### Before and after upgrading

- **After: `manage reclassify-relations` and `manage review-vocabulary`
  record their model calls under the stage `operator`**, as `review-subjects`
  and `review-objects` do since 1.0.41: on an install of one's own the Model
  usage page lists them under `operator`, where up to 1.0.41 they were
  `predicates`; on the Cloud the Plan page's "Model use by project" leaves
  them out, where up to 1.0.41 it counted them as the account's use (tested
  through the command, with `--apply`): the two runs 1.0.41 still counted
  are now out of the account's use, like the other two. Rows written before
  the upgrade keep their stage. Nothing to do before.
- **The 1.0.8 entry now starts by saying that 1.0.8 was not published in
  the public repository and that its changes are part of 1.0.9.** No answer
  of the API changes; nothing to do.

### Security

- Who can read or write what does not change. The two commands still run
  only from the operator's shell, on the accounts named; only the stage
  their calls are recorded under changes, and the rows still hold counts
  and the model's name, never the text of a memory or a fact.

## 1.0.41

Every rule of the engine that depends on the model now goes to the whole
gpt-oss family, read from the model's name by one rule for every host; an
`EXTRACTION_PROVIDER` Korely does not know stops the start with the writers
it accepts; the model's usage is counted project by project, on the Model
usage page and in a CSV export, adding up to the account's totals.

On the Cloud, the trial's requests and write requests a minute count the
last 60 seconds as they slide, not the clock's minute, and the day's cap of
sign-ups tells the Cloud's operator when it refuses one. An install of one's own
answers as before.

In a memory with no end user (a team's memory, an agent's notes), one
agent's write no longer closes another agent's fact: the judge weighs a new
fact only against the facts of the same `agent_id`, as Mem0 does. It is a
product decision (26 Nov 2026), not a result of a paper: its
sources are Mem0's documentation and a commit of Mem0's code (cited in
`memory_core/owner.py`).

### Before and after upgrading

- **Before: read your `EXTRACTION_PROVIDER` line.** It must be `gemini`,
  `mistral`, empty, or absent; spaces and letter case no longer matter.
  Until 1.0.40 any other value (`openai`, `scaleway`, a typo) was read as
  Gemini, and `Mistral` or ` mistral ` as Gemini too. From 1.0.41 such a
  line stops every process that reads the settings (the API at its start)
  with
  `EXTRACTION_PROVIDER names a writer Korely does not know: it is gemini or
  mistral (...)`, without repeating the line; and `Mistral`, `MISTRAL` or
  ` mistral ` now select the OpenAI-compatible door at `MISTRAL_API_BASE`,
  where 1.0.40 wrote with Gemini: if that is not what you want, set
  `gemini` or remove the line. The line is read even when a writer was
  chosen on the Models page.
- **Before: one migration, a3d7f9c1e5b2.** It adds `agent_llm_usage.project_id`
  (nullable, no default, a foreign key to `agent_projects` with ON DELETE
  SET NULL), with a bounded wait for its lock, and builds the index
  `idx_llm_usage_tenant_project_ts` with a plain CREATE INDEX, all in one
  transaction: the table is locked from the column to the commit, so every
  model call's cost row, and every read of the table, waits for the whole
  migration. Measured on the Mac's test Postgres on 26 Nov 2026 (the
  skeptic's run): about 1.0 s on 2 million rows. The table keeps
  `LLM_USAGE_RETENTION_DAYS` (400 by default); a larger one takes longer.
  No row is filed again: the calls made before have no project. The
  downgrade drops the index, the constraint and the column.
- **After: a gpt-oss writer of any size gets the extraction rules.** The
  3.1 rules (states, the faithful observation) and the past-event switch
  of memory_core 6.19.0 went only to a model named after the gpt-oss-120b
  weights; they now go to every model whose name, in Unicode's NFKC form and
  without letter case, has `gpt-oss` at the start of a word (`gpt-oss-20b`, `openai/gpt-oss-20b:nitro`,
  `gpt-oss:20b`, a model served as `gpt-oss`, `gpt-oss-safeguard-20b`), as
  the least reasoning already did. The rules were measured on gpt-oss-120b
  only; another size gets them unmeasured. A gpt-oss-120b, Gemini and every
  other family write as before. That change is not memory_core's.
- **After: `GET /admin/usage` answers `by_project`**, one entry per project
  (`project_id`, `name`, calls, tokens, cost), and `GET /admin/usage/export`
  answers the same window as a CSV file, one row per project and model
  (`project_id,project,model,calls,prompt_tokens,completion_tokens,
  cached_tokens,cost,currency`). Their calls and tokens add up to the
  account's totals exactly, their costs approximately (each one is rounded
  on its own, to the millionth, and the page says so): the
  calls made for the whole account (the vocabulary of its relations, a read
  across every project, an operator's run) and every call made before the
  upgrade are the entry with a null project. The dashboard's Model usage
  page shows them under By project, with a Download CSV button. A project
  deleted hands its cost rows to the Default project, as it hands its
  memories (`delete_project` counts them in `costs`). The Home card and the
  sidebar line still count the whole account. On the Cloud both routes
  answer 404, as `/admin/usage` always did.
- For the trial's minute: nothing to do, no setting. A ceiling that slides counts in
  rows of a window type of its own (`~min`, keyed by the second), never in
  the clock's minute's (`minute`); the limiter's hourly purge takes them
  two hours on, as every other row. `RATE_LIMIT_PER_MINUTE` still counts the
  clock's minute.
- **memory_core goes from 6.27.0 to 6.28.1** (no migration of its own,
  no new setting): 6.28.0 (minor:
  `owner.judged_within_its_agent`, `owner.same_agent_rows`, and
  `worker._new_for_the_batch` carries each fact's `agent_id`) and 6.28.1
  (text only: the rule's source said plainly, and comments that pointed
  at internal notes say their reason in their own words).
- **After: what the store answers differently.** Only for writes with no
  `user_id`. Two agents of a team that write two values of one thing keep
  both open, each in its own namespace: `agent_id=agent-a` on a read now
  gets agent-a's own value where until 1.0.40 it got none (closed by
  agent-b's fact, which it does not read); a read without `agent_id` shows
  both, each fact with its writer in `GET /v1/facts`. The same holds for the
  write's own judge, the batched judge of an extraction, a fact posted
  directly, the late judgement of a vector, and what keeps a fact closed
  after a forget or an erasure (below). Facts closed by another agent
  before the upgrade stay closed; nothing is judged again.
- **What was measured, all of it** (closings labelled by hand; the rule
  removes a pair from the judge's candidates, so these are counts of the
  pairs that can no longer meet, not runs of the new code, which could
  still close another candidate):
  - a team's memory of 43 notes written with agent ids, three runs of
    25 Nov 2026 (Gemini 3.1 Flash-Lite as writer and judge, on 1.0.39-dev
    and a branch of it): 5 of the 16 closings were between two agents, all
    5 wrong, and they can no longer happen; the right closings (1 per run)
    were inside one agent and stay;
  - the same team's memory reloaded from 105 notes on 7 Nov 2026 (1.0.12):
    32 closings, 22 of them between two agents: 13 wrong, 3 harmless, and
    6 right ones (a newer Cloud version told by one agent closing the older
    versions another agent wrote, a rule of 5 Nov replacing one of 1 Nov),
    which this rule loses. Most of those 6 joined two spellings of a
    subject ("Cloud", "Korely Cloud") that memory_core 6.9.0 already keeps
    apart;
  - the same 43 notes with gpt-oss-120b (OpenRouter) as writer and judge,
    on 26 Nov 2026, the code before and after and a run of the judge alone
    as a placebo: unreadable. 15 to 20 of the 43 notes ended in error in
    every arm, on vocabulary answers the engine could not read, and no arm
    made a single closing, so the run says neither better nor worse.
- **Two choices, the safer of each pair** (the rule was decided on
  26 Nov 2026, these two were left to the engine):
  - *A write with no `agent_id` and no `user_id`* (the project's memory
    with no end user, what an assistant writes over MCP without ids) is a
    namespace of its own: its facts are weighed only against other facts
    with no `agent_id`, never against an agent's, and an agent's write never
    closes them. The other choice, weighing it against every agent as
    before, would let a write that names nobody close a fact no read of that
    agent could see changed.
  - *An end user's facts* (`user_id` given, with any `agent_id` or none)
    are weighed as before, against the facts of every agent of that end
    user: what the end user says is theirs whichever agent heard it (Mem0
    attributes a fact to whoever stated it, "a record carries `user_id` or
    `agent_id`, not both"), and narrowing would leave two values of one
    person open in a read with no agent filter. LongMemEval and LoCoMo
    write with a `user_id`: their answers do not change.
- **The price**, in docs/guide/limits.md: a change one agent learns stays
  unknown to the other agent's namespace until that agent writes it; in a
  team's memory a read without `agent_id` can show two values of one thing.
  A link between two subjects (`manage review-subjects`, off by default)
  now unites them inside one agent's facts only.
- **The give-back after a forget follows the same wall** (the review of
  26 Nov 2026): with no `user_id`, a fact closed by its own agent's later
  fact comes back when that fact is forgotten or erased, even if another
  agent holds another value of the same thing. Until then another agent's
  value kept it closed: agent a wrote Paris, agent b Rome, a's Zanzibar
  closed a's Paris, and forgetting a's Zanzibar left a with no value at
  all. With a `user_id`, every agent of that end user is read as before.
- **After, on the Cloud: `GET /hosted/usage/projects`** (a key with
  `admin`, or the signed-in person; `days` 1 to 400, 30 by default) answers
  the account's model calls and tokens project by project, numbers only:
  `totals` and `by_project` (`project_id`, `name`, `calls`,
  `prompt_tokens`, `completion_tokens`, `cached_tokens`), with no cost, no
  currency and no model, a product decision of 26 Nov 2026. The
  projects add up to `totals` exactly; the calls of no project are the
  entry with a null `project_id`; the review runs an operator starts on
  the account from the shell (`manage review-subjects`, `review-objects`)
  are left out, as the service's work, every call of them: the judge, the
  vocabulary and the vectors they reach are recorded under the stage
  `operator` too, where 1.0.40 kept their own stage (`contradiction`,
  `predicates`, `embedding`), so on an install of one's own the Model usage
  page now lists those calls under `operator`. `manage reclassify-relations`
  and `review-vocabulary` are still the vocabulary's (`predicates`) and
  count. The Plan page shows them
  under "Model use by project". The plan still counts writes and reads,
  not these calls. Nothing to do before or after.

### Security

- Who can read or write what does not change. The export is an operator's
  route (`admin` scope), of one account, and answers 404 on the Cloud like
  the report. The Cloud's `GET /hosted/usage/projects` reads one account's
  rows (its id from the key or the sign-in, never from the request), and a
  project's name only among that account's projects: a row naming another
  account's project shows no name. It says no cost and no model. A project's name that a spreadsheet would read as a formula
  (starting with `=`, `+`, `-`, `@`, a tab or a carriage return) is written
  after a quote (OWASP, "CSV Injection"). A cost row names a project, never
  an end user, and goes with the account when it closes (its project
  cleared with its agent and memory).
- The refusal of an unknown `EXTRACTION_PROVIDER` never repeats the line
  (`hide_input_in_errors`): a key pasted there by mistake does not reach
  the log.
- The trial's ceilings can no longer be doubled across the turn of the
  clock's minute: 40 requests or 10 write requests in about a second from
  one account on trial, and with many such accounts, twice the load and
  the model spend the trial was meant to allow at that moment. The other
  ceilings (a paid plan's windows, `RATE_LIMIT_PER_MINUTE` on an install of
  one's own) still count the clock's windows.
- A flood of `korely init` that fills the day's cap no longer goes unseen:
  the Cloud's operator hears of it the same day, without the callers' addresses in
  the email.

### Limits

- The by-project grouping holds from the upgrade on; it is not measured on
  a large account. A call made for several projects at once is filed under
  none. The Cloud shows its accounts calls and tokens by project, never
  their cost, and has no CSV export.
- No benchmark was run for the gpt-oss family: the rules on gpt-oss-20b
  and the other sizes are a decision, not a measure.
- A ceiling that slides is counted to the second: a request leaves the
  window 60 seconds after the beginning of the second it arrived in, up to
  a second before 60 seconds after the request itself. Its `Retry-After` is
  at most the window (60 s), also with the clock set back.
- A ceiling slides for at most two hours (`rate_limit.KEPT`, how long the
  hourly purge keeps the limiter's rows): a longer window is refused
  (ValueError), since its rows would be purged before they leave it. A
  plan's day still counts the clock's day.
- Tested with the database and threads (`tests/test_rate_limit_slides.py`
  and the Cloud's own tests), not under real traffic nor on the Cloud.

### Dashboard

- **The Memory Graph's help says how a closed fact is drawn.** The help box
  said "a dashed line is a closed fact", while the 2D view draws a closed
  fact as a fainter line (no dash), the 3D view as a thinner one, and the
  legend under the graph already said "closed (fainter)". The help now says
  "a fainter line is a closed fact (in 3D, a thinner one)". Nothing to do
  before or after upgrading; no answer of the API changes.

## 1.0.40

The background workers take the accounts in turn and no longer wait for an
account's erasure; a fact posted with a relation of one or two letters is
refused; revoked API keys are counted and, after the trail's retention,
deleted. The judge no longer reads one kind of value as another, an answer
of the wrong shape from the writer gets a second try, and so does an answer
whose only facts the engine's filters refused; a name declared for an end
user holds in every agent namespace of that end user.

On the Cloud, a restore erases again an account made by `korely init` that
had been merged into another account which the person then closed; that
change needs no migration and no setting.

A fact posted directly can say which fact it replaces; one account's slow
webhook names no longer make the other accounts' lookups wait out their
deadline.

A context block read with no end user (a team's or an agent's memory) opens
with a note that no longer calls its facts "a profile of the user"; the
block and `GET /v1/profile` read one rule for a fact about the end user; a
burst of memories gets its vectors pass after pass; an inline extraction
cut by a restart goes back to the queue at the next drain, and a drain no
longer extracts a memory another drain took since.

### Before and after upgrading

- **Before: nothing to do by hand.** No new setting. memory_core goes
  from 6.21.2 to 6.27.0: 6.21.3 and 6.21.4 (patches: its reaper skips
  locked rows, and its docstring says why without a paper), 6.22.0 to
  6.25.0 (minor versions, below), 6.25.1 and 6.25.2 (text only: a word
  of the 6.21.0 entry, a comment of `identity`), 6.26.0 and 6.27.0
  (minor, below). Two migrations: b7e3f1a9c2d4, two
  indexes (`audit_events.api_key_id`, `agent_batch_jobs.api_key_id`), each
  built with a plain CREATE INDEX, so writes to those tables wait while it
  builds; the build time on a large trail is not measured; then c4e9a7d2b5f8,
  a nullable column `agent_batch_jobs.claimed_by` with no default, which
  changes no row. A job left 'processing' by the release before is still
  given back by the clock (`DRAIN_STALE_MINUTES`), as that release would
  have. The downgrade drops the column.
- **After: a client that posts facts with a relation such as "is", "è" or
  "ha" gets a 422** `relation_says_nothing` from `POST /v1/facts`, and from
  `PATCH /v1/facts/{id}` when the correction gives such a relation; nothing
  is written. Give a relation that says what it is (`has_license`, `costs`,
  `works_at`). Facts already stored under the relation `unknown` stay as
  they are.
- **After: an account with 1,000 keys counting the ones revoked in the last
  400 days** gets the 409 `too_many_keys` it got at 100 live keys, with a
  message that says when a revoked key leaves the count. The first hourly
  purge after the upgrade deletes the keys revoked longer ago than
  `AUDIT_RETENTION_DAYS` (400 by default), 100 a transaction, except a key
  with a `/v1/batch` job not finished, which stays until the job has ended:
  they no longer appear in `GET /admin/keys`. With `AUDIT_RETENTION_DAYS=0`
  (the trail kept for ever) no key is deleted and every revoked key counts
  toward the 1,000.
- **After: `POST /v1/users/{id}/names` takes any `user_id` of at most 200
  characters** (6.24.0): an email address, a number, `auth0|abc`, a UUID that
  begins with a digit; until 1.0.39 such an id answered 422 and its person
  stayed two subjects. A longer `user_id` answers 422 "a name can be declared
  for a user_id of at most 200 characters" (the width of the columns that
  hold it as a canonical name; it was a 500). Declare the names now if you
  had given up; the name itself is checked as before.
- **After: a fact posted with a `valid_from` of a day and no time wins that
  day** (`POST /v1/facts`, `korely add-fact --valid-from 2026-11-06`): a fact
  of the same subject and relation that began later that same UTC day, which
  the judge says it contradicts, now closes where it began, as on a tie;
  until 1.0.39 it stayed true and the fact posted was filed as history. It
  works the same when what is posted is the older news (an import dated by
  its day). A start with a time, a fact of another UTC day, and a statement
  in the past close as before. No memory_core
  change (services/facts).
- **After: one more model call where an answer was unusable** (6.23.0,
  below); a right answer costs what it cost.
- **memory_core 6.25.0** (minor, no migration of its own, no new setting).
  After: a
  name declared with `POST /v1/users/{id}/names` and no `agent_id` holds in
  every agent namespace of that end user, and the facts the agents already
  wrote follow it at once (until 1.0.39 only the end user's own memory read
  it, so a second agent's "Marta" stayed another subject beside the
  `user_id`). A name an agent's memory declares itself for somebody else
  still wins in that memory. A name pointed by hand at somebody else
  (`POST /admin/aliases`), or removed (`DELETE /admin/aliases/{id}`), takes
  the agents' facts with it too; two facts a declared name merged stay one
  after it is removed. Only declared names follow the person into the
  agents' memories: a rename the engine learned from a memory stays that
  memory's. Declare the names of your end users with no
  `agent_id` to get it. The same version holds a rule that keeps the person
  and any other subject apart in the judge's candidates once a name is
  declared (`candidates.about_the_subject(the_person=)`): measured on 25 Nov
  2026 it lost one right closing and removed no wrong one, so it is off
  (`services/facts/contradiction._DECLARED_PERSON`) and the product answers
  as before.
- **Closing an account files one more proof for each account a claim had
  merged into it** (`hosted_erasures`, outside the cascade): the merged
  account's id, the same moment and door as the closed account's, no
  digest (it had no login) and no rows of its own (they are counted in the
  closed account's proof). `manage erasures-export` writes it as one more
  `close` record. Up to 1.0.39 the merged ids lived only on the closed
  account's row (`tenants.merged_tenant_ids`), which the close deletes.
- **A restore erases that account again.** When the dump is older than the
  merge it holds the merged account apart, on trial, with the agent's
  memories and its keys working; `manage erasures-replay` now erases it
  again from its own proof, whether or not the dump also holds the closed
  account, and counts it with the closes made again. Its keys then answer
  401, and a claim of one of them 404. Up to 1.0.39 the restore brought it
  back on its own, with the data the person had closed (the "Still open"
  of 1.0.39).
- **Closes made before upgrading are not covered.** A close made by 1.0.39
  or earlier filed no proof for the accounts merged into it, and nothing
  left in the database names them: a restore from a dump older than such
  a merge still brings the merged account back on its own. A dump taken
  after the merge does not hold it.
- **After: `POST /v1/facts` takes `replaces`**, the id of a current fact
  the new one takes the place of. A client that does not send it gets the
  answers of before. One that sends it can now get a 404 `not_found` (a
  fact this key cannot reach), a 422 `invalid_request` (another end user's
  or agent's fact, a new fact not `current`, or one beginning before the
  fact it replaces; a start given as a day is the same moment as any
  start of that UTC day, so the fact it replaces closes at its own start)
  or a 409 `fact_not_current` (the fact is history), with nothing written.
  Until 1.0.39 the field was refused as unknown (422).
- **After: a webhook create or enable can answer 400 "host could not be
  resolved now"** while every one of the server's name-lookup threads is
  under way: try again in a few seconds. A delivery that meets it makes no
  attempt: it keeps its attempts and its endpoint's count of failures, and
  is due again 5 s later (`last_error` "not attempted: ...").
- **After: two writes that close the same fact at once** (two `PATCH
  /v1/facts/{id}`, or two `POST /v1/facts` with the same `replaces`) no
  longer both succeed: the second answers 409 `fact_not_current`, with
  `current_fact_id`, and writes nothing. Until 1.0.39 the second of two
  corrections at once did not wait for the first and checked a fact the
  first was closing (seen in a test with two sessions).
- **After: a write the database rolled back to break a deadlock** (SQLSTATE
  40P01) answers 503 `unavailable` with `Retry-After`, on REST and on the
  MCP, as a lock waited on too long already did; it answered 500. The
  server does not retry it: retry it yourself after `Retry-After`.
- **memory_core 6.26.0** (minor, no migration of its own, no new
  setting). Nothing to do before. After: **one more model call per window of a memory whose
  answer declared facts and kept none.** The filters refuse a fact whose
  subject or object is not written in the memory (a place translated into
  another script, "Osaka" for 大阪) or whose value the rules refuse (a bare
  number, a code identifier, an invented date). Until 1.0.39 that memory
  ended `done` with no fact and no error (`manage reextract --empty` found
  it); now the writer is asked once more with the reason, and its second
  answer is kept only when it keeps a fact. Memories already filed that way
  stay as they are: run `manage reextract --empty` to read them again. An
  answer with one fact kept, or with none declared, costs what it cost.

- **After: a context block read with no `user_id` opens with another
  note.** `GET /v1/context`, the MCP's context tool and `korely context`
  without an end user (a team's memory, an agent's notes) begin with "The
  facts below sum up what this memory holds; the memories are the source of
  truth, as written or summed up", and ask the reader to apply "the stated
  preferences, decisions, habits and constraints"; until 1.0.39 they began
  "a compact profile of the user; the memories are the verbatim source of
  truth" and spoke of "the user's stated preferences". The note is 719
  bytes against 723, so the block packs as before; its `stable` and
  `stable_hash` change, so a client's prompt cache of such reads starts
  again once. A read with a `user_id` keeps the note of before, byte for
  byte, the one the benchmarks measured. Checked on a copy of one team's memory (760 notes, 2,870 facts, the
  local vectors, no model; 26 Nov 2026): the blocks of twenty questions of
  known answer held the answer of the same 9, 16 and 18 at 400, 800 and
  1,500 tokens as with the note of before, and 54 of the 60 blocks showed
  the same memories. How a model answers from the new words is not
  measured.
- **After: a fact typed `self` reads "The user" in the context block**
  (memory_core 6.27.0), as `GET /v1/profile` already listed it first as the
  end user's: until 1.0.39 a fact posted as `{"subject": "Max",
  "subject_type": "self", "user_id": "maria"}` was the profile's first fact
  about her and "- Max lives_in Rome" in her block. A subject written as the
  end user's id in another case ("Maria" for `maria`) reads "The user" too,
  as the profile read it. Extraction never gives `self`: a block of
  extracted facts changes only where a label is the end user's id in
  another case, and none of the benchmarks' is.
- **After (`WRITE_ASYNC=false` only): an inline extraction cut by a
  restart goes back to the queue at the next drain** of any process,
  instead of staying 'processing' for `drain_stale_minutes` (15): the claim
  a write makes for its own extraction now carries its process's key, as
  the drain's claims have since 1.0.22. With the default `WRITE_ASYNC=true`
  nothing changes.
- **After: a burst of memories gets its vectors pass after pass.** A pass
  of the vector worker that gave all its `vector_drain_limit` rows (50)
  their vector starts the next one at once instead of 30 seconds later, as
  a part's pass and the facts drain already did. Measured once each with the stand-in writer of
  `scripts/two_processes.sh` on a laptop (26 Nov 2026): 400 memories over
  two processes in 8 to 10 seconds, 356 of them stored with no vector, had
  their last vector 129 seconds after the last write against 203 with
  1.0.39's code; the first minute of it is the wait every missed vector
  has before its first retry, unchanged. A pass that missed
  a vector waits as before.
- **After: a drain no longer extracts a memory another drain took since**
  (memory_core 6.27.0, `worker.drain_one(when=)`): the facts drain works a
  memory only under the claim time it claimed it with. A memory given back
  (the reaper, or a process read as ended while its lock session was cut)
  and claimed again elsewhere is left to its new holder with no model
  call; until 1.0.39 it cost one more extraction and two more passes of the
  judge (one write was kept, never a wrong fact). A memory so skipped, or
  skipped as edited or forgotten meanwhile, asked no model, so it no longer
  ends the rest of a region whose writer had refused.
- **After: a block whose memories carry no relative time is 210 bytes
  lighter on its line about dates**, and spends them on its memories (below;
  no memory_core change, no setting).
- **After: `/admin` with no credential, or with a dashboard session that is
  no longer live, answers 401 with its reason**, as every other door:
  `Invalid or missing API key: send it in the header Authorization: Bearer
  ...` or `...: no live session matches it (unknown, signed out or
  expired); sign in again at ...`. Up to 1.0.39 it was `Invalid or missing
  API key` alone. The code (`invalid_key`) and the status are the same.
- **After: a setting refused at start no longer writes its value back**
  (`KORELY_MODE`, `EMBEDDING_PROVIDER`, `VOCABULARY_MODEL`): the error
  names the line and what it accepts, never its text; pydantic's
  `input_value` is hidden too.
- **After, with `TRUST_AUTH_HEADER` set and the Caddy of docker-compose.yml:
  nobody is signed in by that header any more until you put your gateway
  in the Caddyfile.** The shipped Caddyfile now removes that header from
  every request at the door. Put your gateway's `forward_auth ... {
  copy_headers <the header> }` in place of the line `request_header
  -{$TRUST_AUTH_HEADER:...}`, or, behind a gateway of your own in front of
  this Caddy, remove the line (`.env.example` says it). Without
  `TRUST_AUTH_HEADER` nothing changes.
- **After: a call to a model that the provider's address redirects is
  refused at the new address**: the key goes to the configured host only.
  A `MISTRAL_API_BASE` or a Models page address that redirects (an `http`
  address answered by its `https`, an old path) now fails where it used to
  follow the redirect: write the final address.
- **After: an answer of a model cut on the wire** (`IncompleteRead`, a
  status line that does not read) is asked again, twice at most, like a
  connection refused; up to 1.0.39 it was raised at once and counted as the
  memory's failure. The provider may bill a call it answered, so such a
  call may be billed twice, as with the providers' SDKs.
- **After, for a folder `install.sh` made:** a new install by `install.sh`
  now downloads `deploy/backup.sh` and `deploy/restore.sh` with the other
  files of the release, executable, as the [Backups](docs/guide/operations.md#backups)
  section names them; until 1.0.39 such a folder had neither. The upgrade
  steps of `docs/guide/operations.md` ("An install made by install.sh") now
  read the release's list of files from the tag's own `install.sh`, so an
  upgrade from 1.0.39 brings the two scripts too, and stop before anything
  changes when that `install.sh` lacks the sha256 of one of them; the copy
  kept for the way back holds the files the folder had.

### What is different

- **One turn between accounts for every worker.** The webhook round, the
  facts drain, the batch worker and each queue of the vector drain take the
  accounts with work in turn, the one served longest ago first, and an
  account new to the queue joins at the end (core/threads.Rotation; deficit
  round robin, Shreedhar and Varghese, SIGCOMM 1995). With `n` accounts
  waiting and `k` served a round, each is served within `ceil(n / k)`
  rounds. Until 1.0.39, past the size of one claim, the facts drain chose by
  the event time a client sends (an import dated years back took every
  place), the vector drain took the 50 accounts with the oldest due row,
  the batch worker the oldest jobs past 50 accounts, and the webhook round
  rotated from the last account it claimed, though the claims past the free
  threads went back unstarted (with 30 accounts and slow receivers, 21 of
  them had no attempt started in 10 rounds). The webhook round counts an
  account served when an attempt of its round started, and the facts drain
  when a group of it started, its groups started in the order of the turn;
  an account chosen with nothing the claim can take (every row of it
  resting after a failure, or held by another process) spends its
  turn and goes to the end. With fewer accounts waiting than the facts
  drain's claim holds, their shares add up to the claim (one more for the
  first of the turn; an account that had it is served after the others, so
  the extra place moves round, the credit of deficit round robin), so the
  claim's cut by event time drops nobody: with
  19 accounts and a claim of 20, the first version of this branch left
  nine accounts dated now without a memory in two claims. Inside an account
  the order is the one of before (the facts drain: the earliest event
  first). The turn lives in the worker's process: a restart starts it again
  in id order, and two worker processes each keep their own.
- **The workers no longer wait for an account's erasure.** A project's
  erasure holds the rows it erases until its one commit. The facts drain's
  reaper (memory_core 6.21.3) and its give-back of an ended process's
  claims, the batch worker's read of a job's item and its reaper, the
  webhook round's give-back and its drop of deliveries to a disabled
  endpoint now skip such a row (`SKIP LOCKED`); the vector drain's write
  and the batch worker's give-back of a job wait 5 seconds at most for it
  (`threads.worker_lock_deadline`, the requests' `LOCK_WAIT_SECONDS`). The
  row is taken at a later round, or erased; a batch job held so goes back
  to the queue without being filed as failed. Until 1.0.39 each waited,
  for every account, until the erasure committed.
- **A project's erasure reads each trail row that holds a key's list once.**
  The trail rows that recorded a key's or a consent's list of end users are
  read once per erasure, whatever the number of ids, and their entries
  looked up; until 1.0.39 they were found with one pattern per id, 500
  patterns on every trail row for every 500 ids. In the test the statements
  that read those rows bind as many values for 2,000 ids as for 400 (until
  1.0.39: 817 for 400 ids, 3,043 for 2,000).
- **A relation of one or two letters is refused** (above). The store's own
  reading of the relation decides (`canonicalize_predicate`, the form the
  fact would be stored under), the same for every script: one or two
  letters of a script with capitals name no relation; one or two
  characters of a script without (Chinese, Japanese) are written as before.
  The MCP's correction and the operator's screen refuse it the same way.
- **Revoked keys are counted and purged** (above), connected apps' keys
  included in the purge, not in the count.
- **A single-valued relation is told to the judge only on the value it was
  learned on** (memory_core 6.22.0). The tag "[single-valued for values like:
  X]" no longer follows the new fact, and follows an existing fact only when
  its value is X. Before, "Maria prefers email over Slack" closed "Maria
  prefers a concise monthly summary": the tag learned on a cadence was
  printed after a channel. Measured with Gemini 3.1 Flash-Lite on 25 Nov
  2026: wrong closings among preferences 7 in 3 runs before, 0 after; the 50
  implicit-change cases 46 of 48 before and after; chains of three values
  the same as before; LoCoMo conversation 26 no new closing and one wrong
  closing of before gone. Not measured with gpt-oss-120b (the European
  writer) in a way that can be read.
- **An answer of the wrong shape is asked for once more** (memory_core
  6.23.0): an extraction answer without its list of facts, or a judge's
  answer without its list, is asked again once with the reason; a second
  wrong answer files the memory `error` as before. Measured on 25 Nov 2026 on
  the 15 memories a test with gpt-oss-120b had left in `error`: 14 and 14
  written in two runs, against 12 with 1.0.38. An unreadable vote of the
  relation vocabulary, and a batched judge answer that leaves out some new
  facts, still file the memory `error`.
- **`replaces` on a direct fact.** "LoCoMo has_score 86.9%" posted beside
  "LoCoMo has_score 93.6%" left both true when the contradiction judge did
  not close the old one (Korely Cloud 1.0.11, 6 Nov 2026). With `replaces`
  the fact named is closed where the new one begins, `invalidated_by` the
  new fact, kept in the history and named in `invalidated`, with its
  `fact.invalidated` webhook, whatever the judge says. It must be a fact of
  the key's project with the same `user_id` and `agent_id`, still current.
  The same triple, still true, is the fact restated and closes nothing. The
  closing is the one `PATCH /v1/facts/{id}` does (one helper for both).
  The write's row in the trail (`facts:create`) carries `facts_closed` and
  the id it `replaces`, never the text. The 409 says which fact to name
  instead. Not on the MCP, whose way to replace a fact by its id stays
  `korely_correct_fact`; the SDKs and the CLI do not send the field yet.
- **A correction and a `replaces` check the fact they close when they
  close it.** The fact is locked only then, after the write's model calls
  (the vocabulary, the judge), and read again: changed since the write
  first read it (closed by another write, forgotten, its end moved), the
  write is rolled back and answers 409. A forget or a worker no longer
  waits for a write's model calls to reach that fact (tested with two
  sessions). The row the write lands on (a fact already true it restates)
  is locked with the one it closes, in the order of their ids, and must be
  as the write left it. Two writes swapping two values (each posting the
  other's value with `replaces`) each closed the fact the other restated,
  both answered 201 and no value was left true. Now one value always stays
  true: sent truly at the same moment, one answers 201 and the other the
  503 above (the database breaks the deadlock that the reconfirmation
  inside memory_core makes); the other answers 409 `fact_not_current`
  only when the first is already committing. A fact true now with an end
  still ahead, or one this write's own judge closes, is not a change made
  meanwhile. A fact deleted while the write ran (an erasure) is a 404 with
  nothing written, not a 500.
- **Webhook name lookups: 64 threads, taken at once or refused.** Every
  lookup still waits at most 5 s, through the system resolver (so
  /etc/hosts and the search domains of the install still hold), and still
  holds one of its account's 4 lookups until the resolver gives up. It now
  starts on one of the server's 64 lookup threads at once, or is refused at
  once when all 64 are under way; until 1.0.39 it queued for one of 32, so
  eight accounts whose names never answered, each at its 4, held them all
  and every other account's lookup waited out its 5 s and failed. Now it
  takes 16 such accounts, and then the others are refused at once instead
  of waiting, and their deliveries make no attempt and spend none (tested
  with a resolver that never answers; not measured with a real slow DNS).
- **A memory whose only facts the filters refused is read once more**
  (memory_core 6.26.0). Measured on 26 Nov 2026 with gpt-oss-120b through
  OpenRouter (the Cloud's US path; the European path is the same model at
  another provider, not measured): the first memory of the two first-person
  cases in Japanese and Chinese, five people each, kept its fact 10 times in
  10, against 3 in 10 before; the second memory 9 in 10 against 0 in 9 (the
  tenth an empty answer); four cases in German, Spanish, Portuguese and
  French answered exactly as before. These runs, and the price told twice
  below, were replayed on the branch from the extraction answers the writer
  had given to the code of 1.0.39 (saved answers): only the new calls, the
  judge and, for the price, the relation vocabulary were live. A
  move told in the past ("先月、福岡に引っ越しました") is still filed as a
  past event that does not close the old city: that is the past-tense limit,
  not this one. The price told twice (Northwind, 50 then 55 euros) gave 20
  right in 30: no memory ended done with no fact and the second try never
  fired there; in five the judge left the 50 open, in four the relation
  vocabulary's vote was unusable and the memory went to `error`, one answer
  was empty. Those are not fixed by this release. A second call that checks
  each fact of an agent's notes (its holder, direction, sense and time) was
  built and measured on 60 notes of a team of agents the same day and is not
  in this release: with the same model it agreed with the extraction 228
  times in 230 and changed no time.
- **A snippet never ends on half a character.** The `snippet` of a search,
  the text of an MCP `korely_search` result, the memory text of the
  operator's audit screen and the previous memories the writer reads were
  cut at 280 code points (300 for the writer's), so a memory with an emoji
  of several code points, a flag or a letter with a combining accent at the
  cut ended on a lone joiner or a letter without its accent. They are now
  cut back to where a character as a reader sees it ends, as the context
  block already was (`services/graphemes.py`): never longer than before, at
  most 2 or 3 code points shorter when such a character sits at the cut. A
  first character that alone holds more than 280 code points is shown by
  its first 279 and `…` (U+2026), never an empty snippet.
- **A webhook URL whose host is not a valid name is a 400, not a 500.** A
  host with an empty label (`hooks..example.com`) or a label over 63
  characters made the resolver raise UnicodeError, which nothing caught.
  It is now refused as an unsafe URL, the 400 of `POST /admin/webhooks`
  for an address it refuses, with "host is not a valid name".
- **`scripts/dump_openapi.py --public` refuses a tree that is not a
  release** (`1.0.40-dev`): the site's spec printed `-dev` and was
  corrected by hand at every release. Dump it from the tag; `--draft`
  makes one from a -dev tree for a page still in work.
- **The line under the memories' heading says only what the block holds**
  (services/context.py; no memory_core change). The sentence on the times
  in brackets ("next month [June 2023]") comes only when a memory the block
  shows carries such a time; the sentence on the day in front of each
  memory comes whenever a memory is shown. Until 1.0.39 the whole line,
  290 bytes, came with every memory. A block of an agent's notes, which
  rarely carry a relative time, gains 210 bytes for its memories: at 400
  tokens about one memory more. Measured on 26 Nov 2026 without a reader,
  on a local copy of a team's memory (760 notes, 2,870 facts, the Cloud's
  blocks reproduced at 400 and 800 tokens: 9 and 16 of 20 there and here):
  the twenty questions of known answer, 9 of 20 answered in the block at
  400 tokens before, 12 after (3 won, none lost); 16 and 18 at 800 and
  1,500 tokens, the same questions, before and after; the newest note asked
  by its topic in the block 1 time in 20 at 400 tokens before, 7 after. A
  block that shows a memory with a relative time before any cut is the
  block of before, byte for byte (57 of the 80 blocks of the benchmarks'
  shape; at 2,000 and 4,000 tokens every changed one differs by the line
  alone). Not measured with a reader. Nothing to do before or after.
- **A provider is known by its host.** `MISTRAL_API_BASE` written
  `https://OpenRouter.ai/...` gets OpenRouter's reasoning field, and an
  address that only holds `openrouter.ai` or `api.openai.com` in another
  host's name or in its path does not (the host name, without letter case,
  RFC 3986 section 3.2.2; the same in `scripts/bench_locomo.py`).
- **`manage issue-key`, `create-tenant` and `revoke-key` file the key's
  creation and revocation in the key's project**, as the dashboard and an
  admin key do since 1.0.12, so `GET /v1/audit` with a key of that project
  shows them.
- **The old secret's refusal says what it refuses**:
  `previous_secret_cannot_manage_keys` now reads "it may not revoke a key or
  hand the key's account to someone else, and this call would"; it said it
  "does nothing that would end or change a key", while an erasure with it
  of one of the end users of a key confined to several rewrites that key's
  list (as the guide says).
- **A `/v1/batch` import interrupted by a restart resumes at the next pass.**
  The worker's claim of a job now carries the key its process holds in the
  database (services/holder.py), as the facts drain's claim of a memory has
  since 1.0.22. A job left 'processing' by a process that has ended (a
  deploy, a restart, a crash) goes back to the queue at the next pass of any
  process, where until 1.0.39 it waited `DRAIN_STALE_MINUTES` (15 by
  default) and its import stood still. A job of a live process is left, and
  a pass that finds its job claimed since by another pass writes nothing
  more on it. A process whose own lock session was cut gives back nothing
  until it takes its key again. Tested with a key no session holds and with
  a key another session holds; not measured with a real deploy.
- **`/health` keeps when a writer's trouble began.** `writers.<region>.since`
  is the first refusal of the trouble, also when one memory went through in
  between and the writer was refused again within 30 minutes (the longest
  rest of the drain); until 1.0.39 one memory that went through started the
  count again, and `since` read later than the trouble began. A writer that
  answers for 30 minutes with no refusal has a new `since` at its next
  refusal. The rest itself is unchanged: a memory that goes through ends it.
- **The dashboard's Requests list shows one row per call**, as its totals
  count it: two lists of 50 end users made with an admin key were 100 rows
  under a total of 2. `GET /admin/requests` answers one row per call with
  `end_users` (how many end users it touched) and `user_id` only when it
  was one; `total` is the calls listed. The list reads the summary's
  window, `days` (1 to 400, 30 by default), as the summary beside it does.
- **The graph's card names what the node is.** Its first word is the
  node's type (person, org, place; entity or value when the fact gave
  none), and the family of most of its facts is said as that ("Mostly
  other facts", beside its colour). It was the family alone, so a customer
  whose facts were written by hand read "OTHER".
- **API Keys says that it lists the whole account's keys**, under the
  project each reads, marks the group of the project picked in the
  switcher, and, when that project has no key yet, says so above the
  list. Nothing changes in what a key can read.
- **Contrast.** The grey of the labels is a little darker in the light
  theme (4.43:1 to 4.76:1 on grey chips), a filled blue button under the
  mouse turns darker in the light theme and lighter in the dark one
  instead of fading (4.36:1 and 4.22:1 before), the Default badge and a
  write on the Requests page write in the text colour on their blue tint
  (4.28:1 and 3.99:1 on the dark card before), and a revoked key's row is
  grey instead of half transparent (1.9-3.3:1 before). Measured on the
  theme's colours (WCAG 2.2, 4.5:1), not on screenshots.
- **No answer names the proxy.** `deploy/Caddyfile` takes away the
  `Via: 1.1 Caddy` header that the reverse proxy of caddy:2.11.9-alpine adds
  to every answer, as it already took away `Server` (tried on that image on
  26 Nov 2026: with `-Via` the header is gone; 2.8.4 added none). After
  upgrading, reload Caddy so it reads the new file.
- **A write that a deletion meets right after its commit answers what it
  wrote.** Creating or renaming a project, archiving or unarchiving it,
  creating an operator or a session, a key, its rotation, a batch job, a
  webhook endpoint, its new secret or its reactivation, a name declared for
  an end user (`POST /v1/users/{user_id}/names`) and an alias made on the
  dashboard (`POST /admin/aliases`) read their row back after the commit; a deletion of that row committed in between made the request
  answer 500 after the write had happened, and a client retries a 500. They
  now read it before the commit, as a memory's write has since 1.0.22
  (each of them tested by deleting its row in the commit's own hook; two
  scans hold the code to it).
- `alembic upgrade ... --sql` now writes the SQL of the migration of the
  windows' table (e5c9a2f7d3b1) and of the two that use its lock helper:
  the dry reading before a deploy stopped there, because the migration asked
  the database for its lock timeout and opened a savepoint.

### Security

- Who can read or write what does not change. The purge deletes only keys
  revoked longer ago than the trail is kept, and never one with a batch job
  the worker will still touch (being worked, or pending or failed with an
  attempt left: `batch.unfinished`, the one condition the Cloud's agent cap
  reads too, which until now also counted a pending job with every attempt
  spent): the job's link to its key is how the worker knows the key
  no longer writes, and a link set NULL reads as a job queued before keys
  were recorded, imported as before (the review of 25 Nov 2026 found it on
  the first version of this branch). Every trail row such a key acted in is
  older than its revocation, so already purged; the OAuth tokens of a key
  go with it (CASCADE), as before.
- An erasure is as complete as before: a row a worker skips is erased by
  the erasure that holds it, or taken at a later round.
- No change to who can read or write what, and nothing new leaves the
  install. A name declared for an end user stays in that end user's memory
  (a review of 25 Nov 2026 found no fact that went from one end user to
  another). The call asked again (6.23.0) goes
  to the same writer, with the same key, in the same region; its log lines
  carry ids and counts, never the memory's words.
- A restore no longer brings back, with its keys working, an account
  merged into another that the person then closed (for closes made from
  1.0.40 on).
- **One account's slow webhook names no longer delay every other
  account's lookups** (audit of 27 Oct 2026, P2): the lookups' threads are
  taken at once or refused, as above. A webhook's address is still looked
  up once per check and the delivery still connects only to an address the
  check approved: the protection against requests to private networks is
  unchanged.
- **`replaces` reaches only what the key can reach**: a fact of another
  project, or of another end user under a key confined to its end users,
  is the same 404 as an unknown id, so the field tells no one which ids
  exist; a whole-project key naming another end user's or agent's fact gets
  a 422 and nothing is written.
- No change to who can read or write what, and nothing new leaves the
  install: the second extraction call (6.26.0) goes to the same writer, with
  the same key, in the same region, with the same memory. The reason added to
  the prompt is the engine's own sentence, never the memory's or the
  answer's words, and its log line carries a count of facts only.
- The line on the dates (above): no change to keys, scopes, walls between
  end users or projects, logs or the audit trail; the block holds the
  memories it could hold before, read with the same walls.
- **The shipped Caddy removes the sign-in header** that `TRUST_AUTH_HEADER`
  names (above): with it on and the stock Caddyfile, a client that sent
  the header was signed in as the operator it named (the review of 5 Nov
  2026). Checked with `caddy adapt` and `caddy validate` on the image the
  compose file names; the Cloud refuses `TRUST_AUTH_HEADER` at start, as
  before.
- **A model provider's key is not sent on to the address of a redirect**
  (an unredirected header, `Request.add_unredirected_header`): up to 1.0.39
  urllib followed a 301, 302 or 303 and copied the `Authorization` header to
  whatever host it named. The calls of the writer, of the decisions model
  and of the Models page's list of models; tested with two servers on the
  loopback. google-genai (httpx) follows no redirect.
- **An admin act that makes a credential reads the secret that let it in
  where it writes**: making a key, rotating a key (the answer carries the
  new secret), a webhook (and switching one back on), and
  closing an account made by `korely init` hold the key's row (`FOR KEY
  SHARE`; `FOR UPDATE` for a key rotating itself) and answer 403
  `previous_secret_has_no_admin` when
  the owner's rotation committed after the door; a rotation that comes after
  waits for the act. An erasure that would revoke a key does the same (403
  `previous_secret_cannot_manage_keys` for any secret that is not the one
  in force, after one rotation or two), so it no longer revokes a key its
  owner had just rotated. The order is tested with two database
  connections and a lock timeout. The other admin acts (revoking a key,
  deleting a webhook or a project, the facts and aliases) still read the
  secret at the door only: one request already let in may finish after a
  rotation, and change what it was let in to change; they hand back no
  secret.
- **Refused settings are not printed**, so a key pasted on the wrong line
  of `.env` does not reach the container's log (above).

### Limits

- Not measured on a real install with many accounts: the turns and the
  skipped rows are proven by tests that drive the rounds by hand, with
  another database session holding the rows as an erasure does.
- Still open: `getaddrinfo` has no deadline of its own, so a webhook name
  that never answers holds its lookup thread until the system resolver
  gives up (the known issue in `docs/guide/limits.md`); a memory has no
  `replaces`: what a memory states still needs the judge, or `PATCH` by id.
- The note of a block read with no `user_id` is checked on the blocks
  alone, not with a model that reads them. The note of an end user's block
  still calls every memory "the verbatim source of truth" while after the
  fifth a memory is shown by its observation: its words are the ones the
  benchmarks measured, and wait for a measure with a reader
  (`docs/guide/limits.md`).
- A read right after a write still does not say that a fact is being
  extracted; how to say it (a field's name and shape, what the SDK does) is
  not decided yet.
- Not done: on an OpenAI-compatible host, a reasoning model other than
  gpt-oss and OpenAI's own still reasons at its default (for example a
  Gemini model through OpenRouter): asking it for less changes what the
  writer writes, and needs a measure with the real model first.

## 1.0.39

A project archived from the dashboard can be brought back from it, an
archived project takes no webhook, and comments and a test made true; on
the Cloud, a restore keeps the merge of an init account. Nothing in the
database or a setting changes.

### Before and after upgrading

- **Nothing to do.** No migration, no new setting, no row rewritten; memory_core
  is unchanged.
- **The Projects page shows the archived projects**, dimmed and marked
  Archived, each with an Unarchive button where a live project has Archive.
  The button calls `POST /admin/projects/{id}/unarchive`, a route there since
  0.1.19 that the screen never called. Up to 1.0.38 the screen read
  only the live projects, so a project archived from it vanished from it,
  and only an admin key brought it back. Archive's question now says that
  Unarchive brings it back. The project switcher, the keys and the webhooks
  still offer the live projects only, and a row of an archived project read
  under "All projects" now shows its project's name. The Webhooks page
  names an endpoint's archived project by its name, not "a deleted project".
- **`POST /admin/webhooks` refuses an archived project**: 409
  `project_archived`, the answer a key gets there. Up to 1.0.38 the endpoint
  was made, on a project the screen does not offer. Unarchive the project
  first, or choose another. Endpoints made before stay as they are.

### What is different

- **Comments only:** `services/context.py` and `services/context_experiments.py`
  said that a memory whose facts are all superseded is left out of the block,
  and called the two switches "bench-only": both are on since 0.1.23, and
  such a memory stays, marked "(true when said, changed later)". No code
  changes.
- **A timing test runs alone:** `test_another_account_is_served_promptly_during_the_burst`
  times two requests under 1 s beside a burst of threads and failed under
  load from parallel neighbours; it is marked `serial`, with the reason
  beside it. The threshold is the same.
- **Left out of the entry of 1.0.38, shipped in it:** the Playground says
  what it does. The Home page's card called it a place to "store and
  recall memories live"; the page only reads: it shows what an agent's key
  gets back for a question, and memories are written by the agent with its
  key. Since 1.0.38 the card says "Ask a question and see exactly what your
  agent retrieves", and a search that finds nothing says that the agent
  writes the memories with its key and links to the Install page; up to
  1.0.37 it said "Store some memories first" with no way to learn how.
  Nothing of it changes in 1.0.39.

### Security

- No change to who can read or write what; an archived project takes no
  webhook, as it takes no key. Unarchive is the route of
  before, with its admin checks and its line in the audit trail; the
  trial's 429 names no key and no account, only the step that ends the
  trial.

## 1.0.38

An answer the writer cuts at its ceiling of output tokens no longer leaves
a memory without facts at its first try.

### Before and after upgrading

- **Nothing to do.** No migration, no new setting, no route answers
  differently, and memory_core is not touched. Memories already in `error`
  stay there: `manage reextract` puts them back in the queue, as before.

### What is different

- **A cut answer is asked again with twice the room.** When the provider
  says that an answer of the write (the extraction, the relation
  vocabulary, the judge) stopped at its ceiling of output tokens, in its own
  field (`finish_reason: "length"` on OpenAI-compatible hosts such as
  OpenRouter and Scaleway, `MAX_TOKENS` on Gemini), the call is asked once
  more with twice the room: 16,384 tokens instead of 8,192 for the
  extraction and the judge, 4,096 instead of 2,048 for the vocabulary. The
  text of an answer never decides it, with one exception the other way: a
  cut answer that is whole JSON all the same (a closed object followed by
  blank lines up to the ceiling, which JSON mode sometimes writes) is kept
  and not asked again. A cut answer has written its whole room, so the
  second call costs up to twice the first. The doubling is not measured
  with a real writer.
- **Cut again, the memory waits instead of failing.** It goes back to the
  queue (`processing` on `GET /v1/memories/{id}` and `GET /v1/events`), the
  next pass of the drain tries it again, and the fifth try in a row cut at
  the ceiling files it `error`, which `manage status` counts and
  `manage reextract` puts back. Its region does not rest for it, because
  the writer answered. Until 1.0.37 the first cut answer filed it `error`
  for good. In a test of 90 memories written over months (24 Nov 2026,
  gpt-oss-120b through OpenRouter as the writer) 15 ended in `error` with no
  facts; in 10 of them a call of the write had stopped at its ceiling. The
  other 5 failed for another reason, which this change does not reach.
- **The log says it, by numbers.** Two WARNING lines per call asked again:
  one for the cut answer (`[llm] <model> stopped its answer at the ceiling
  of 8192 output tokens (8192 counted)`) and one for the new ask (`[llm]
  asking once more with room for 16384 output tokens`), a third when the
  second answer is cut too; one INFO line when a cut answer is kept as
  whole JSON; one WARNING per memory sent back (`[agent_facts] memory <id>:
  the writer's answer stopped at its output ceiling (try 2 of 5): it waits
  for the next pass, the region does not rest`) and one ERROR when the
  fifth files it. `/health` keeps saying the writer works: it answered.

### Security

- No change to who can read or write what, and nothing new leaves the
  install: the call asked again goes to the same writer, with the same key,
  in the same region. The log lines carry ids, model names and token
  counts, never the memory's words.

### Limits

- **The worst case costs up to fifteen times the ceiling per call.** Every
  call of the write (each 6,000-character window of the extraction, the
  vocabulary, the judge) can take three times its ceiling on each try (the
  ceiling, then twice it), and a memory has up to five tries. Measured with
  a scripted writer that cuts every answer: a memory of 16,000 characters
  (three windows) made 30 calls and was given 368,640 output tokens of
  ceiling before it was filed `error`; until 1.0.37 the same memory made one
  call of 8,192 and was filed at once.
- The count of tries is kept in the memory of the process, as the count of
  timeouts: a restart sets it back to zero, so each restart can give a
  memory up to five more tries.
- The context block does not say that a memory it shows has no facts
  because of an `error`; the memory's `status` says it.

## 1.0.37

What the alias review of 1.0.36 was measured with, the model Jev, and what
leaves your server if you turn it on. Nothing in the API, the database or a
setting changes.

### Before and after upgrading

- **Nothing to do.** No migration, no new setting, no row rewritten, and the
  answers of every route are those of 1.0.36. memory_core goes from 6.21.0
  to 6.21.2: comments and descriptions only; no code, no prompt and no
  printed line of the engine changes.
- **One message of `manage review-subjects` reads differently.** A run with
  `--all` is refused, as before (it asks one account at a time,
  `--tenant`). The refusal says that a run sends the names and facts of that
  account, and up to 240 characters of the memory's words around each name,
  to the decisions model (`typesafe/jev-1.13`) through OpenRouter, services
  that the privacy notice of whoever installs must name among its
  processors. The exit code is the same, 1, and `--all --dry-run` still runs
  and calls no model.

### What is different

- **The alias review was measured with the model Jev.** The unions that
  `manage review-subjects` proposes (memory_core 6.20.0, off by default)
  were measured on 23 Nov 2026 with the model Jev of TypeSafe AI, reached
  through OpenRouter and its decisions API (`typesafe/jev-1.13`). The series
  was written blind, before the run: 600 pairs of names, of which 487
  reached the model. What it showed: 0 wrong unions of 281 pairs of
  different things (at most 1.35 in 100 at 95%), and 196 of 206 true unions
  found with the worse of two answers (95.1%, lower bound 91.3%). The rules
  written before the run were checked on those 281 pairs: the plan asked for
  at least 300 pairs of different things and for at most 1.3 wrong unions
  in 100; 281 came, with at most 1.35 in 100 at 95%.
  **What it did not measure.** The model was given the names and two facts
  of each side, written as two sentences, and not the text around the name;
  the code sends up to 8 facts of each side, written as triples (subject,
  relation, object), and also up to 240 characters of the memory's own
  words around each name, so the measure covers neither the longer list of
  facts nor that text. It had no pairs of names with no hint at all (an
  acronym with no fact that says what it stands for), one candidate in each
  question and not four, and no memory of your own. Nothing is turned on by
  it: the review is still off.
- **What leaves your server if you turn it on.** The switch is a constant
  of the code, and `manage review-subjects` is refused while it is off
  unless you pass `--while-off`. A model is asked only when you set
  `OPENROUTER_API_KEY` and run it with `--out`, and never for a project of
  the Europe region. Then, for each name compared, its text, up to 8 of its
  open facts and up to 240 characters of the memory's words around it go to
  OpenRouter and to TypeSafe AI. That text is what your users wrote and can
  hold personal data. Name both providers among the providers in your own
  privacy notice and check that you have the agreements you need with each.
  The dry run (`--dry-run`) calls no model and sends nothing. The guide says
  the same in [limits](docs/guide/limits.md) and [api](docs/guide/api.md).
- Test data, comments and one message of `manage` read more clearly; none
  of it changes how the product answers.

### Security

- No change to who can read or write what. What the alias review sends out
  of an install is what it was in 1.0.36: with the review off, nothing; with
  it on, what the paragraph above lists.

## 1.0.36

An MCP session opened with a key that holds `admin` is told that such a key
should not be in an MCP client, and the OpenAPI description of
`memories_left_out` says what the block does. A name in any script
(Devanagari, Thai, Hebrew with its points, Arabic with its vowels) is a
name for an alias, a declared name and a link of two objects (memory_core
6.21.0). A memory with no end user can be told that two of its subjects
are one thing ("Cloud di Korely" and "Korely Cloud"), by a review the
operator runs, off by default (memory_core 6.20.0); nothing changes for
anybody who does not turn it on.

### Before and after upgrading

- **One migration** (a9d4c7e2f1b6): a column `scope` on
  `agent_object_links` ("memory" for every link written before, "wall" for
  a link between two subjects) and an empty table
  `agent_fact_closure_links`. It takes the locks of a new foreign key on
  `agent_facts` and `agent_object_links` for a moment, with the bounded
  waits of 1.0.33. The downgrade refuses while a closing is recorded on a
  link between subjects: remove those links first
  (`DELETE /admin/object-links/{id}`).
- **One optional setting**, `OPENROUTER_API_KEY`: the key of the model the
  review asks (TypeSafe Jev 1.13, through OpenRouter's decisions API),
  Global region only. Unset, the review's dry run still runs and nothing is
  asked. With it, OpenRouter and TypeSafe read the names, facts and words
  of a memory with no end user: name them among your sub-processors before
  you use it. `LLM_RATES` must price `typesafe/jev-1.13`.
- **A name in any script is a name** (memory_core 6.21.0). Nothing to do: no
  migration, no setting, no row rewritten. A name refused until 1.0.35 is
  taken wherever a name is read from then on: in a new write, and in the
  facts already stored that a write or a review reads (the candidates of a
  link of two objects, the objects a review goes through; both off by
  default). An alias row written before keeps its key and is still found.
- **A few names of before are no longer names**: a name that
  begins with a numeral that is not a digit (Unicode categories Nl and No:
  `Ⅻ Corp`, `①Acme`, `²abc`) or that holds an invisible letter (the Hangul
  fillers U+115F, U+1160, U+3164, U+FFA0). Until 1.0.35 they were taken; an
  alias or a declared name of that shape now answers 422.
- Every other code and status is the one of 1.0.35. What else changes in
  an answer, below: the answer to an MCP `initialize` with an `admin` key,
  the OpenAPI description of `memories_left_out`, and the field `scope` of
  each link of `GET /admin/object-links`.

### What is different

- **An MCP session opened with an `admin` key is told so.** `admin` opens
  the account's `/admin` routes (its keys, its projects, its webhooks, the
  erasure of an end user); none of the six tools needs it, and a key in an
  MCP client should not hold it.
  Such a key is served as before, since refusing it would cut off every
  client set up with one. The answer to `initialize` adds, after the
  server's instructions, a warning that the key holds `admin` and the way
  forward: connect the client with a key of `memories:read` and
  `memories:write` only. A key without `admin` gets the instructions of
  1.0.35, byte for byte. Whether the warning reaches a person depends on the
  client, which may hand the server's instructions to its model
  ([keys](docs/guide/keys-and-limits.md#one-key-per-agent-or-machine)).
- **The description of `memories_left_out`** (`GET /v1/context`) said that
  once the block shows a memory, the first one left out ends the memories
  and the ones after it are not named. Since 1.0.30 the block goes on past
  every memory it leaves out, so a shorter one after it still comes in, and
  names each one it does not show; the description now says so.
- **`manage review-subjects`** (new). `--dry-run` calls no model and costs
  nothing: for each project with facts of no end user it prints the pairs
  of subjects it would ask, with their distance and the facts of each side.
  `--out <file> --cap <amount>` asks the model, two readings for each
  subject with candidates, one account at a time (`--tenant`; `--all` only
  with `--dry-run`), and
  writes the proposals to the file and nothing to the database; a provider
  that does not answer stops the run, which asks again next time, and an
  answer that says neither its tokens nor its cost stops it too (the cap
  counts the tokens by the rate card, or the provider's own cost when that
  is more). No transaction is open while the model answers. `--apply
  <file>` writes exactly those links (a record that names a memory or a
  fact of another account, project or end user is refused) and then judges
  the facts of each group just united against each other, once per group.
  Both are refused while the switch is off (`services/facts/subjects.
  SAME_SUBJECT_REVIEW`) unless `--while-off`. Who enters: names some open
  fact types as a product or an organization, never a name any open fact
  types as a person; two names whose numbers differ ("Cloud 1.0.30",
  "Cloud") are never paired. A European project is never asked.
- **With the switch on**, the judge of a write with no end user weighs the
  new fact also against the facts of the other names of its subject's
  group, and records each closing it makes only through a link. Removing
  the link (`DELETE /admin/object-links/{id}`, moving a project into one
  that already decided the name, or an erasure of a memory or an agent
  that leaves one of the two names with no fact at all, open or closed)
  gives those closings back first, as a deletion gives back what a deleted
  fact had closed. Forgetting a memory leaves the link as it is, and
  erasing it, or deleting its agent, points the link at another live
  memory of the name. A statement that deletes such a link past that door
  fails on the database. Reads do not follow these links yet.
- **`GET /admin/object-links`** shows each link's `scope`.
- Not measured: whether the model's answers meet the thresholds its design
  set before any run. The switch stays off until they are measured.
- **memory_core 6.19.0, behind a switch that is off.** A change told as an
  event in the past ("Tom downgraded from Gold to Basic"), written as the
  event alone, can end the value it replaced when a second reading by the
  judge, as a present fact, names that value. The switch is a constant of
  the code (`services/facts/service._PAST_EVENT`), not a setting, and it is
  off: this part changes no write, the same calls to the judge in the same
  order as 1.0.35. It stays off: a later memory that tells the same event
  again in the past would close the state the event brought.
- **Names of every script.** Until 1.0.35 the rule of a name (an alias, a
  declared name, a link of two objects) refused every name whose vowel signs
  or points are combining marks: Devanagari, Bengali, Tamil, Thai, Hebrew
  with its points, Arabic with its vowels. `POST /v1/users/{id}/names` and
  `POST /admin/aliases` answered 422 to "इंफोसिस", and a rename in those
  scripts ("X renamed_to Y") made no alias. They are names now, read by the
  Unicode category of each character, the same for every script: letters
  with their marks (at most 30 on one letter), numbers, an apostrophe or a
  middle dot between two letters, and the two invisible joiners only where
  Unicode allows them inside a word (UAX #31: between two Arabic letters
  that join, after a virama). Still refused, as before: a name that begins
  with a digit, more than 60 characters or 5 words, a colon (a time, a URL),
  an email address, parentheses, every other invisible character. Measured
  on 600 pairs of names written blind, before the run (23 Nov 2026): 54 of 263 pairs
  of one thing were refused by the old rule, every Devanagari one among them.
- **A comma in a name a person declares.** An alias by hand
  (`POST /admin/aliases`) and a declared name (`POST /v1/users/{id}/names`)
  take one comma before one word that begins with a capital and holds a full
  stop: "Airbnb, Inc.", "Washington, D.C.". The rule reads that shape, not
  what the words mean: a list written in it ("Rome, Italy.") is taken too, and
  only where a person declares it. Any other list stays a 422 ("IBM, HP",
  "Rome, IT", "pizza, etc."). A name the engine reads by itself (a rename in a
  memory, a link of two objects) never holds a comma: that part is not
  measured yet.
- **One name, one key.** Two Unicode forms of one name ("Café" composed and
  decomposed, full-width letters, "Straße"/"STRASSE") are one name for an
  alias, and when a link of two objects is made, compared as the
  contradiction judge compares names (NFKC, case folded). An alias between
  two such forms answers that they are the same name and is not made. For
  the judge they stay two subjects, and a read that follows a link compares
  names with the database's lower(), both as before
  ([limits](docs/guide/limits.md)). An alias written before 1.0.36 keeps its
  key: it is found under the spelling it was declared with.

### Security

- No change to who can read or write what. A key that holds `admin` keeps
  doing over MCP exactly what it did; the warning only adds text to the
  answer to `initialize`.
- A link between subjects stays inside the judge's wall (the account, the
  project, no end user), and no read shows it. With `OPENROUTER_API_KEY` set
  and the review run, a memory's names, up to 8 open facts and 240
  characters of words per name go to OpenRouter and TypeSafe, a model of the
  Global region never asked for a European project; the key is a secret of
  the operator's `.env`, and the run's file holds the memory's names (delete
  it after the apply).
- A link that let the judge close a fact can no longer be deleted without
  giving the closing back: the database refuses it (`agent_fact_closure_links`,
  ON DELETE NO ACTION).
- The rule of a name takes more characters than before and no invisible
  one but the two joiners, in fewer places than Unicode allows them: a bidirectional override, a zero-width
  space, a variation selector, a combining grapheme joiner are refused, so
  an invisible character cannot make a name that looks like another. Letters
  that look alike in two scripts are another matter, as before: "Асme" with
  a Cyrillic А and с, "Kοrely" with a Greek ο, "Lınux" with a dotless ı are
  names, and names other than those they look like; an alias between them
  is made when somebody declares it. A combining mark is taken only after a
  letter, a number or a mark, at most 30 in a row. Aliases and links stay
  in the memory they were made in.

## 1.0.35

The context block's default budget is 1,500 tokens instead of 800, and after
the block's fifth memory a memory with no end user (an agent's note) is shown
by its own sentences that hold the question's words instead of its
observation.

### Before and after upgrading

- **`GET /v1/context` and `korely_get_context` default to 1,500 tokens**
  (800 until 1.0.34). Nothing to do: a call that names `token_budget`
  keeps it; one that does not gets a block of up to 1,500 tokens, up to
  about 700 more input tokens for the model on every such read when the
  memory holds enough to fill it. To keep the size of before, pass
  `token_budget=800`. The Python and JavaScript SDKs (0.2.1), the `korely`
  command line and its MCP server send 800 when they are given no budget,
  so their reads do not change until a release of theirs. The benchmark
  scripts name their budgets (4,000 for LongMemEval, 4,000 split in 2,000
  per speaker for LoCoMo) and are not affected.
- No migration, no setting.

### What is different

- **The default budget, 1,500 tokens.** On one store of an agent team's
  notes in Italian (twenty questions with a known answer, the blocks alone,
  no reader; 19 Nov 2026) the block held the answer of 16 questions at 800
  tokens and of 18 at 1,500, as at 2,000 and 4,000. The OpenAPI description
  of `token_budget` and the MCP tool's schema say 1,500.
- **After the fifth memory, an agent's note shows the sentences that answer.**
  Until 1.0.34 a memory with no `user_id` after the first five of the block
  was shown by its observation, the summary its write gave it, which can
  leave out the very sentence that answers. It is now shown by its own words
  in at most the bytes of that line, by the rule of 1.0.31 for notes: whole
  when it fits, else its whole sentences that hold the most of the
  question's words, with `…` where sentences were left out, never fewer than
  40 of its own characters, after its day and the mark "(true when said,
  changed later)" when it has one; by its observation when no sentence holds
  a word of the question or the ones that do show too little. The line
  never takes more bytes than the observation did and is often shorter, so
  more memories fit. Replayed without a reader on the store of the same
  team of 18 Nov 2026 (510 notes, the same twenty questions, the local
  vectors, the code of 1.0.34 with this rule): at 1,500 tokens the block
  held the answer of 19 questions against 18 and lost none, and the twenty
  blocks showed 190 memories against 165; at 800 the same questions as
  before. The memories of an end user are shown as before, byte for byte:
  on LongMemEval (100 questions, at 800, 1,500 and 4,000 tokens) the blocks
  are identical, and `tests/test_benchmark_blocks_unchanged.py` holds the
  benchmarks' blocks ([limits](docs/guide/limits.md)).

### Security

- No change to who can read or write what. The block reads the same
  memories behind the same walls; for a note after the fifth it shows the
  memory's own words, which the same key can already read, in place of its
  observation.

## 1.0.34

1.0.33 with two comments and one line of the 1.0.31 entry rewritten, for
the public tree: the review of 1.0.33's public copy found them naming a part
of Korely Cloud alone. And the windows of long memories, measured on
LongMemEval, stay off.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers.

### What is different

- Comments and changelog lines describe the code without naming a part of
  the Cloud.
- **The windows of long memories stay off** (`MEMORY_WINDOWS`). Measured on
  LongMemEval with the setting off and on, without a reader (the oracle
  split, 100 questions, every fifth; the local vectors, a budget of 4,000
  tokens, a store with no facts): of the 177 turns that hold an answer,
  the context block held 150 with it off and 146 with it on; 4 questions
  lost one of those turns and none gained one. A long memory with many
  windows is ranked by its best one and takes the place of a short turn
  that holds the answer ([limits](docs/guide/limits.md)).

### Security

- No change to who can read or write what: only comments, changelog lines
  and the guide changed.

## 1.0.33

A vector for each window of a long memory, behind a setting that is off by
default (`MEMORY_WINDOWS`). With it off, no window is written, no vector of
one is computed, no search reads them, and every search and context block is
the one of the release before, byte for byte; an edit and a forget still
delete a memory's stored windows, and `recompute-vectors` recomputes the
stored ones.

### Before and after upgrading

- **A migration** (`e5c9a2f7d3b1`): one new table, `agent_memory_windows`,
  empty. The image runs it at its start. Its foreign key locks
  `agent_memories` against writes until it commits, so it never waits for
  that lock more than 5 seconds at a time: an attempt that times out is
  rolled back alone (so is one chosen as a deadlock's victim), the writes
  waiting behind it go through, and it asks again at once, 12 times in all
  (about a minute; no pause, so what an earlier migration of the same run
  locked is never held idle). Only a transaction
  that holds `agent_memories` that long makes it wait: on an install whose
  worker runs inside the API (the default, and the Cloud's) the API's
  container is the one starting, so that is another process (a separate
  worker, a second replica, a session of your own). If all 12 attempts time
  out, the start stops with `canceling statement due to lock timeout` in
  the container's log, nothing of the migration is kept, and Docker starts
  the container again (`restart: unless-stopped`, in docker-compose.yml and
  in the Cloud's), until the lock comes: the API answers nothing meanwhile.
  To end it at once, find the transaction (`SELECT pid, now() - xact_start,
  query FROM pg_stat_activity WHERE state <> 'idle' ORDER BY xact_start`)
  and end it, or stop the process that holds it. The timeout is this
  migration's only; the others of the same run wait as before. Going back: run
  `alembic downgrade d8a4f2c6e1b9` first (it drops the table; what it held is
  made again from the memories' texts by `manage memory-windows`), or leave
  it: the release before does not read it.
- **Nothing to do to keep the product as it is.** The setting is off.
- **To turn it on** (on the Cloud and on an install of your own, the same
  setting): `MEMORY_WINDOWS=true` in `.env`, restart, then
  `docker compose run --rm api python -m korely_agent.manage memory-windows --apply`
  to make the windows of the memories stored before
  ([operations](docs/guide/operations.md#windows-of-long-memories-memory_windows)).
  The command writes their rows only, a batch per transaction, resumable;
  the worker computes their vectors. Until it has, a memory without its
  windows' vectors is ranked by its own vector, as before. A memory it reads
  that is too short for a window gets one row that says so (no offsets, no
  vector), so the next run does not read it again until its text changes.
  An edit or a forget of a memory in the batch being written waits for that
  batch: usually milliseconds, under a second in the worst case measured
  (200 memories of 16,000 characters: the batch held its rows 0.83 s, a
  PATCH waited 0.68 s).
- **What it costs**: one vector per window, computed by a new worker job,
  `windows`, at most 20 a pass (a fixed pace) and a pass every 30
  seconds after the end of the one before, whatever the backlog: up to
  2,400 an hour, fewer when a pass itself takes long (20 vectors take
  1.6 s at the 0.08 s a vector measured on a quiet machine, 66 s at the
  3.3 s measured on a busy one). With the local embedder that is your machine's CPU and no model
  call; with `EMBEDDING_PROVIDER=gemini` each window is one call to Google,
  billed and through the same gate as every vector. A note of 130 words has
  2 windows; the longest memory, 16,000 characters, has 39 in Latin words
  of seven letters (more with shorter words) and 159 in ideographs. Windows do not count in the Cloud's plan limits
  ([limits](docs/guide/limits.md)).
- **Turning it off again**: restart; the windows stay stored, unused, and
  still go with every edit, forget and erasure.

### What is different (only with MEMORY_WINDOWS on)

- A memory longer than 100 words is also stored as windows of 100 words,
  each beginning 50 words after the one before (Callan, SIGIR 1994, section
  2.3; Dai and Callan, SIGIR 2019, sections 3 and 4): two offsets into its
  text and a vector, never a copy of the words. A script written without
  spaces is counted by pairs of letters. A shorter memory gets one row that
  says it has none (no offsets, no vector): with the setting on, every write
  of a new short memory writes that one row more.
- A search (`POST /v1/memories/search`, `korely_search`, the context block)
  ranks a memory by the better of its own vector and its best window's; its
  `score` is that one, and `min_score` reads it. A memory found by a window
  alone comes too, whole, once.
- The context block shows a memory too long for its room (one of the first
  five) by the whole sentences of its best window, with `…` where sentences
  were left out; when they do not fit either, as before. Never a piece of a
  sentence, at least 40 of the memory's own characters, and a memory the
  block chose and does not show is named in `memories_left_out`.
- Measured without a reader, on one store of an agent team's notes in
  Italian (488 notes, twenty questions with a known answer, the local
  vectors, no model, 17 Nov 2026): the block held the answer for 17
  questions against 16 with the setting off at 800 tokens, 19 against 18 at
  1,500, and none was lost. The size of the window was chosen on those same
  twenty questions, among 40, 60, 80 and 100 words, and one question decides
  it: with 80 words that question was lost. A signal, not a proof. On LoCoMo
  no turn is longer than 100 words, so its blocks do not change; on
  LongMemEval half the turns are, and it is not measured with the setting
  on: that is why it is off.

### Security

- The windows' vectors are derived from the person's words, and go with
  them: an edit replaces them (with the setting on or off), a forget deletes
  them, and every erasure that deletes the memory's row (the memory, its end
  user, an agent namespace, a project, the account; the replay after a
  restore) deletes them by their foreign key. No copy of the text is stored.
  The backfill makes a memory's windows only while it holds the memory's
  row, reading its text and its forget under that lock: an edit or a forget
  at the same time waits for it and then wins.

## 1.0.32

1.0.31 with a restore that keeps a key's rotation, the scopes taken from a
key and, on the Cloud, an account's adoption, from a signed file of
credentials it refuses when older than the data; dashboard dialogs that are
never taller than the window and keep their X in sight, and details drawers
that take the presses made on them; and release tags that run, in a private
repository, only the image its deploy pulls.

### Before and after upgrading

- Nothing to do: the dashboard is served by the install, so it changes with
  the upgrade. No setting, no migration, no route and no answer of the API
  changes. Only if you run `scripts/acceptance_browser.sh` by hand: it now
  also wants `KORELY_API_KEY`, a key of the operator's account that can
  write (below).
- **A dialog of the dashboard is never taller than the window.** Up to
  1.0.31 a dialog grew with what it held, centred on a dark layer that does
  not scroll. The Create API key dialog is 814 px tall, so in a browser
  window 720 px high (a laptop's) its title and its X sat above the top of
  the window and most of Create key under the bottom, and nothing on the page
  could bring them back: the way out was Escape. Now a dialog is never
  taller than the window, and when what it holds is longer, the part under
  its title scrolls while the title row, with the X, stays where it is; the
  same holds for the request details on the Requests page. In a window tall
  enough for the whole dialog nothing moves. Measured in Chrome at 1280 x
  720, 400 x 720, 400 x 300 and 300 x 600, light and dark: scrolled to its
  end, the X is still on top; Tab, Escape, a press on the dark layer and
  the focus given back on closing behave as in 1.0.31.
- **The details drawers of the Requests and Agents pages take the presses
  made on them.** Up to 1.0.31 each drawer lay under the clear layer around
  it that closes it: a press on its X closed it only because that layer
  did, and a press anywhere else in the drawer, on a line or to select a
  value, closed it too. Now the drawer is above that layer: what is pressed
  in it is what answers, and a press outside it still closes it.
- `scripts/check_modals_in_a_browser.mjs` (run by `scripts/acceptance.sh`)
  had failed on "it closes with the X" in every release from 1.0.27, the
  first one it reached that far, to 1.0.31: that was this dialog, not the
  check. It now opens a window of 1280 x 720 written in the script (the
  size Playwright used by default), and a failure prints Playwright's whole
  reason, where it printed the first 80 characters of it ("waiting for
  loc") and never "element is outside of the viewport". For the Create API
  key dialog, the request details and an agent's details, in that window
  and in one of 400 x 300, it checks that the panel fits the window, that a
  real press on its own words leaves it open, that a real click on its X
  closes it (both fail on a drawer that lies under its layer), and that
  scrolled to its end its X is still on top where it is drawn. An agent is
  an agent_id a write carries, and a fresh install has none, so the check
  first writes one memory under the agent_id `zz-browser-check` with
  `KORELY_API_KEY`, which `scripts/acceptance.sh` passes; the write is also
  a request for the Requests page. Each defect above, put back one at a
  time, makes the check fail (run against the built dashboard and a fake
  server, not yet against an install).

- **A restore keeps a key's rotation, and the scopes taken from a key.**
  Up to 1.0.31 a restore (`deploy/restore.sh`, which runs `manage
  credentials-export` before and `manage credentials-replay` after) made
  again the revocations and moves of keys done after the dump, not their
  rotations. A rotation gives the same key a new secret on the same row, so
  after the restore the old secret worked again, even one rotated away
  because it leaked, and the new one was refused (401): the agents that had
  taken it stopped. Now a key rotated after the dump has, after the
  restore, the secret it had just before it, with the end the rotation gave
  it, and its old secret only for the overlap the rotation left, still
  answered as the old one. And a key may do no more than it could just
  before the restore: a scope taken from it after the dump stays taken, and
  none is added.
- **Only the file written just before the restore, and signed by this
  install, is replayed.** Up to 1.0.31 `credentials-replay` made again any
  file it was given: one kept from an earlier restore, replayed onto data
  that changed after it, put back an old password or webhook secret, and
  with 1.0.32's keys it would have put back a key's secret rotated away
  since. Now the file says when it was written (`exported_at`) and is signed
  with a key derived from `SECRET_KEY`: `credentials-replay` refuses, with
  nothing changed, a file older than the newest credential the data holds
  (exit 2: a key made or rotated, an operator made or logged in, a webhook
  endpoint made or changed, an account made after it) and a file not
  signed under `SECRET_KEY` or a key of `SECRET_KEY_FALLBACKS` (exit 3: changed
  by hand, or written by another install; on an install with a
  `SECRET_KEY` an unsigned file is refused too, whatever it holds). The
  refusal of a file signed under a `SECRET_KEY` changed since says to put
  the old one in `SECRET_KEY_FALLBACKS`. `restore.sh` then keeps the API
  stopped and the file, as for any failed replay. The moments compared are
  all the database's clock: a key's rotation and an operator's login are
  now stamped by it, as the file is, where the API's clock stamped them.
  Not seen: a password reset with `manage reset-password` and no login
  after it.
- Nothing to do before upgrading; keep `SECRET_KEY` as it is across the
  restore, as before. A file of 1.0.31 is unsigned, so it is refused unless
  asked for: when a dump and its file of credentials were made by 1.0.31
  and are restored right after the upgrade (a restore that stopped, given
  back with `KEPT_CREDENTIALS=`), replay that file by hand with `manage
  credentials-replay --unsigned-from-1.0.31`. It says what it cannot check,
  when the file was written and by whom, and leaves a rotated key and its
  scopes as the dump has them, as in 1.0.31; the option reads nothing only
  1.0.32 writes. With it, whoever wrote the file decides the passwords and
  webhook secrets it holds, and an older file brings older ones back: use it
  only on the file written just before this restore. On an install with no
  `SECRET_KEY` nothing can be signed:
  any file is replayed with a warning, its age checked when it says it
  ([Honest limits](docs/guide/limits.md#honest-limits)).
- **Going back to 1.0.31 and replaying there**: 1.0.31's `credentials-replay`
  reads a file of 1.0.32 and ignores what it does not know, the secrets and
  scopes of keys and, on the Cloud, the logins: a key rotated after the dump
  gets its old secret back, and an adoption is undone. Replay a file of
  1.0.32 with the 1.0.32 image, as `restore.sh` runs it (`docker compose run
  --rm -T --no-deps api python -m korely_agent.manage credentials-replay <
  credentials-<time>.json`), then go back.
- `credentials-replay` prints two more counts, "key(s) back on the secret
  they had before the restore" and "key(s) without the scopes taken from
  them after the dump", and writes each change in the audit trail as
  `key_change`, `op` `rotate` or `scopes`, with a `reason` that begins
  "restore:".
- The file now also holds each key's SHA-256 hashes (the secret's, and the
  old one's during an overlap), its last four characters, its scopes and its
  dates: what the dump holds, never a key. It is written owner-only and
  deleted after the replay, as before
  ([Backups](docs/guide/operations.md#backups)).

### Security

- The workflows, their comments and tests change where a release's checks
  run, not what is built from the code. The dialogs open, freeze the page
  behind them and close as before; only their height, the part of them that
  scrolls, and which layer takes a press in a drawer, change.
- The browser check writes one memory to the install it checks, with the
  key it is given in the environment (never on a command line, like the
  operator's password).

- A key rotated after a dump, because it leaked or on schedule, no longer
  gets its old secret back from a restore of that dump, and a key no longer
  gets back a scope taken from it. An older file of credentials, one
  written or changed by hand, or an unsigned one on an install with a
  `SECRET_KEY`, is refused instead of making again what it holds. No other
  change to who can read or write what.

### Tools in the repository (nothing to do for an install)

- **A private repository's release tag builds one image and runs no suite;
  a public repository's runs everything, as before.** A private
  repository's Actions minutes are counted (2,000 a month on GitHub Free) and
  a public one's are free, and the whole suite takes about 100 of them on a
  release tag (97 on v1.0.30, in one process on a two-core runner). Each
  workflow reads which kind of repository runs it from the event
  (`github.event.repository.private`), never from an owner's name, since the
  public copy holds the same files:
  - `tests.yml`: a private repository's tag skips both jobs (a skipped job
    bills no minute), and the suite runs there every Sunday at 22:00 UTC on
    the default branch, and by hand (`gh workflow run tests.yml`). A public
    repository runs it on every tag, as before; Sunday's schedule starts
    there too, with both jobs skipped, which bills no minute.
  - `image.yml`: a private repository builds `X.Y.Z` (with EmbeddingGemma)
    on amd64 alone and puts `X.Y.Z` and `latest` on it, still an image
    index read by its digest; no `-gemini` image and no arm64. A public
    repository builds the four images and joins them as before.
  - `image-smoke.yml`: starts the images built, `X.Y.Z` alone in a private
    repository, both in a public one.

  Billed minutes per private release, each job rounded up to the minute as
  GitHub bills it: 114 on v1.0.30 (the suite 100, the images 12, the smoke
  2); the jobs that remain took 5 of them on that tag (one build of 3, one
  join, one smoke), and a Sunday run costs what the suite did, about 100.
  Not yet run on a tag: the first is 1.0.32's. `scripts/release.sh` runs the
  whole suite before every tag on the machine that tags it, so in a private
  repository that run is the one a tag rests on.
  `tests/test_the_minutes_of_a_private_repository.py` runs the workflows' own
  expressions (`tests/github_expressions.py`) for both kinds of repository.
- Two warnings of actionlint's shell check in the same workflows, already on
  1.0.31: the platform reaches the check of the image job's runner as a
  variable instead of being pasted into the script, and the smoke's waiting
  loop names no variable it does not use.

## 1.0.31

1.0.30 with a context block where an agent's notes after the first share
the room left and each shows the whole sentences the question is about, and
with the erasures made after a dump kept beside the dumps, and made again by
a restore when the live database is lost; the file of erasures
names no end user in clear. `restore.sh` reads a dump whole before it stops
anything, and runs again after a restore that did not finish only with the
files that restore kept named.

### Before and after upgrading

- **Context blocks of notes without an end user**: no setting. The change
  is in how the context block (`GET /v1/context`, `korely_get_context`)
  packs the memories that have no end user (an agent's notes, written with an `agent_id` and no
  `user_id`, or with no ids through MCP). If you cache blocks or compare
  them byte for byte, the blocks of such memories change at budgets where
  the first five notes did not all fit whole; a block of an end user's
  memories is the one of 1.0.30, byte for byte.

- **A migration** (`d8a4f2c6e1b9`): two columns, `hosted_accounts.erasure_notice_at`
  and `hosted_accounts.erasure_tried_at`, and one more value allowed in
  `hosted_erasures.via`, `retention`. Both
  tables are the hosted service's and stay empty on an install of your own; the image
  runs it at its start.
- **Add the hourly erasures to your crontab**, beside the nightly backup:
  `10 * * * * cd /srv/korely-agent && ./deploy/backup.sh erasures >> backup.log 2>&1`,
  and copy `backups/` off the machine as often
  ([Backups](docs/guide/operations.md#backups)). Without the line, only the
  nightly `backup.sh` writes a file of erasures, and the erasures made since
  the last one are in no file.
- **Going back to 1.0.30**: first take that line out of your crontab. The
  `backup.sh` of 1.0.30 does not know `erasures`: it makes a whole dump at
  every run, and its rotation keeps the last 14, so in 14 hours the hourly
  line pushes every nightly dump out. Then the downgrade, with the 1.0.31
  image, before you change the version (the 1.0.30 image does not know this
  migration, and stops on `Can't locate revision 'd8a4f2c6e1b9'`):
  `docker compose run --rm api alembic downgrade c4e2a9d7b1f3`. The files
  of erasures stay in `backups/`; 1.0.30's `restore.sh` does not read them.
- A file of erasures written before (by `restore.sh` or `manage
  erasures-export`) replays as it did.

### Security

- No change to who can read or write what. The sentences shown are a
  memory's the read was already allowed to show, kept in its line as every
  memory is.

- The file of erasures, kept beside the dumps and copied off the machine,
  holds pseudonyms, ids, counts and times, and no end user in clear when
  the install has a `SECRET_KEY`.

### What is different

- After the first memory of a block, which is whole as before, the next
  notes (up to the fifth memory) share the room that is left, and a note
  too long for its share is shown by the whole sentences the question is
  about, after its day, with `…` where sentences were left out before them
  or between them. Until now every memory took all the room it needed and
  the next one was cut after its first sentences, whatever the question
  asked. These cuts are whole sentences only, show at least 40 of the
  memory's own characters (counted on its words, not on its day or marks),
  and never pass the note's share. A note its share shows nothing of is
  packed as in 1.0.30, where the 40 characters count the day in front of
  the line too: such a line can show 27 to 34 characters of the memory's
  words, as it did in 1.0.30. A memory the block chose and does not show
  is in `memories_left_out`. Read on a team's own memory
  (459 notes, twenty questions with a known answer, the search's real
  order, no model and no reader): at 800 tokens the block held the answer
  for 13 questions of 20 against 11 with the packing of 1.0.30, at 1,500
  for 15 against 15, and no question that was right before was lost.
- What it does not do ([limits](docs/guide/limits.md)): the sentences are
  chosen by the words the question and the note share, as written (case,
  compatibility forms and accents aside; pairs of characters for the
  scripts written without spaces, and for Korean's Hangul syllables too,
  although Korean writes spaces): a question in another language than the
  note, or in other words, chooses none, and the note is cut as in 1.0.30.
  Which notes the search finds does not change. A short line after the
  fifth memory that 1.0.30 showed in room the long notes could not use can
  now be left out, named in `memories_left_out`.

- `backup.sh` writes, beside each dump, `korely-erasures-<time>.json`: every
  erasure record, as `manage erasures-export` writes it, readable by its
  owner only; `backup.sh erasures` writes that file alone. An older file
  is removed once the newest holds all its records, by their ids (`manage
  erasures-superseded`, new); one holding records the newest lacks stays,
  as after a loss, when the hourly export goes on from an empty database,
  and the run says how many it kept. A file that is no longer one of
  erasures at all (damaged) is set aside as `<name>.unreadable`, and the run
  fails saying so: put back a good copy from off the machine. The export
  runs in the API's container (`docker compose exec`): with the API
  stopped, or an export `restore.sh` could not read, the run fails and keeps
  no file. The nightly run keeps its dump either way.
- `restore.sh` makes again, after the erasures of the live database, those
  of every `korely-erasures-*.json` in `BACKUP_DIR` (`./backups`), the
  oldest first, or of the file `ERASURES_FILE` names alone (one copied back
  from off the machine). What the restored data holds by then is counted as
  already there. With `SKIP_ERASURES=1`, for a live database that is gone,
  those files are what is made again, and the script says how many and
  names the newest: the erasures made after it was written are in no file
  (with the hourly line, an hour at most while the disk is there, and with
  the disk lost as long as the copy off the machine is old), and, as before,
  the keys revoked since the dump are not revoked again. Before,
  `SKIP_ERASURES=1` made nothing again, and the people erased after the dump
  were back. A file set aside as `.unreadable` is named, and not made again;
  one the replay reads nothing of keeps the API stopped, with what to do
  instead of running it again.
- An erasure of an end user or an agent namespace made again by a restore
  takes what was there when it was made, and keeps what was written after
  it. Every row of theirs written up to the erasure's moment goes, by the
  erasure's own door, in every place an erasure reaches (memories, facts
  posted by hand, names, links, read marks, queued /v1/batch items), and
  what names them in the trail, the webhooks delivered and the lists of the
  keys and consents up to then takes the pseudonym; a key confined to them
  alone, made by then, is revoked. A row written again in place is dated by
  that write: a name by when it was last stated, a read mark by its last
  read. A fact is decided by the memories it comes from: one a memory of
  theirs written after the moment states stays (a memory that restates a
  fact joins the row of before), without the memories of before among its
  sources and with that row's words and dates; every other fact of a
  memory goes, whenever written, and a fact that names no memory goes when
  written by the moment, or when it corrects a fact of a memory that goes
  (the fact it corrected then stays closed, as the correction said). A fact
  that stays and that a fact that goes had closed comes back open as when a
  deletion gives a fact back, a new row the memories written since state,
  unless what stays still says it is over (in its relation or its
  closer's; a value in another relation does not keep it closed). A name a
  fact that goes had taught goes with it; in the vocabulary learned from
  their facts, a phrase learned by the moment goes, and a relation goes,
  whenever learned and with every phrase it has, unless a fact of theirs
  that stays is stored under it. An agent namespace's
  erasure takes every fact of the namespace, also one another namespace's
  memory written since restated, as when it was made: that memory stays,
  without the fact. A memory written by the moment goes whole, also when
  edited since; a fact posted again by itself, or a name declared again, in
  the same words since, is still the row of before, and goes. In a dump older
  than the erasure nothing is newer, and the erasure is made whole, as
  before. `manage erasures-replay` counts apart (`came_back`) the erasures
  after which something of theirs stays in any of those places. Before, a
  file kept since a loss erased again, at every restore, what someone who
  came back had written since, a fact restated since included.
- The record of an erasure of an end user or an agent namespace is dated
  when the erasure ended, once its rows went (its last statement), no
  longer when its transaction began: a row another call wrote while the
  erasure was open is older than its record, as the rows it erased are, and
  a restore erases it too. A record written before 1.0.31 is dated at its
  start, and a row written in those seconds counts as written after it.
- `restore.sh` reads the dump whole (`pg_restore -f /dev/null`, in the db
  container, writing to no database) before it stops anything, and refuses
  a file it cannot read whole: a file of erasures, which sits beside the
  dumps under the same prefix, or a dump cut short. Before, given either,
  it stopped the API, and the API stayed stopped: on a file of erasures with
  the database untouched, on a dump cut short with the database half
  replaced.
- After a restore that did not finish, the `./erasures-<time>.json` and
  `./credentials-<time>.json` it kept are the only copy of what the live
  database held: `restore.sh` refuses to run again while they are there
  unnamed, before it stops anything. Named, `KEPT_ERASURES=<file>
  KEPT_CREDENTIALS=<file> ./deploy/restore.sh <dump>`, it reads them in place
  of the database, which is no longer the live one, makes them again, and
  removes them. Before, a restore run again read the half-replaced database
  as the live one, and what the first one kept was never made again.
- `manage erasures-export` names the end user of the erasure of one memory,
  or of one row of a part of the product, by their pseudonym, as it already
  named an erased end user; it named them in clear. The replay puts the
  record back with the id the restored data knows them by, as the live
  database had it, and keeps the pseudonym when nobody in the restored data
  has it. On an install without `SECRET_KEY` there is no pseudonym, and the
  file names them as before.

## 1.0.30

1.0.29 with a context block that shows each memory whole or cut after a
complete sentence, in every script, and names in `memories_left_out` the
memories it chose and could not show; a shipped Caddy that holds a request
while the API restarts instead of answering 502, sends it again only when
no connection to the API could be made, and no longer keeps the `Referer`
in its logs; and a guide that says six ways the engine can still answer
wrong, with what was measured. No migration and no new setting; an install
that runs the shipped Caddy makes Caddy's container again after the
upgrade.

### Before and after upgrading

- **First, an install that runs the shipped Caddy** (a server with a
  `DOMAIN`): make Caddy's container again after the upgrade, or it keeps
  the Caddyfile and the image of before and answers 502 while the API
  restarts, as before. The release's `deploy/Caddyfile` and
  `docker-compose.yml` change, and come with its four files as always
  ([Upgrading](docs/guide/operations.md#upgrading); in a checkout,
  `git pull`). Caddy reads them only in a container made again: after the
  upgrade, `./korely compose up -d` (in a checkout,
  `docker compose up -d`). The Caddy image is now named by its version and
  its digest, `caddy:2.11.9-alpine@sha256:003a9780...` instead of
  `caddy:2-alpine`, so that command pulls it and makes Caddy's container
  again, with the new Caddyfile; open connections drop once while it does.
  `./korely start` starts the API alone and leaves Caddy as it was. A
  release that changes only `deploy/Caddyfile` needs `./korely compose
  restart caddy` instead: `up -d` keeps a running Caddy on the file it
  opened ([Upgrading](docs/guide/operations.md#upgrading)).
- **A client whose timeout is under 20 s and that sends a write again**
  (its own retry, a job that runs again): send the same `Idempotency-Key`
  header on every resend of one write (the SDKs take `idempotency_key` from
  korely-memory 0.2.1)
  ([Retrying a write](docs/guide/api.md#retrying-a-write-the-idempotency-key)).
  Caddy now holds a write up to 20 s, and a client that gave up on it has
  not stopped it: over HTTP/1.1 Caddy notices a client gone only once it
  has read the body, which it does when it sends the request (seen: a POST
  sent 3.9 s after its client left). Sent again without a key, that write
  is made twice; with the key, once. Measured with a client that waits 5 s
  over HTTP/1.1 and sends again: without a key, the 2 writes it sent twice
  were both stored twice (of 101); with the same key on every send, the one
  it sent again was stored once (of 110).
- **No Caddy, or a proxy of yours** (install.sh's default on a laptop):
  nothing to do. To hold requests through a restart in a proxy of yours, try
  again only a connection that could not be made, never a request the API
  may have received ([Your own proxy in front](docs/guide/operations.md#your-own-proxy-in-front)).
- **A memory in the context block is whole, or cut after a complete
  sentence, and a memory left out is named.** Up to 1.0.29 a memory too
  long for the room left in `GET /v1/context` (and `korely_get_context`)
  was cut at the last ". ", "! ", "? " or line break of that room, and when
  the room held none, after a word, with "…": at 400 tokens the first note
  of a project of long notes could show its heading and a few words; and
  the block stopped, without saying so, at the first memory not even a
  fragment of which fitted. Now a memory is cut only after a whole
  sentence; every cut shows at least 40 characters as a reader sees them
  ("Dr." alone is no line; a letter and its accent, or a joined emoji, are
  one character), the marked cut below included; one whose first
  sentence does not fit is left out, the block goes on with the memories
  after it, and every memory it chose and does not show is named in the
  answer. An agent that reads small blocks (400 to 800 tokens) of long
  memories may get a different last memory: raise `token_budget`, or read a
  memory left out with `GET /v1/memories/{id}`.

### What the store answers differently

- **`GET /v1/context` answers `memories_left_out`**, the `mem_` ids of the
  memories the block chose for the question and does not show, every one
  of them; `[]` when everything chosen fitted. Over MCP,
  `korely_get_context` says after the block how many memories matched but
  did not fit ("raise token_budget, or find them with korely_search"), and
  says it in place of the block when nothing else fits, never "nothing
  remembered yet".
- Where a sentence ends is Unicode's default sentence boundary (UAX #29,
  section 5), the same for every alphabet: "。", "।", "؟", "։", "።" end a
  sentence as "." does, a full stop inside a number ("1.0.26") or before a
  lower-case word ("e.g. the") does not, a line break does. Until 1.0.29
  only the Latin ". ", "! " and "? " were read, so a memory in Chinese or
  Hindi was cut after any character.
- A memory none of whose sentences ends in its first 1,200 characters
  (Thai, which ends sentences with a space; an unpunctuated list; chat in
  lower case after full stops, "ok. then i left.", which the annex reads as
  one sentence; a run of emoji) is cut after a word, or after a character
  as a reader sees it, and marked "…", as in 1.0.29: it is never left out
  for that alone; the cut shows at least 40 characters as a reader sees
  them, so where fewer fit the memory is left out and named: 40 Thai or
  Chinese characters are about 120 bytes, Thai with its marks or letters
  written with combining accents take two or three code points each, and
  a family emoji of four joined people is one character of 25 bytes, so in
  those scripts a small block leaves such a memory out sooner than one in
  Latin letters (counted in code points, as in the first form of this
  change, they showed down to 6 characters). A memory whose first
  character, as a reader sees it, is longer than the room is left out too
  (until 1.0.29 it showed its date and "…").
- A memory past the fifth in a large block, written with an empty
  observation, shows the whole sentences of its first 1,200 characters, or,
  when no sentence ends in them, its start cut after a word; "..." after it
  as before. Until 1.0.29 the 1,200th character could fall inside a word.
  Memory engine 6.17.0.
- A cut after a sentence carries no mark, as before. A cut never
  ends on a sign that belongs to the character after it (U+0600 ARABIC
  NUMBER SIGN and the other Prepend signs of UAX #29, rule GB9b, now read
  by every cut of the block).
- With `reader`, the section of changes never takes what the first memory
  needs, and that is now its first whole sentence, where it was a fragment
  of about 40 bytes: at the tightest budgets (in the tests, 400 tokens with
  a first sentence of 48 characters) the section holds one line less, and
  the change behind it is told at the next read.
- The blocks of a benchmark's shape change where the last memory was cut
  after a word: that fragment is left out, and a shorter memory after it
  may come in. Measured once, on one LoCoMo conversation: no more answers
  lost than a second read of the code of before changes by itself; the
  benchmarks whole are not measured ([Honest limits](docs/guide/limits.md)).

### What is different

- **During a restart of the API**, measured with
  `scripts/caddy_restart_check.sh` (1.0.28's image, two restarts and two
  recreations of the API's container, each 3 to 11 s to ready, while
  clients wrote small and 300 KB memories and read `/health`, one request at
  a time each): with 1.0.28's Caddyfile 3,235 of 4,231 answers were Caddy's
  502, writes and reads alike; with this one 0 of 743, each request held
  until the API answered (8.3 s at the most), no write stored twice, every
  write answered 201 stored. With eight clients writing at once, three runs
  gave 2 of 1,344, 4 of 1,311 and 2 of 1,469 answers 502: writes that went
  out in the instant the API closed its connections as it stopped (the four
  whose error was kept: `connection reset by peer`), none stored, none sent
  again, as HTTP wants of a proxy ("A proxy MUST NOT automatically retry
  non-idempotent requests", RFC 9110 section 9.2.2).
- Caddy tries again every 250 ms for up to 20 s, and only a connection that
  could not be made: the API's port refused, from the moment it stops
  listening to the moment it listens again. A restart longer than 20 s
  still answers 502, after 20 s. A request that went out to the API as it
  stopped (one still running past the 5 s it is given, or one sent in the
  instant it closes its connections) is not sent again by Caddy. Under
  Caddy, Go's transport still sends again, once, a request that failed on a
  kept-alive connection the API had closed, when HTTP lets it: a GET, HEAD,
  OPTIONS or TRACE, or a request with no body and an `Idempotency-Key`. A
  write, a request with a body, is never sent twice by the proxy: whether it
  was made is for the client to find out, or to make safe to send again with
  an `Idempotency-Key`.
- A POST's body is kept across the failed connection by Caddy itself from
  2.11.4. Before, the failed connection closed it and the retry answered
  502 (`invalid Read on closed Body`, or `body closed by handler`) while a
  GET was held and served: on Caddy 2.8.4 with the same 20 s of tries, 8 of
  349 writes, 36 of 924 with eight clients. A `caddy:2-alpine` install keeps
  the version it first pulled, which is why the image is now named by its
  version and its digest.
- Caddy's two logs (its own and the access log) delete the request's
  `Referer`, as they delete the path and the `Location` of a redirect.
- [Honest limits](docs/guide/limits.md) says, with the numbers measured and
  the version each was measured on, six ways the engine can still answer
  wrong, and what to do instead: a change told in the past tense, per
  writer; the judge closing facts that were still true on an agent's notes
  (5 of 6 closures on 12 Nov 2026); a correction told as a new memory or
  posted with a day and no time; facts read from an agent's notes with the
  wrong subject or time (about 8 in 10 right); one person as two subjects,
  and which `user_id` can be given a name; and a context block that does
  not say when the answer is missing.

### Limits

- During an outage longer than the hold (the API down, not restarting),
  every request waits 20 s and is answered 502. Each one waiting keeps its
  connection and its place in Caddy for those 20 s, so a client that sends
  more while it waits has more of them waiting; Caddy keeps no copy of a
  body (no `request_buffers`). How many Caddy can keep waiting at once, and
  what that costs it, was not measured.

### Security

- The `Referer` is the address of the page that made the request, path and
  query whole: a page of the dashboard sends it to its own origin
  (`strict-origin-when-cross-origin`), so the access log kept the address it
  otherwise deletes. Caddy's logs now keep neither.
- Caddy sends a request to the API again only when no connection could be
  made, so it never sends a write twice; a client that sends a write again
  does so with an `Idempotency-Key`, or the write may be made twice.
- No change to who may read what. A memory of 16,000 characters made of a
  full stop and spaces, or of closing marks, took the first form of this
  change minutes to cut (that form was never released): the
  sentence boundaries are one pass over the text, a few milliseconds.

## 1.0.29

1.0.28 with an edit of a memory that no longer brings back a fact you
forgot nor undoes a correction you made; each fact's id in the facts the MCP
tools `korely_get_facts` and `korely_add` print, and a context block that
shows as history the memory of a fact a caller changed; a key's last use on
the API Keys page and in `GET /admin/keys`; a writer whose connection drops
before it answers asked again at once; a dashboard that says a
failed read as a failure, shows every action on a touch screen, asks before
a fact is forgotten and fits a phone; and an acceptance run that tells the
checks it could not run from the ones that failed. Nothing to run: no
migration and no new setting.

### Before and after upgrading

- A key's last use (`last_used_at` in `GET /admin/keys`, the Last used
  column of the API Keys page, `manage list-keys`) is written at most once
  a minute per key: a use within a minute of the one written leaves it as
  it is, so it can be up to a minute earlier than the key's latest request.
- **An edit of a memory no longer brings back a fact you forgot, nor undoes
  a correction.** Up to 1.0.26, `PATCH /v1/memories/{id}` extracted the new
  text again and wrote every fact it stated as new: a fact of that memory
  you had forgotten by hand came back true, even when the edit only fixed a
  typo ("I live in Paris" -> "I live in Paris!"), and a correction you had
  made of one of its facts ended when the new text did not state it. Now:
  - a fact of the memory whose last word is yours that it is over stays
    over, whatever the new text says: you forgot it (`POST
    /v1/facts/{id}/forget`), corrected it (`PATCH /v1/facts/{id}`) or posted
    it in the past tense (`POST /v1/facts` with `tense` `past`), also when
    the row you forgot came from another memory or from `POST /v1/facts`,
    and also when another memory said the fact again since, whatever
    became of that memory (forgotten, erased, edited): only a fact you post
    again (`POST /v1/facts`) is a later word than your forget;
  - a correction you made of one of the memory's facts stays true when the
    memory is edited ("I live in Paris", corrected to Lyon, then the text
    edited to "I live in Paris!": Lyon stays true, Paris stays over).
  To make a forgotten fact true again, post it: `POST /v1/facts`. Nothing to
  do on upgrading; a fact an edit made true again before the upgrade stays
  as it is (forget it again if it should not be).
- An MCP client that reads the lines of `korely_get_facts` or `korely_add`
  finds each fact's id at the end of the fact's first line, `  (fct_...)`,
  as `korely_search` has printed it since 1.0.13; the rest of the line is
  the one of before.
- A program that matched the words of the 401 for a malformed key ("a key of
  this install is ...") reads the new sentence; the status and the code,
  `invalid_key`, are the same.
- Nothing to do: the dashboard is served by the install, so it changes with
  the upgrade. No setting, no migration, no route and no answer of the API
  changes.

### Security

- No change to who can read or write what. A key's use is written less
  often, and nothing new is recorded about it.

- No change to who may read or write what. The rule protects a forget and
  a correction: until 1.0.26 an edit by any key with `memories:write` (or
  the dashboard) could make true again a fact the end user had asked to
  forget, or end a value they had corrected.

- No change to who can read or write what. A call asked again goes to the
  writer that made it, with its key, in its region (no region writes with
  another region's writer), and the log line names the class of the failure,
  never the provider's words.

- No change to who can read or write what on an install of one's own: one
  more label the trail may carry.

- No change to who can read or write what: the dashboard's pages say their
  failures, show their buttons on a touch screen and ask before a fact is
  forgotten; no route, answer or permission changes.

### What the store answers differently

- **The honest limit of 1.0.27 is gone: an edit that says again a value you
  corrected no longer writes it again.** Up to 1.0.28 a new text that still
  said the old value ("Sofia works at Acme Corp" corrected to Beacon Labs,
  then the text edited with a sentence more) wrote Acme Corp again, dated at
  the edit, and a judge that reads the relation as one value at a time
  could close the correction. Now the old value stays closed, the judge is
  not asked, and the correction stays true; the answer names the old value
  in `kept_forgotten`. The same holds down a chain of corrections (Paris to
  Lyon to Nice, then the text edited to say Lyon: Lyon stays closed, Nice
  true), since a correction of one of the memory's facts keeps that memory
  as its first writer. Proved with judges written by hand in the tests, not
  measured with a real model. Memory engine 6.16.0.
- **`PATCH /v1/memories/{id}` answers `kept_forgotten`**: for each fact of
  that memory the edit does not make true again, the `fct_` id of the row
  you forgot, corrected or posted in the past tense. The same list with
  `WRITE_ASYNC` on (the answer comes before the new text is extracted) or
  off. It is a new field; the rest of the answer is as before, and those
  facts are not in its `facts`.
- A forgotten fact the new text states again is not written: no new row,
  and the row you forgot keeps its dates, its sources and its count, so
  nothing the new statement would have closed is closed. The same fact is
  the same subject, relation and value as the store names them (the rule
  that makes a repeated fact one row); a restatement the store reads under
  another relation is another fact. A forget committed while the new text
  is being extracted is seen.
- What the rule leaves as before: a fact closed by a newer value (not by
  you) is written again by an edit that states it, and judged as any new
  fact; after you post the fact again (`POST /v1/facts`) an edit restates
  that new row, and if you forget the posted row too the edit holds it
  again; another memory of yours that never stated the fact, edited to say
  it, writes it as a new memory would; a plan of the fact that comes true
  is written as before; a past statement is written and judged as before.
  A correction made before 1.0.27 is recognised by the same records the
  agent notices read to call a change "corrected" (not checked on stores
  older than those records). Memory engine 6.14.0.

- **MCP: every fact `korely_get_facts` and `korely_add` print ends with its
  id**, `fct_...`, the one `korely_correct_fact` takes, where `korely_search`
  puts a result's. `korely_correct_fact`'s description and the server's
  instructions sent an agent to "the ids korely_get_facts and korely_search
  return", and only `korely_search` with `types=facts` printed one: an agent
  that read the facts had no id to correct. The description named them
  `fact_`; it says `fct_`.
- **Context block (`GET /v1/context`, `korely_get_context`): the memory of a
  fact a caller changed is shown as history.** After a correction (`PATCH
  /v1/facts/{id}`, `korely_correct_fact`), a forget of the fact (`POST
  /v1/facts/{id}/forget`), or a fact written with `POST /v1/facts` that
  ended it, the memory that stated it carries "(true when said, changed
  later)" after its day, the mark a memory whose facts were all superseded
  has had since 0.1.23, until the memory's text is edited: a change counts
  against the text it was made on. A memory with another fact still true was
  shown unmarked: after a correction of "renewal in October" to November
  the block had November among the facts and "her renewal is in October"
  among the memories, under a note that calls the memories the verbatim
  source of truth. A closure read from a later memory changes nothing,
  since that memory is in the block too, dated after it: a store no caller
  corrected gets the blocks of before. Not measured with a model reading the
  block.
  Limits: the mark is on the whole memory, also on what it says that still
  holds (those facts stay among the facts above it); a fact two memories
  state, one of them edited after the change, still marks both; the same
  fact posted with `"tense": "past"`, which ends it in place, marks nothing,
  since the store counts a fact ended only by its tense as still standing.
- **The 401 for a string that has not the shape of a key** says "a key is
  kor_self_ followed by 43 characters and this one is not: check that it
  was pasted whole; your keys are at .../keys" (`kor_live_` on Korely
  Cloud). It said "a key of this install is ..." and no way forward, on the
  Cloud too.

### What is different

- **A key's use is written once a minute, not on every request.** Every
  authenticated request wrote `last_used_at`, an UPDATE and a commit on the
  key's row per call, for a page that shows the day. Now a use is written
  when the one on the row is a minute old or there is none, and the
  database decides it in the statement too, so two requests that each read
  the row before the other wrote it write once (`keys.LAST_USED_EVERY`,
  `services/keys.verify_api_key`). Nothing else is recorded about a use:
  no address, no device, no tool.

- **A model call that gets no answer at all is asked again, twice, before
  the memory goes back to the queue.** A connection refused, reset or closed
  before the provider answered, or a provider name that did not resolve, is
  now retried the way a 429 or a 5xx already was: after 0.5 s, then 1 s (up
  to a quarter less at random), the rule of openai-python and
  anthropic-sdk-python. Up to 1.0.28 such a call sent its memory back to the
  queue at once and rested the drain of its whole region for a minute (then
  2, 5, 10 and 30 minutes if it happened again before any memory went
  through), so one connection closed before the answer (seen on 15 Nov 2026,
  during a measure on a computer that went to sleep) made every memory of
  the region wait. The call is asked again of the same writer, with the same
  key, in the same region; never of another region's writer.
- **What still rests the region as before**: a key or a credit the provider
  refuses (401, 402, 403) is not asked again; a call the install's own gate
  stops (a spending cap, a brake) is not sent; a call that times out on
  this side is not asked again here (the drain counts it against its
  memory); and a provider that does not answer three times in a row rests
  its region as any outage does. Each retry writes one INFO line, `[llm] no
  answer from the provider, asking again in <s> s: <failure>`, the failure
  by its class and the length of its message, never the message.
- A call the provider received and processed before the connection broke
  may have been billed by the provider; asked again, it can be billed once
  more. The install counts only the call that answered, as it did before for
  the call that broke.

- **A read that fails is said, never drawn as an empty account.** Facts and
  Memory Graph drew "No facts yet" and "No graph yet ... Add a memory or two"
  under a failed read, as if the account were empty; Agents, Requests and
  the Audit log said a failure with no way to try again, and the Audit log
  told a reader to look in "the API log". These five pages now say the
  server's sentence with Try again, as the other pages do (none after a 403,
  and only once the wait a 429 names is over), and draw their empty state
  only from an answer. The Audit log's Show reads again when the filter is
  unchanged (it did nothing), and closes the event that was open: the open
  event was a place in the list, and with new events on top it opened
  another event's details. A "Show more" of Facts that fails says so above
  the list it keeps, a "Load older" of the Audit log below it, and the note
  goes once the list is read again (a filter, Show, a fact forgotten).
- **Every action shows on a touch screen, and forgetting a fact asks
  first.** The buttons a row shows when the mouse is over it (a fact's
  Correct and Forget, on the Facts page and in the graph's side panel; a
  project's Edit, Archive and Delete) are hidden only on a device that can
  hover (`@media (hover: hover)`, the condition of Tailwind's own `hover:`);
  on a phone or a tablet they are always shown. They were invisible there
  and still took a tap: a tap on the empty end of a fact forgot it. Forget
  now asks, naming the fact, as deleting a memory and revoking a key do.
- **A phone shows the whole key and the whole fact.** Below 768 px each API
  key is a card: name, key, last used, expiry, then the project menu,
  Rotate and Revoke, which were off the screen to the right. A long end
  user id or a long word in a fact breaks inside the fact instead of
  pushing the Facts page sideways.
- **Contrast.** In the dark theme the filled blue and red buttons write in
  dark ink, as shadcn/ui's blue theme pairs this blue (4.9:1, 3.6:1 before),
  and errors are a lighter red (5.5:1 or more on their note, 3.3-3.7:1
  before); in the light theme errors are a darker red (5.4:1 on their note,
  4.1:1 before). Every status written in a colour of the palette is its 700
  shade, and its 400 shade in the dark theme: the amber warnings (Usage's
  "No rate for ...", Settings, Webhooks; 2.1:1 on white before), the green
  confirmations (Webhooks' test sent, Settings, the Save of a correction on
  Facts and in the graph; 2.5:1 before), Home's error when a key cannot be
  made (the theme's red; 3.8:1 before) and the Audit log's error badges
  (4.1:1 on their tint before). The sign-in, setup and consent pages, on a
  dark ground of their own, write their blue button in dark ink (4.8:1,
  3.7:1 before) and their small grey text lighter (5.9:1 or more, 3.7-4.0:1
  before). Measured on the colours themselves with WCAG 2.2's formula
  (`tests/test_the_screen_reads_in_both_themes.py`), at rest: not the
  colour a button takes under the mouse, and not in every browser. Still
  under 4.5:1: the grey labels on grey chips (4.4:1, light theme), the blue
  "Default" badge of a project (4.49:1 light, 4.25:1 dark), and the greyed
  rows of a revoked key (1.9-3.3:1).
- **Memories: "Written by" is the agent.** The column shows the memory's
  `agent_id` and, under it, the tool it came through (`via Claude Code`)
  when the tool named itself; a memory written over REST with an
  `agent_id` read "—". The memory's details say `via <tool>` where they
  said `written by: <tool>`.

### API

- `GET /v1/audit` documents one more value of `actor`, `billing`, which an
  install of one's own never writes.

### Tools in the repository (nothing to do for an install)

- **The acceptance says which checks it did not run, and fails only for a
  failure.** On an install with no model key the checks of what a model
  extracted failed on every release run and a real failure hid among them
  (the acceptance of 1.0.20 to 1.0.28: 108 passed, 8 failed, the same
  eight). `scripts/acceptance.sh` asks the install whether a model writes
  (`GET /admin/models`) and, when it says none and nobody gave a model key,
  prints seven checks as `not run` with the reason, needs a model key: the
  moat's three readings (today reads Basic, April reads Priority, April
  does not read Basic, which passed on an empty reading), extraction in the
  consumption, the forgetting and the correction of a fact, the
  categories. A model key given (`GOOGLE_API_KEY`, or a model key in the
  install's own `.env`, read only for whether it is empty) and an install
  that says none is a failure, "the install says a model writes", and the
  seven run and fail too: the key did not reach the writer. An answer that
  says neither runs them. The verdict, one for both scripts (`verdict` in
  `scripts/acceptance_checks.sh`), prints `N passed, N failed, N not run`,
  names what was not run, exits 1 only for a failure, and on a run with
  checks not run says what that run does not show instead of "the
  installation does what it says". Of the eight, "and the install still
  runs on the one it had", a provider key refused after a save, now
  compares with what the install had before (a key, or none), where it
  asked for a key set and failed on an install with none. The eighth, the
  browser's (it logs in, every page loads and the modals work), is not one
  of these: on 1.0.27 and 1.0.28 it failed on "it closes with the X", so
  a run with no model key still exits 1 until that is mended.
  `scripts/acceptance_survives.sh` did the same silently: without
  `GOOGLE_API_KEY` its fact counts passed on 0 against 0 and its
  SECRET_KEY block was skipped without a word; those are now not run, and
  said so, and with a key "April still reads April" runs even if no fact
  was extracted (it was skipped, and now fails).

## 1.0.28

1.0.27 with comments rewritten, for the public tree: the review of 1.0.27's
public copy found a comment that described a part of Korely Cloud alone, and
three lines that named internal records. From 1.0.26, read the 1.0.27 entry
below: that is the upgrade.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers.

### What is different

- Comments and changelog lines describe the code without naming a part of
  the Cloud or an internal record.

### Security

- No change to who can read or write what: only comments and changelog
  lines changed.

## 1.0.27

1.0.26 with a write sent again with its `Idempotency-Key` made once (`POST
/v1/memories`, `POST /v1/batch`); a `SECRET_KEY` that can be rotated without
losing the erasures' proofs; security headers the application says itself on
every answer; a Rotate and a mark on the keys that end soon on the dashboard's
API Keys page; a correction no longer tied to the memory of the fact it
corrected; a start that says it is not ready while the vectors' model loads;
the upgrade of a folder install.sh made written down; one seam more for what
an account's erasure must keep past its cascade. From 1.0.26: the migration
below is the one thing to run; read "Before and after upgrading" if a proxy of
yours sets `Referrer-Policy` or `Content-Security-Policy`, if a client sends
an `Idempotency-Key`, or if a monitor waits for `healthy`.


### Before and after upgrading

- **One new setting**, `SECRET_KEY_FALLBACKS`, empty by default:
  nothing changes until you rotate `SECRET_KEY` ([Rotating
  SECRET_KEY](docs/guide/operations.md#rotating-secret_key)).
- **A proxy of yours in Caddy's place**: the API now sends, on every page of
  the dashboard, `Referrer-Policy: strict-origin-when-cross-origin` and a
  `Content-Security-Policy` (`script-src 'self'; worker-src 'self' blob:;
  frame-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors
  'none'`), and `Referrer-Policy: no-referrer` on every other answer. A proxy
  that overwrites them keeps its own; the shipped Caddyfile now adds
  `X-Frame-Options` and `Referrer-Policy` only where an answer has none.
  Update `deploy/Caddyfile` with the release, as always.

- **A migration** (`c4e2a9d7b1f3`): a new table, `agent_idempotency_keys`,
  empty. The image runs it at its start; nothing is filled in for the
  writes made before. Going back to 1.0.26 needs the downgrade first: with
  the 1.0.27 image, `alembic downgrade b75be07d8d20`, then start 1.0.26; a
  retry after that is a new write, as before.
- The worker's hourly purge deletes the keys past their 24 hours, beside
  the records it already trims.
- A client that sent an `Idempotency-Key` before (it was accepted and
  ignored) now gets what the header promises: the same key with the same
  request answers the first memory or job, and the same key with another
  request is a 422. A client that sends one key for every request must send
  a new key per request.

- Nothing to do: the dashboard is served by the install, so it gets Rotate
  and the end notice with the upgrade. Scripts that read `GET /admin/keys`
  or `GET /admin/keys/lifetimes` find new fields beside the old ones (API,
  below); nothing they read before changes.

- **A folder install.sh made is upgraded by hand, and the steps are now
  written.** Asked for another `--version` in such a folder, install.sh
  still stops; its message now gives the address of the steps
  (`docs/guide/operations.md`, "Upgrading", "An install made by
  install.sh"). It pointed to a section of the README that did not exist.
  The steps are one block to paste, run in `sh -e`: the release's four
  files checked against the sha256 its own install.sh carries, and nothing
  changed in the folder unless every check passes; a dump and a copy of
  the release it leaves (`korely-before-<new>.tar`, the way back);
  `KORELY_IMAGE=ghcr.io/korely-ai/korely:<new>@sha256:...` in `.env`, the
  digest read from main's install.sh, so the image stays pinned to its
  content as install.sh pins it; `release=` in `.korely-install`; then
  `./korely start`. It goes only to the release main's install.sh names,
  the newest. The block ran against the public v1.0.21 on a folder with a
  stand-in database; the start and the way back were not run
  (`docs/guide/limits.md`).

- **A correction made before the upgrade keeps its memory.** The rows are
  not rewritten: a fact corrected with 1.0.26 or earlier still names the
  memory of the fact it corrected, and an edit or a forget of that memory
  still closes it. Corrections made after the upgrade name none.
- **A monitor or a script that waits for `healthy` waits for the model.**
  The image's `HEALTHCHECK` passes only once `/health` says `ready: true`;
  up to 1.0.26 it passed at the first answer, while the model was still
  loading. A failing part (`status` `degraded`) stays healthy, as before.
- **A client that calls right after a start gets refusals it did not get.**
  With `EMBEDDING_PROVIDER=local`, in the first seconds after a start (1.3
  to 7.5 s, below) a search, a context or a fact write with a new relation
  used to wait for the model and answer as usual. Now they are answered at
  once: a search and such a fact write with a 503 and `Retry-After`, a
  context without the memories' part (`degraded: true`). The Python SDK
  raises these 503s with their `retry_after` and does not retry by itself,
  and a load test that restarts the API counts them as failed requests.
  Wait for `ready: true` after a start, or retry after `Retry-After`.

- Nothing to do. `core/extensions.Part.account_closing` is new, and its
  default does nothing.

### Security

- **`SECRET_KEY` can be rotated.** A new `SECRET_KEY` made every earlier
  erasure unfindable by the person's id (`GET /v1/audit?user_id=`), a
  restore's replay of the erasures refuse to run, and the provider, key and
  models saved on the screen and an OAuth client's secret unreadable, so
  after a leak the safe move cost the proof of every erasure. Now the old
  value goes in `SECRET_KEY_FALLBACKS` (newest first, comma separated), as
  Django's setting of the same name: every lookup and every opening of a
  sealed value tries `SECRET_KEY`, then each fallback; nothing new is ever
  made or sealed with a fallback. `manage reseal-secrets` seals again under
  the new key what a fallback sealed, an OAuth client's secret included,
  which no save seals again; it exits 2 when a value opens with no key.
  Dropping a fallback loses what only it can find, as changing the key did
  before: the erasures made under it are found by their `audit_id` alone,
  and the trail and the webhook deliveries write such a person's id again.
- **The dashboard's pages say what they may run.** Until 1.0.26 they said
  only `frame-ancestors 'none'`: any script of any origin a page was made to
  load would run. Now only the page's own scripts run, frames come only from
  its own origin, and plugins and a foreign `<base>` are refused; directives
  not named (styles, images, fonts, connections) stay open. It is a list of
  origins, not a policy of nonces.
- **A page of the dashboard tells another site its origin, never its
  path** (`strict-origin-when-cross-origin`, the browsers' default), and
  every other answer of the application says `no-referrer`, a 500 included;
  a proxy in front that overwrites the header sends its own instead. Until
  1.0.26 only the shipped Caddyfile said `no-referrer`, for every answer.

- **A key that leaked can be rotated from the dashboard with no overlap.**
  Rotate's "Now" ends the old secret at once (`old_key_expires_in_hours`
  0), and the dialog says to choose it for a leaked key; until 1.0.26 that
  took a call to the API, and the screen offered only Revoke, which stops
  every agent on the key. The keys guide now asks for one key per agent or
  machine, so that rotating or revoking the one that leaked leaves the
  others working.

- The written upgrade of a folder install.sh made keeps the image
  pinned to its content, by its digest, as install.sh pins it, so a tag
  moved on the registry is not run; and it checks the release's four files
  before any of them replaces the folder's.

- **An erasure of a memory still erases a correction of its facts.** A
  correction no longer names the memory of the fact it corrected (below),
  but it is made of that fact's words (its subject, and its relation or
  object when you gave only one of them), so it keeps that memory as its
  first writer, as the database recorded it up to 1.0.26, and `DELETE
  /v1/memories/{id}?erase=true` deletes it with the facts the memory alone
  stated, as before: also when the correction was corrected again, or came
  back after a fact that closed it was forgotten. One another memory states
  since stays, as every fact other memories still assert. Without this the
  erasure would have kept the correction, and the extraction's words in
  it.

### What the store answers differently

- `GET /admin/scopes` says that `admin` reaches every project of the
  account through `/admin` alone, and that on `/v1` and the MCP an admin key
  reads and writes its own project only. The behaviour is the one of before;
  a test now holds it.
- The answers of `DELETE /v1/memories/{memory_id}` and `DELETE
  /v1/agents/{agent_id}` are the same, keys and order included, now through
  a declared model.
- The 422 of a query parameter a `GET` of `/v1` does not take is the same;
  the document now says it.
- The 403 of `DELETE /v1/users/{id}/memories` is the same; the document's
  403 now names `previous_secret_cannot_manage_keys`, the old secret of a
  rotated key refused since 1.0.26 when the erasure would revoke a key,
  which until now only the operation's text said.

- **`POST /v1/memories` and `POST /v1/batch` honour `Idempotency-Key`**, as
  the IETF draft "The Idempotency-Key HTTP Header Field"
  (draft-ietf-httpapi-idempotency-key-header-08, 22 Oct 2026) describes.
  Up to 1.0.26 a client that retried a write after a timeout stored the
  memory twice and, on the Cloud, paid two writes (a code review finding,
  15 Nov 2026). Now the same key with the same request answers what the
  first made, with `Idempotent-Replayed: true`, and writes and counts
  nothing again: the memory with `201`, as that request wrote it (its id,
  the text and ids sent, its status and times now, and `facts: []`; GET
  /v1/memories/{id} reads it as it is now), the job with `202` (its id,
  status and count now); the same
  key with another request is a 422 `idempotency_key_reused`; a retry while
  the first is being made is a 409 `idempotency_key_in_use`; a key holds 24
  hours from its write and belongs to its account and project; a write
  that does not commit (a refusal, a quota's 429) keeps no key; what the
  first made and this key cannot read (a memory deleted since, a job
  another key confined to an end user queued) is a 404
  `idempotent_target_gone`, nothing written again; an erasure takes the
  keys of what it erased, a batch's when any of its rows is erased, and the
  same request sent again is written again, a batch every row of it.
  Without the header nothing changes. The store
  keeps the SHA-256 of the key and of the checked request, never the text
  ([Retrying a write](docs/guide/api.md#retrying-a-write-the-idempotency-key);
  the limits in docs/guide/limits.md).
- A retry answered from a write made before is in the audit trail as the
  read of what it made (`memories:get` with no facts read, or `batch:get`,
  `meta.idempotent_replay`), not as a second write.

- **The API Keys page rotates a key.** A Rotate on the row of each key that
  rotates (a live key a person made) asks when the old secret stops, from
  Now to 7 days with 24 hours chosen first, calls `POST
  /admin/keys/{id}/rotate`, and shows the new secret once, saying until
  when the old one works; the row then says it too, until it ends. "Now"
  is the choice for a key that leaked, and it stays offered when the
  choices could not be read. While the call is out the dialog does not
  close. When no answer comes back from the install (the connection
  dropped, a timeout, a proxy's 502 or 504, an unhandled 500), the page
  does not say the key was not rotated: it reads the key again and says
  whether its secret changed. If it did, with the old secret still
  working, the page says until when and that a rotation again would end
  that secret at once, and offers no Rotate again from the dialog; a
  refusal of the install's own (409, 422, 429 and the like) is still said
  as not rotated, try again. A connected app's key has no Rotate (it
  renews its own secret; the route answers it 409). Up to 1.0.26 the
  rotation of 1.0.23 was in the API only, and the screen rotated a key by
  making another and revoking the first.
- **A key that ends soon is said before the day.** Within the notice the
  webhooks get (`warning_days`, 14 days), the page marks the key beside its
  date ("Ends in 3 days"), in red with the hours on its last day, and Home
  names the keys that end soon, the nearest first, with a link to rotate
  them. Anthropic's 7 days and 1 day are the model: the mark starts with the webhooks' two weeks, earlier, and its
  last day is the 1 day. A connected app's key, whose secret lasts an hour
  and renews itself, is never marked. Up to 1.0.26 the page showed only
  the date, and "Expired" once it was too late.
- The key dialog's name field asks for one key per agent or machine, named
  after it, and the keys guide says why: a key works from any machine it is
  copied to, and the dashboard shows when it was last used, not where from
  ([One key per agent or machine](docs/guide/keys-and-limits.md#one-key-per-agent-or-machine)).

- **A correction outlives an edit or a forget of the memory of the fact it
  corrected.** `PATCH /v1/facts/{id}` (and the MCP's `korely_correct_fact`,
  and the dashboard's correction) writes the corrected fact with no source
  memory, as `POST /v1/facts` writes one: `source_memory_id` null,
  `source_memory_ids` empty. Up to 1.0.26 it carried the corrected fact's
  memory, so every rule that reads a memory's facts took it for one of them:
  an edit of that memory closed it, its forget closed it, and the corrected
  fact stayed closed by the correction, so nothing was true any more (found
  on 15 Nov 2026: "Sofia works at Acme Corp" corrected to Beacon Labs, then
  the memory edited or forgotten). Now a forget leaves Beacon Labs true and
  Acme Corp closed. An edit leaves Beacon Labs true when the new text no
  longer says Acme Corp. When it still does, the edit writes Acme Corp
  again from those words, as a new fact dated at the edit that the judge
  weighs against the correction like any other, and a judge that reads the
  relation as one value at a time can close the correction (tested with a
  scripted judge that does; not measured with a real one): an edited text
  is extracted whole, and that is the engine's rule, not changed here
  ([Honest limits](docs/guide/limits.md)). A source takes away only
  what it created, as Graphiti's `remove_episode` deletes only the edges the
  episode created. Without its memory the correction is also weighed
  against that memory's other facts, as a fact you post is. Whose words the
  correction carries is unchanged: `model_used` `correction` when you named
  the subject, the extraction's model when the subject is the extraction's
  (memory_core 6.6.0).
- **A memory whose only true fact was corrected shows no category.** The
  Memories page's categories, and the usage report's memories per category,
  count the true facts a memory produced; a correction is no longer one of
  them, so the memory falls out of the category of the corrected relation.
- **While the model loads at the start, nothing waits for it.** With
  `EMBEDDING_PROVIDER=local` the model loads after the port opens, about 1.3
  s with the files in the machine's cache and 7.5 s without (Docker, two
  CPUs, 7 Nov 2026). Up to 1.0.26 a request that needed a vector meanwhile
  waited for its turn behind the load, and a client with a short limit gave
  up: the Claude Code hook's `GET /v1/context` at the start of a session,
  after its 8 s, eleven times since 18 Oct. Now such a request is answered
  at once, as one past its account's places at the embedder is: `POST
  /v1/memories/search` 503 `search_unavailable` with `Retry-After`, `GET
  /v1/context` 200 with `degraded: true` and the facts, a memory written
  201 with its vector computed by the worker about a minute later, and a
  fact written or corrected with a relation new to the vocabulary 503
  `unavailable` with `Retry-After` and nothing written. The worker's own
  vectors wait for the model as before.
- **A fact write refused by the embedder says so.** `POST /v1/facts`,
  `PATCH /v1/facts/{id}`, the MCP's `korely_correct_fact` and the
  dashboard's correction answer 503 `unavailable` with `Retry-After` (5 s)
  when a relation new to the vocabulary needed a vector and this machine's
  embedder refused it, its account's places taken or its model loading.
  Up to 1.0.26 they answered `model_unavailable`, "a model the write needs
  did not give a usable answer", which sent the reader looking for a
  broken model.

### What is different

- `docs/guide/api.md`, "One memory for a team of agents", and an entry in
  `docs/guide/limits.md`: agents that share a memory each write with their
  own `agent_id` and read without one (or with `reader`, which filters
  nothing). A write is weighed against the facts of every agent of the same
  end user, so one agent's change closes another's fact; a read with an
  `agent_id` keeps that agent's facts alone, so the agent whose fact was
  closed, reading with its own id, sees neither value. Which agent wrote a
  fact is in `GET /v1/facts` (`agent_id`), not in the context block. Tests
  hold both sides, through the store and through `GET /v1/context` and
  `GET /v1/facts` with `reader` and `agent_id`. No change in what the store
  answers.
- `docs/guide/operations.md` has an "Upgrading" heading over the upgrade of
  a git checkout and of a tarball, which had none.

### API

- `DELETE /v1/memories/{memory_id}` declares its answer (`MemoryDeletion`:
  `id`, `status`, `erasure` and `facts_deleted` in an erasure's answer only,
  `facts_invalidated`, `facts_reopened`, `audit_id`), and `DELETE
  /v1/agents/{agent_id}` its own (`AgentDeletion`: `agent_id`,
  `memories_deleted`, `facts_deleted`, `facts_reopened`,
  `read_marks_deleted`, `audit_id`). The document gave both answers no
  fields, so `facts_reopened` was in no schema.
- The 422 of every `GET` of `/v1` says that a query parameter the operation
  does not take is refused, one error per name in `detail` (`loc`
  `["query", <name>]`, `type` `extra_forbidden`), and, on `GET
  /v1/context` and `GET /v1/facts`, that `run_id` is taken and not read.

- `POST /v1/memories`, `POST /v1/batch`: the request header
  `Idempotency-Key` (1 to 255 printable ASCII characters, quoted or bare;
  else 400 `idempotency_key_invalid`), the response header
  `Idempotent-Replayed: true` on an answer made from a request made before
  (declared on the `201` and the `202`), and the refusals 404
  `idempotent_target_gone`, 409 `idempotency_key_in_use` and 422
  `idempotency_key_reused`, each in its status's description in the
  OpenAPI.

- `GET /admin/keys` (and the answer of a create, a move and a rotation)
  says of each key whether it rotates: `rotates`, true for a live key a
  person made, false for a revoked, expired or refused one and for a
  connected app's. It is the route's own test of the key
  (`keys.rotates`): `POST /admin/keys/{id}/rotate` takes a key with
  `rotates: true`, unless the account may not make a new key, which the
  route asks first and refuses as it refuses a create.
- `GET /admin/keys/lifetimes` adds what a screen offers for the old secret
  of a rotation: `old_secret_choices` (`hours` and `label`: 0 "Now", 1, 24,
  72 and 168 hours) and `old_secret_default_hours` (24, what the rotation
  takes when `old_key_expires_in_hours` is left out).

- `GET /health`: `ready`, false only while the process is starting, and
  `embeddings.state` `warming` with `since` while the local embedder loads
  its model (it said `unknown`, "no vector has been asked for yet"). Both
  are said to an address on the internet too. `status` is unchanged: `ok`
  while warming. A readiness probe is for this, "waiting for an application
  to perform time-consuming initial tasks, such as ... loading files, and
  warming caches", told apart from an application that failed (Kubernetes,
  Liveness, Readiness, and Startup Probes).
- `PATCH /v1/facts/{id}`: the answer's fact, read back with `GET
  /v1/facts`, has `source_memory_id` null.
- `POST /v1/facts`, `PATCH /v1/facts/{id}`, `PATCH /admin/facts/{id}`: a
  503 can also be `unavailable` with `Retry-After`, the embedder busy or
  loading (above).

### Tools in the repository (nothing to do for an install)

- **`scripts/release.sh` runs the suite on a database of its own**,
  `korely_test_release_<version>_<pid>`, made by `make test-db` and dropped
  at its end, however it ends (`make test-db-drop`, new, which refuses the
  database the test Postgres makes for every checkout, the default of
  `TEST_DB`). It used the
  Makefile's default, `korely_test`, which every checkout on the machine
  shares, and the serial pass met a table a branch had left there: 3,438
  errors (13 Nov 2026). The Makefile's comment said release.sh passed a
  name of its own; now it does.
- **The suite empties the whole schema of the database it is given**
  (`tests/conftest.py`, `engine`), as `scripts/check_migration.py --wipe`
  does and with its function, instead of dropping the tables this tree
  declares: a table the tree does not know, with a foreign key to one it
  does, no longer stops the run. It refuses, before any statement, a
  database whose name does not say `test`, that script's rule.
- **The checks of a public copy name their containers after the run's
  report folder**, so two sessions checking two copies at once no longer
  remove each other's database: the three names were fixed, and each run's
  cleanup removed them by name. A run removes its containers however it
  ends, a closed terminal included (its trap took INT and TERM alone, and
  went on with the next step after one), and it ends by naming the
  containers of the check another run left, in its output and in
  `containers-left.txt` of its report.
- **The acceptance's browser check signs in as a person does**
  (`scripts/browser_sign_in.mjs`): on an install with no model key it
  expects the dashboard's first screen and presses its Skip for now; with a
  writer it expects none. `scripts/acceptance.sh` asks the install which one
  it is (`GET /admin/models`) and passes it as `WRITER`. The check went to
  `/keys` straight after the login, met the first screen there and never
  found "Create key" (the acceptance of 1.0.21 to 1.0.23); the page loop
  called the first screen, met fourteen times, fourteen pages that load. A
  page that sends the browser elsewhere now counts as broken, and on a
  failure the whole of what the browser checks printed follows in the
  acceptance's output, not its last eight lines. The check reads which
  screen it is on once the gate's reads are over, so a gate that answers
  after four seconds is not taken for the wrong screen. The logic of the way in
  and of the page loop runs on a fake page in `make dashboard-test`, and so
  in the suite (`scripts/browser_checks_on_a_fake_page.mjs`): a check
  switched off in it fails there. The checks that need a model key (seven
  in the run of 1.0.23) still fail without one.

## 1.0.26

1.0.25 with the old secret of a rotated key holding no `admin`, every
request that comes during the proxy's first name lookup waiting for it, and
a check of the public copy for lines that name what only Korely Cloud has.
From 1.0.25, the one thing to look at is the old secret, in "Before and
after upgrading" below; from 1.0.22, read the 1.0.25, 1.0.24 and 1.0.23
entries too.

### Before and after upgrading

- No migration and no new setting.
- **The old secret of a rotated key holds no `admin`.** During a rotation's
  overlap, a script that still sends the old secret to an `/admin` route
  gets 403 `previous_secret_has_no_admin` and nothing changes; one that
  erases with it an end user to whom a key is confined alone (`DELETE
  /v1/users/{id}/memories`) gets 403 `previous_secret_cannot_manage_keys`
  and nothing is erased. Send the key's current secret, the one the rotation
  answered with. Every other call of the key's scopes goes on working with
  the old secret until it ends.

### Security

- **A leaked key's holder no longer has `admin` with the old secret.**
  During the overlap (`old_key_expires_in_hours`, 24 by default) the old
  secret of an admin key was the key in full: its holder could rotate the
  key again with no overlap, end the new secret its owner had just taken
  and receive the newest (the security review of 14 Nov 2026), delete a
  project, which moves its keys, or set the model provider's key, which
  outlives the overlap (the skeptic's review of 15 Nov 2026). Now a request
  let in with the old secret holds the key's scopes but `admin`, as a key
  Stripe rolls keeps working for API calls (https://docs.stripe.com/keys):
  every `/admin` route refuses it as it refuses a key without `admin`, so
  it makes no webhook either (those made before stay), and an erasure that
  would revoke a key as it goes is refused to it. A rotation let in with the
  current secret a moment before the owner's own committed reads the key
  again under its lock, and is refused too. The key's current secret, and a
  person signed in to the dashboard, do all of it as before. For a key that
  leaked, rotate with `"old_key_expires_in_hours": 0`, or revoke it
  ([Rotating a key](docs/guide/keys-and-limits.md#rotating-a-key)).
- **The proxy's requests during the process's first name lookup are the
  proxy's.** Up to 1.0.25 only the request that started the first lookup of
  the names in `FORWARDED_ALLOW_IPS` waited for it: a request of the proxy
  that came while it ran was served with the proxy's address and `http`, as
  one relayed by a stranger (one login lock and one cap per network for
  every client relayed so, `/health` without its details), and the
  one-time `[proxy]` warning said, wrongly, that the proxy was not trusted
  (found on the Cloud's deploy of 14 Nov 2026). Now every request that
  comes before the first lookup has answered waits for it, until 2 s after
  it began; a lookup that fails is no answer, never an error of the
  requests waiting for it; and the warning is said, once the names have
  answered, of any peer seen meanwhile that they leave out.

### What is different

- `docs/guide/operations.md`, "Your own proxy in front", says again that a
  proxy of yours keeps the paths it logs, which carry end users' ids, and
  says `PUBLIC_BASE_URL`, which only `.env.example` said.

### API

- Every `/admin` route: 403 `previous_secret_has_no_admin` for a request
  let in with the old secret of a rotation; their 403 in the OpenAPI says it.
- `DELETE /v1/users/{id}/memories`: 403 `previous_secret_cannot_manage_keys`
  for the old secret of a rotation when the erasure would revoke a key.
- `GET /v1/ping` lists the scopes the secret sent holds: the old one's
  without `admin`.

### Tools in the repository (nothing to do for an install)

- **The checks a public copy of this repository passes before it is
  published also fail on a line that names what only Korely Cloud has**,
  by the names the code the copy leaves out calls itself and the words a
  sentence says them with, a sense of its own a public file gives one of
  those words allowed phrase by phrase, with why. A test runs the same check
  at the gate, and the ten lines the security reading of 1.0.25's public
  copy found are rewritten.
- Two lines of the 1.0.23 entry pointed to notes the public copy does not
  carry; they now say what they meant where they are.

## 1.0.25

1.0.24 with one test setting moved, for the public tree: the check of
1.0.24's public copy found the tests' shared set-up naming a setting of
Korely Cloud's alone. From 1.0.22, read the 1.0.24 and 1.0.23 entries below:
that is the upgrade.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers.

### What is different

- The tests' shared set-up no longer names a setting of the Cloud's.
- A test now runs the public copy's check for traces of the Cloud and of the
  private repositories at the gate, on the files the public tree will hold,
  next to the check for the team's names.

### Security

- No change to who can read or write what: only tests changed.

## 1.0.24

1.0.23 with one test docstring rewritten, for the public tree: the check of
1.0.23's public copy found a test docstring that named a member of the team
that builds Korely. From 1.0.22, read the 1.0.23 entry below: that is the
upgrade.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers.

### What is different

- A test's docstring says "the review's probe" where it named the reviewer.
- A test now runs the public copy's check for the team's names at the gate,
  on the files the public tree will hold (CHANGELOG cut as the generator
  cuts it), so such a line stops a release before its tag.

### Security

- No change to who can read or write what: only a test docstring and a test
  changed.

## 1.0.23

### Before and after upgrading

- **The API believes the shipped proxy alone about where a request comes
  from**: the image sets `FORWARDED_ALLOW_IPS=caddy`, the name of the proxy
  service in `docker-compose.yml`, where 1.0.22 said `*` and believed every
  peer. With the shipped compose (and `install.sh`'s setup, with or without
  Caddy) there is nothing to do. **Before upgrading**, if a proxy of yours
  stands in Caddy's place, put it in `.env`: `FORWARDED_ALLOW_IPS=<its name,
  address or network>` (docs/guide/operations.md, "Your own proxy in front").
  Without that line every client appears with your proxy's own address
  (one login lock for everybody, the caps per network shared), the API
  takes every request for plain HTTP (`X-Forwarded-Proto` is not believed
  either, so an address it builds from the request says `http://`; the
  OAuth and MCP addresses it advertises come from `PUBLIC_BASE_URL`, or
  from `DOMAIN`, and do not change), `/health` keeps its
  details from the callers it relays, and the API's log says so once
  (`[proxy] a request carried X-Forwarded-For ...`). A
  `FORWARDED_ALLOW_IPS=*` you set yourself is kept, and keeps the old
  behaviour. uvicorn's own reading is off (`--no-proxy-headers` in the
  image's command): a `command:` of yours that repeats the old line with
  `--proxy-headers` must drop that flag, or uvicorn reads the headers first
  and the application then takes every request for one relayed by a
  stranger (`/health` keeps its details from everybody, and the log line
  above).
- **A migration** (`b75be07d8d20`): `agent_api_keys` gets three columns,
  `previous_key_hash` and `previous_expires_at` for a rotation's old secret
  (below), with a unique index on the first, and `rotated_at`, when the
  current secret was made. The image runs it at its start. Nothing to set.
- **Going back to 1.0.22 needs the downgrade first**: with the 1.0.23 image,
  `alembic downgrade 57a77fbaad61`, then start 1.0.22. An old secret still
  in its overlap stops working at once; the new one goes on.

- **A report or an alert on the trail's `erase` counts erasures only**
  (below). From 1.0.23 a memory forgotten is `forget` and a fact closed with
  `/forget` is `fact_invalidate`; one that should go on counting them adds
  those verbs. Rows written before keep `erase`: the forgets among them are
  the `memories:delete` rows without `meta.erase`, the `facts:forget` rows
  (`meta.endpoint`), and the dashboard's deletes of a memory, which have a
  `mem_` `target_id` and neither `meta.endpoint` nor `meta.erase`. A refused
  `memories:delete` written before without `meta.erase` may have been a
  refused forget or a refused erasure: the refusals before the act did not
  say. Nothing is rewritten.
- **A `GET` of `/v1` with a query parameter it does not take is a 422**
  (below). Take the parameter out, or fix its spelling (`userId` is
  `user_id`): for `as_of` on the context, `known_as_of` builds the block as
  the store knew it on a date, and `GET /v1/facts?as_of=` says what was
  true on one. The SDKs (Python and JavaScript, every tagged release), the
  command line, the MCP and the n8n node 0.1.1 send none; the n8n node
  0.1.0 sent `run_id` to the context and the facts, which those two routes
  still take and do not read. A script of yours with a parameter a route
  never read gets the 422 after the upgrade.
- **`GET /v1/users` lists end users with nothing live** (below), with zero
  counts and `last_active: null`. A script that read the list as "the
  active end users" keeps those with `memories` or `facts` above zero.

- **The dashboard's Playground** asks and shows what it did before for an
  account the server serves no part of the product to, which is every
  account of an install of your own: nothing to do there.

### Security

- **An erased person's text is no longer written again by a retry.** A
  memory's write met by an erasure of its end user that committed right
  after it answered 500 although the memory had been written (and then
  erased), and a client that retries a 500 wrote the text again, after the
  erasure (below). Nothing else changes in what is stored, shown or
  logged.

- A container on the compose network, or port 8000 published by mistake,
  could choose the address the login lock, the LOGIN audit row and the caps
  per network read, by sending `X-Forwarded-For` (review of 6 Nov 2026).
  Now only the peers `FORWARDED_ALLOW_IPS` names are believed
  (`korely_agent/core/proxies.py`, which reads the headers with uvicorn's
  own middleware, from the right of `X-Forwarded-For`). A name is looked up
  again, on a thread of its own and at most every 5 s, when a peer its last
  answer did not include sends the headers. The request that starts the
  process's first lookup waits for it (at most 2 s), and in this release
  that one alone: the proxy's requests that come while it runs are served
  as a stranger's, and the one-time `[proxy]` warning says so wrongly
  (1.0.26 makes them wait). After it no request waits for a lookup, so the
  proxy recreated at another address is believed from its first request
  after the lookup that request starts, and its old address until a lookup
  drops it. Whatever answers to the name on the compose
  network is believed as the proxy. A lookup that fails for a while keeps
  the last answer; only "no such name" empties it.

- `api_key_id` is the id of a key, which opens nothing; a key of a project
  reads the ids of the keys that acted in its project, an admin key's acts
  from the dashboard there included. The trail holds no new content: the
  dashboard's lists write one row per end user shown, ids and counts only.

- Nothing changes in the Self-hosted product's OAuth: its MCP server keeps
  PKCE with S256.

### What the store answers differently

- **A write that an end user's erasure meets answers what it wrote**:
  `POST /v1/memories`, `korely_add` and the batch import (every door that
  writes a memory), and `PATCH /v1/memories/{id}`, read the memory back
  after their commit to answer with it (its `created_at` and `updated_at`
  are the database's clock). An erasure of its end user (`DELETE
  /v1/users/{user_id}/memories`) that committed in between left nothing to
  read, and the request answered 500 after the write had happened. Now the write
  reads the memory back in its own transaction, before the commit: it
  answers 201 (or 200) with the memory as it wrote it, and the erasure,
  which came after, has erased it. Found by the review of 14 Nov 2026;
  `tests/test_a_write_answers_what_it_wrote.py` puts the erasure in that
  moment. Nothing to do before or after upgrading.

- **A key rotates in one call**: `POST /admin/keys/{id}/rotate` gives the
  same key (id, name, project, scopes, end users) a new secret, shown in
  that answer only, and the old secret works `old_key_expires_in_hours`
  more (24 by default, at most 168, `0` ends it at once, never past the
  key's own end). `old_secret_expires_at` says until when, in the answer
  and in `GET /admin/keys` (null once it has ended, or the key is revoked).
  `expires_in_days` as at creation; left out, the secret keeps the lifetime
  the current one was given, counted from when it was made, never past the
  most a key made now may last (3650 days on an install of your own). Two
  rotations at once take turns. Rotating again ends an earlier overlap;
  revoking the key ends both secrets; a revoked or expired key, or a
  connected app's, is a 409 `key_not_rotatable`. Up to 1.0.22 a key was
  rotated by making another and revoking the first.
- **A key made through the service's code lasts at most 3650 days**,
  whatever door made it (`create_api_key`): the API and `manage issue-key`
  refused more already, and a rotation now does too.
- **Every answer to a key that expires says when**: the header
  `Korely-Key-Expires-At` (ISO 8601, UTC, to the second), on REST, `/admin`
  and the MCP door, a refusal by the route after the key was accepted
  included, a 500 of an unexpected failure not; an old secret in its
  overlap says its own end (or the key's, if that comes first). A key that never expires, and a
  connected app's, send none. Up to 1.0.22 the end reached only the
  webhooks (`key.expiring`, `key.expired`) and the listing.
- **`GET /admin/keys/lifetimes` follows the install's ceiling on a new
  key's lifetime**, where it has one (`max_days`, and no `never` among the
  `choices`); an install of your own has none and answers as before.

- **`GET /v1/users` lists every end user the project holds anything of**,
  as `DELETE /v1/users/{id}/memories` finds them (services/end_user_places.py):
  those whose memories are all forgotten or whose facts are all closed, a
  name declared, the reads of a named reader, what was learned of them,
  until their erasure; `memories`, `facts` and `last_active` still count
  what is live, as `GET /v1/agents` does for an agent. Up to 1.0.22 only the
  end users of live memories and facts were listed, while the erasure took
  the others' data too, so a queue of erasures built from the list skipped
  them (reviews of 1 and 14 Nov 2026). A confined key lists its own end users
  only, as before; the agent filter reads the places an agent namespace
  reaches. Each table is read once (what is live counted with `FILTER`).
  What the list does not see: [Honest limits](docs/guide/limits.md#honest-limits).
- **`GET /v1/agents` with a key confined to some end users lists the agents
  of their forgotten rows too**, with zeros, as a key of the whole project
  does; it was given no seed, and its `used` counted only agents with
  something live.
- **The trail names the key that made each call**: `api_key_id` on every
  event of `GET /v1/audit` and of the dashboard's Audit log
  (`GET /admin/audit`), the id `GET /admin/keys` lists, never the key; null
  for an operator signed in to the dashboard, the command line and the
  worker. The table always held it; the answers left it out, while the
  dashboard said "the key that made it" (review of 1 Nov 2026). The Audit
  log shows it when an event is opened.
- **A forget is `forget` in the trail, not `erase`**: `DELETE
  /v1/memories/{id}` without `erase`, the MCP's `korely_forget_memory`
  without `erase` and the dashboard's Delete without it, a refusal of them
  included. A fact closed with `POST /v1/facts/{id}/forget` (or the MCP's
  `korely_correct_fact` that closes) is `fact_invalidate`. An erasure stays
  `erase`. `action=erase` listed memories whose text was still stored.
- **The dashboard's lists of memories and facts are filed where each row
  lives**: one trail row per project and end user whose memories or facts
  the page showed, with the ids of theirs, as the text the Audit log opens
  already was. Up to 1.0.22 one row with the end user asked for, none for
  the whole list, and no project for the whole account's, so
  `GET /v1/audit?user_id=anna` did not find that the screen had shown
  Anna's memories (review of 6 Nov 2026). A list that found nothing is one
  row with what it asked for. The rows of one list are written in one
  transaction and share `meta.call`, an id of the call: the Requests page
  and the Home page's chart count the call once (an admin key's list of 50
  end users counted 50 reads). Each row says every kind the call read (an
  empty list for an end user it showed none of), and the memories' are
  filed as the page read them, so one erased in between is still in the
  trail. The dashboard's search, and the lists of a part of the product an
  install may not carry, are filed as before
  ([Honest limits](docs/guide/limits.md#honest-limits)).
- **Every `GET` of `/v1` refuses a query parameter it does not take**: a
  422 with one `extra_forbidden` error at `["query", "<name>"]` for each
  such parameter, and a `message` that names the first, the close one it
  may mean and every one the route takes (`query.as_of is not a parameter
  here. Did you mean known_as_of? This endpoint takes: ...`). Up to 1.0.22
  `as_of` on the context was ignored and the block answered with the facts
  true today (review of 31 Oct 2026), and `GET /v1/facts?userId=anna`
  answered with every end user of the key (review of 14 Nov 2026). The key
  and its scope are asked first (401, 403). `run_id` on the context and
  the facts is taken and not read (above).

### What is different

- **The dashboard's tab is titled "Korely"**, the name its sign-in page
  already used; until now the tab named the product Korely Agents.

### API

- `GET /v1/audit` events: `api_key_id` (string or null), and `forget` among
  the values of `action`. `GET /admin/audit` events: `api_key_id`.
- Every `GET` of `/v1` (a part's routes included): 422 for an undeclared
  query parameter, one error per parameter.
- Audit events of one call filed once per end user carry `meta.call`.

### Tools in the repository (nothing to do for an install)

- **The test that hung in the CI's run of 1.0.22 (14 Nov 2026).**
  `test_two_processes_upgrade_one_new_database` (`tests/test_migrations.py`)
  starts two `alembic upgrade head` on one new database; one of them was
  killed at 300 s, having printed only its first two lines. The upgrades
  were not slow and did not deadlock each other: one from an empty database
  takes 0.8 to 1.2 s on two processors (measured in the suite's image with
  `--cpus=2`), and a cycle of locks would have been broken by PostgreSQL
  within a second, with an error. The test's helper read the two processes'
  output through pipes, one process after the other. The process that takes
  the migrations' lock first writes 9,419 bytes of log before its commit
  lets the other one in, and that is the second process started in 14
  races of 20: nobody reads its pipe while the first one is waited for. A
  pipe holds 64 KiB, but only 8 KiB for a user who already holds 1,024
  pipes (`fs.pipe-user-pages-soft`, measured on Linux 6.12), and then the
  second process blocks before its commit, holding the lock the first one
  waits for. Reproduced with the real upgrades and 8 KiB pipes: the old
  helper hung in 3 rounds of 6, the waiting process having written 128
  bytes, the CI's two lines; the new one passed 6 of 6. Whether the CI's
  runner (a new image, Ubuntu 26.04 of 11 Nov 2026) had pipes that small
  that day is not measured: the suite's own process held 5 pipes
  throughout the 2,072 tests in which they were counted. The helper
  now sends each process's output to a file of its own, as the downgrade
  walk's helper already did, so no process waits for another's output, and
  a run past its time is failed with what every process had written, the
  one holding the lock included. Two new tests: two plain processes, one
  writing a mebibyte before it lets the other go (it hung with the old
  helper and passes now), and a process past its time (killed, every
  process's output in the failure). A process that cannot start (its
  program missing) no longer leaves the ones started before it running
  (the review of 14 Nov 2026; a third test). Nothing changes in the product: an
  install's start (`deploy/entrypoint.sh`) runs its migrations one
  `alembic` process at a time, its output read by the container's log as
  it comes, and each process holds the one migrations lock in its own
  transaction, never while it waits for another lock.

## 1.0.22

### Before and after upgrading

- **`install.sh` installs no release older than 1.0.9**: `--version` with an
  older release (and a `--from-local` checkout of one) stops before anything
  is downloaded, saying that 1.0.9 is the first release it can install and
  that the older one is installed by hand, as its own README says. 1.0.9 is
  the first release published under the repository's present name (1.0.9
  below): the images before it are under the old one, which the script does
  not pull, and 1.0.8 was never published. Up to 1.0.21, the releases
  published since are 1.0.9, 1.0.10, 1.0.11, 1.0.17, 1.0.18 and 1.0.21. A
  release's copy of the script checks only its own release's files: another
  `--version` stops at once, saying to use that release's own `install.sh`
  or `--unverified`; with `--unverified`, a version never published stops at
  the download of its files, asking whether it is a release of the
  repository. `--version 1.0.7 --unverified` passed this check and failed
  further on, with a message that did not say why (found on 13 Nov 2026).
  This also refuses `--build` of a release before 1.0.9, which the 1.0.21
  script accepted.
- **A migration** (`57a77fbaad61`): `agent_memories` gets a column,
  `graph_sync_claimed_by`, and a trigger that clears it whenever a memory's
  claim changes. The image runs it at its start, as every migration. Nothing
  to set.
- **Going back to 1.0.21 needs the downgrade first**: with the 1.0.22 image,
  `alembic downgrade b6e2d9f4a8c1`, then start 1.0.21. The 1.0.21 image
  stops at its start on a database at a revision it does not know.
- **The restart that installs 1.0.22 still waits once**: a memory 1.0.21 was
  extracting when it stopped carries no stamp, and goes back to the queue
  after `DRAIN_STALE_MINUTES` (15 by default), as before. From the next
  restart on, what follows applies.
- **A direct connection to Postgres**: each process now holds a lock on its
  own database session (below), so `DATABASE_URL` must not go through
  PgBouncer, or any pooler, in transaction mode (docs/guide/operations.md,
  "The database connection"). The shipped compose connects directly.
- **The image's command ends open requests 5 seconds after a stop**
  (`--timeout-graceful-shutdown 5`), then runs the shutdown that gives the
  memories back, inside Docker's 10-second stop timeout. If you start the
  API with a command of your own, add the flag, with a value below your stop
  timeout.
- **A conversation logged without a `user_id` no longer keeps its
  exchange order in the context block** (below). If the memories you write
  with only an `agent_id`, or that an assistant writes through MCP with no
  ids, are the turns of one person's conversation and should read as they
  were said, write them with `user_id`, the end user the conversation is
  with (an agent that writes for that person passes both). What is stored
  is not rewritten: turns already stored with no `user_id` keep the search's
  order from now on. An agent's notes, a team's memory and an assistant's
  notes need nothing: that is the change.

### What the store answers differently

- **A project's name may be as long as the door says, 128 characters.**
  Until 1.0.21 a name of 65 to 128 characters, which `POST /admin/projects`
  accepted, made a slug longer than its column and the create answered 500
  `internal_error`. The slug is now cut to 64 characters (never ending on a
  dash, the `-2`, `-3` of a clashing slug included), so those names are
  created; past 128 the answer is still 422, `name: String should have at
  most 128 characters`, which the dashboard now shows instead of "Something
  went wrong". The length is counted after the spaces around the name are
  taken off, at both doors (create and rename): a name of spaces only is
  now refused with 422 (it was created empty, with the slug `project`), and
  a name of 128 characters with a space around it is taken. Existing
  projects are unchanged.
- **The requests views leave out the dashboard's own reads.**
  `GET /admin/requests/summary`, `/admin/requests/daily` and
  `/admin/requests` counted every read in the audit trail, the reads the
  dashboard makes when an operator opens a page included: an account no
  agent had called showed 12 reads, and the Home page and the Requests page,
  read a few clicks apart, disagreed (0 against 12). They now count the
  calls of keys and apps (and the dashboard's changes, such as a fact
  corrected); the dashboard's reads stay in `GET /admin/audit`. The summary
  and the daily series both start at midnight UTC of the first day of the
  range (the summary started `days` days back to the second). The plan's
  counting does not change: it never counted the dashboard.

- **In `GET /v1/context` (and `korely_get_context`) only an end user's
  turns are printed as one exchange.** Since 0.1.23 the block prints a run
  of consecutive turns of one end user (nothing else of theirs written
  between them) in the order said, at the place of the most relevant of
  them. Until 1.0.21 the memories with no end user counted as one end
  user's, so two notes written one after the other, by one agent or two,
  or by an assistant through MCP with no ids, read as one exchange: the
  older was printed first and the newer, the closer to the question,
  behind it, and in a 400-token block, where one memory fits, the newer was
  cut to a few words or left out (the memory of our own team of agents,
  13 Nov 2026: 5 of 41 memories just written, read back with their own
  words, came second). Now a memory with no `user_id` is in no run and
  keeps the search's order, whoever wrote it (an `agent_id`, an id of
  spaces, an MCP client's name) and whatever its `run_id`. It is the rule
  the judge follows since 1.0.19 (memory_core 6.9.0), for the same reason:
  with no end user the store cannot know the memories are one person's.
  An end user's turns, written by an agent or not, are printed as before,
  and only that end user's own writes, by any agent, break a run between
  two of them. LoCoMo and LongMemEval write every turn with an end user:
  80 blocks of their shape built in the tests (written with and without an
  agent, read at 400 to 4,000 tokens) are identical to 1.0.21's. No
  benchmark has been run again (docs/guide/limits.md).

- **A restart no longer holds the memories being extracted, and their
  person, for `DRAIN_STALE_MINUTES`.** Until 1.0.21 a deploy, a rollback or a
  crash left the memories the worker was extracting `processing`, and every
  later memory of the same person (account, project, end user) waited with
  them, until the 15-minute clock gave the claim back: `processing` in
  `/v1/events`, and no new facts in the reads meanwhile (seen on the Cloud's
  deploy of 1.0.19: a memory written 20 seconds before the restart and two
  written after it became `ready` 15 minutes later; none was lost). Now each
  process that drains holds a key the database keeps alive for as long as
  the process is connected (an advisory lock on a connection of its own),
  and stamps its claims with it:
  - at a stop (SIGTERM, as `docker compose` sends) the API gives the
    requests still running 5 seconds, cancels what is left (an MCP client's
    open stream never ends by itself: with uvicorn 0.52.4 and no limit, the
    server was still waiting when Docker killed it, and the shutdown never
    ran), and the worker gives back every memory it holds: they are
    `pending` at once, and the process starts no other one. The memory
    being extracted at that moment is extracted again by the next process:
    one more model call for it. The same at the end of
    `python -m korely_agent.worker`;
  - after a stop that does not get that far (a kill, a crash, Docker's stop
    timeout running out first), the next drain of any process finds that no
    session holds the key of that process, and puts its memories back in the
    queue at once.
  Proven by tests with a real process killed with SIGKILL while it held a
  memory: the next drain took that memory, and one of the same person
  written after it, at once; and with a uvicorn server holding an open
  stream, which ran its shutdown 5 seconds after SIGTERM
  (tests/test_a_restart_gives_its_claims_back.py). Not yet measured on a
  deploy of the Cloud.
- **A memory a live process holds is not given back while that process is
  connected to the database.** A second API, or a separate worker
  (`RUN_WORKER=false` and `python -m korely_agent.worker`), leaves it alone.
  The clock still takes back any memory held longer than
  `DRAIN_STALE_MINUTES`, stamped or not, as before.
- **What still waits for the clock**: a claim with no stamp. That is the
  memory of a write that waits for its facts (`WRITE_ASYNC=false`) cut by
  the restart, a memory claimed by a release before 1.0.22, and a claim in
  the instant between the claim and its stamp. Without PostgreSQL, or when
  no key can be taken (logged as an ERROR, `[holder] no key ...`), every
  claim is the clock's, as before, and is not stamped.
- **A process that keeps running after its own lock session ended** (the
  database restarted, the session ended by an administrator,
  `idle_session_timeout`) takes its key again at the start of its next
  drain, before it gives back anything, so it never takes its own memories
  from itself. Until then another process may read it as ended and give
  its memories back, a whole person at a time, and claim them; its group
  stops before its next memory as soon as that memory, or the one it has
  just extracted, waits to be extracted again (back in the queue or
  claimed by another), and gives back the rest it still holds. The memory it was extracting is extracted a second time, and only
  one of the two writes lands (the claim token, memory_core 2.11.0): one
  more model call, never a wrong write. Proven by tests that end the lock
  session of a running process: with a give-back of one person's worth the
  memories were written M1, M2, M3, and with one memory sent back to the
  queue alone (as an edit does) the group stopped and the next drain wrote
  it before the later one. The same rule holds for a memory edited while
  its group waits: the group stops there and the person's memories are
  extracted again in their order.
- **A give-back waits on no row while it reads whether a process lives**:
  it locks the rows first, then reads `pg_locks`, so a process whose key
  came back while the give-back waited on a row keeps its claim (proven by
  a test that holds the row with an unrelated write meanwhile).

- **A webhook URL whose name the resolver failed for now** (its temporary
  failure, `EAI_AGAIN`) is refused as before (400 when it is registered,
  `refused: ...` at a delivery), and says `host could not be resolved now`
  instead of `host does not resolve`. A name that does not exist, or that
  did not resolve within the lookup's 5 seconds, says what it said.
- **`korely_search`'s NOTE says how to read a cut result whole by its
  kind.** With `full_text`, an answer that cut results ended "Ask with a
  smaller limit, or read a memory whole with GET /v1/memories/{id}"
  whatever it cut, and that route reads no fact. An answer that cut only
  memories ends as in 1.0.13, byte for byte; one that cut facts alone ends
  "Ask with a smaller limit." (no door reads one fact by its id).
- **The context block, unchanged.** `GET /v1/context` and
  `korely_get_context` build their block as in 1.0.21, byte for byte, with
  the same `stable_hash`. The block's code now has a place where a part of
  the product can add a section after the memories, in the room they leave
  and in at most a quarter of the budget; an install of your own has no
  such part.

### What is different

- A test's docstring in the public tree no longer names a Cloud feature that
  is not released (the last one of the kind 1.0.21 left).

### The dashboard says what failed, and keeps you signed in (QA of 14 Nov 2026)

Nothing to do before or after upgrading: the dashboard ships in the image.

- **Only a 401 signs you out.** When the dashboard opens it asks the install
  whether the session it keeps is valid. Until 1.0.21 any failure of that
  read (a 500, a 429, a 503, the install restarting) deleted the session and
  showed the sign-in page with nothing said. Now the session is kept and the
  page says why it could not be checked, with Try again, and Sign out if you
  prefer. The Cloud's sign-in follows the same rule, and also ends the
  session when the server answers that its account no longer exists (404
  `not_found` on `GET /hosted/account`), saying so on the sign-in page. A
  `Retry-After` longer than a year is read as a year, and a wait longer than
  a browser timer keeps (24.8 days) still ends at its moment.
- **A refusal that names a wait says when.** A 429 or a 503 with
  `Retry-After` is said as "Try again after 14:32 (in 12 minutes)" on every
  page, and Try again comes back when that moment does; pressing it at once
  used to be refused again. A sign-in locked after too many wrong passwords
  says the time on your clock instead of the server's UTC timestamp.
- **A 403 is said as a refusal, without Try again.** Setup said "Could not
  reach this install. Is the service running?" and Settings offered Try
  again to an operator who is not the install's administrator; both now show
  the install's sentence (who can set the model) in a grey note.
- **One note per cause.** When several reads of a page fail together, the
  cause is said once (the Webhooks page drew three copies, one sentence run
  into the next; Memories two).
- **No more white screen.** A page that stops while drawing leaves a note in
  its place, with the sidebar and the other pages working; an answer that is
  a web page instead of data (a proxy's maintenance page) is said as such;
  the Memory Graph says when the browser has no WebGL 2.
- **Smaller fixes**: the Usage page's failure has Try again and looks like
  every other (the Cloud's Plan & usage page too); the memory column takes
  the free width of the Memories table (it was cut to about ten letters at
  1280 px); long agent names, memory text and webhook URLs wrap instead of
  running out or being cut alike; the Create key dialog's help sits under
  the Name field, and the Project field has its own; Add endpoint says what
  it still needs ("Choose a project, or Every project.").

### Security

- Nothing changes in what is stored or shown: the new column holds a random
  number per process, no account's data, and the API never returns it. The
  liveness is read from PostgreSQL's `pg_locks` view, which the product's
  own database role can read without any new privilege.

## 1.0.21

1.0.20 with three comments rewritten, for the public tree: 1.0.20 runs on the
Cloud but never reached the public repository, because the review of its
public copy found comments that named a Cloud feature not out yet. From
1.0.18, read the 1.0.20 and 1.0.19 entries below: that is the upgrade.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers.

### What is different

- Comments in the identity rule's code and tests describe the rule without
  naming a Cloud feature that is not released.

### Security

- No change to who can read or write what: only comments and test
  docstrings changed.

## 1.0.20

1.0.19 with one function moved, for the public tree: 1.0.19 never reached
the public repository, because the public copy's own suite failed on it.
Everything 1.0.19 says below applies to 1.0.20 unchanged.

### Before and after upgrading

- Nothing to do. No migration, no setting, no change in what any route or
  tool answers. From 1.0.18, read the 1.0.19 entry below: that is the upgrade.

### What is different

- The function that lists the projects of an account's imports not yet done
  served only the Cloud's agent cap, yet it lived with the batch imports
  shared by both products. The public tree, which carries no Cloud package,
  shipped it called by nothing, and its dead-code test failed. It now lives
  with the Cloud's quotas; the batch module keeps the one condition both read
  ("a job not yet done"), so the worker and the cap still count the same jobs.
- A new check of the private repository runs the dead-code scan on the tree
  the public copy keeps, so a function only the Cloud calls fails where it is
  written, not at release time.

### Security

- No change to who can read or write what: the function that moved runs the
  same query, from the Cloud's package, for the same caller.

## 1.0.19

### Before and after upgrading

- **A program that writes without a `user_id` or an `agent_id` starts
  failing after the upgrade.** `POST /v1/memories`, each row of
  `POST /v1/batch` and `POST /v1/facts` with neither id answer 422 with the
  code `identity_required` and write nothing; a batch with one such row is
  refused whole, as for any bad row. An id made only of spaces, format
  characters (such as U+200B ZERO WIDTH SPACE) or combining marks names
  nobody and counts as neither. Before upgrading, look for writes that send
  neither id and give each one: `user_id` for the person the memory belongs
  to, `agent_id` for the agent that writes it. A program that writes for one
  person only can send any stable id, its own name for instance. `run_id`
  alone is not enough. A key confined to one end user (`end_users`) already
  gives its writes that end user and needs nothing. The SDKs and the
  `korely` command line send the ids they are given and no others: a call
  that gives none gets the 422 (`korely add ... --user-id <id>` or
  `--agent-id <id>`).
- **A program that wrote without ids and now sends a `user_id` starts a
  second memory.** Nothing stored is rewritten, and the judge weighs a fact
  only against the facts of its own end user: the facts written before the
  upgrade with no ids are not compared with those written after it with a
  `user_id`, so a change written after the upgrade does not close an old
  fact that had no id, and a read that names no `user_id` shows both.
  Correct or forget the old one by hand (`PATCH /v1/facts/{id}`,
  `POST /v1/facts/{id}/forget`). Moving the old rows to the new id once,
  with SQL on your own database, is possible and is not done by the
  upgrade. Sent with an `agent_id` and no `user_id`, the new facts and the
  old ones are still weighed against each other about the same subject
  (docs/guide/limits.md).
- **Assistants connected to this install's MCP (`/mcp`) need nothing.**
  `korely_add` with neither id is written where it was written before, in
  the project's memory with no end user, and the name the assistant gave
  when it connected (`clientInfo.name`, which the protocol requires) is
  what says who wrote it: it is kept on the memory as `client` and in the
  audit trail with the key, as before. Reads, the walls of confined keys
  and the judge see it as before, so the facts an assistant wrote before
  the upgrade and after it are one memory. A session whose client gave no
  name it can be told by gets the 422. Several agents that share one
  memory through MCP should each pass their `agent_id`: without it they are
  one writer, as before. The local `korely-mcp` of the Python SDK talks to
  REST: started without `--user-id` or `--repo-scope`, its writes that name
  nobody get the 422; start it with one of them.
- **What is stored stays as it is.** Memories and facts stored without
  ids are read, edited, corrected and forgotten as before. A
  batch job accepted before the upgrade is written as it was promised, its
  rows without ids included.
- No migration and no new setting. The judge's new rule for memories with
  no `user_id` (memory_core 6.9.0, below) applies from the next write; facts
  already stored stay as they are.
- Two answers change (below): deleting a
  project whose Default project writes in another region can now be
  refused, and an erroneous `/authorize` request is answered with a 400 in
  JSON instead of a redirect to the app. A script that deletes projects
  should read a 409 `project_region_differs`; an OAuth client that relied
  on reading its own error back from its redirect URI reads it from the
  400's body instead.
- On Korely Cloud, an agent name is counted once per project: the same name
  in two projects uses two of the plan's agents. An account that used one
  name in several projects may find itself nearer its cap, or at it, after
  the upgrade; its agents keep writing, and only a name new to a project
  past the cap is refused (429 `agent_cap_exceeded`).

### What the store answers differently

- A write with no identity is refused: 422,
  `{"detail": {"code": "identity_required", "message": "user_id or agent_id is
  required: say whose memory this is, with user_id (the end user it belongs
  to) or agent_id (the agent writing it); an id of spaces or invisible
  characters names nobody"}, "code": "identity_required", "message": "..."}`;
  in a batch the message names the row, `memories[3].user_id or
  memories[3].agent_id is required: ...`. It is checked before the plan's
  quota and the trial's writes on the Cloud: a refused write counts against
  neither. Why: without an identity every writer that sent none was read as
  one person, named `user`, and the judge weighed their facts as that
  person's (the rules of that writer closing each other, in the measure of
  memory_core 6.9.0 above; written with an `agent_id` there is no `user`).
  Mem0 refuses the same write.
- MCP: `korely_add` with neither id answers and stores as before (see
  above). A key confined to several end users still answers the 403 that
  asks for a `user_id`.
- What does not change: an edit of a memory (`PATCH /v1/memories/{id}`), a
  correction of a fact (`PATCH /v1/facts/{id}`, the dashboard's, the MCP's
  `korely_correct_fact`), a forget or a deletion keep the ids the row
  already has, and `POST /v1/users/{user_id}/names` names its end user in
  the path.
- An empty `user_id` or `agent_id` is still refused by its own rule; its
  message no longer says to omit the field: `must not be empty: give an id,
  or leave the field out where it may be left out (a write needs a user_id
  or an agent_id)`.
- **memory_core 6.9.0: in a memory with no `user_id` the judge weighs a
  fact against the facts of its own entity, with an `agent_id` or
  without.** Since 1.0.13 (memory_core 6.7.0) a fact of a memory written
  with an `agent_id` and no `user_id` was weighed, by meaning, only against
  facts about the same subject; a memory whose writes carried no ids at all
  was still weighed against the ten nearest facts of any subject. Now every
  memory with no `user_id` is weighed by entity: the facts whose subject is
  the new fact's subject, whose object is its subject, or whose subject is
  its object ("Acme employs user", then "user works at Globex", still meet,
  in an agent's memory too); a fact of another entity is no longer shown to
  the judge only because the two are near in meaning, and two facts that
  only share an object do not meet. With no end user the store cannot know
  the memory is one person's story, the reason the nearest facts of other
  subjects were ever shown. The price: two names of one thing ("Cloud" and
  "Korely Cloud", or the same name in another Unicode form, docs/guide/
  limits.md) are two subjects until an operator declares an alias
  (`POST /admin/aliases`), so a change told under the other name no longer
  closes the old value. Without ids the first person is stored as the
  subject "user": the alias to declare for a name is that name to "user",
  with no `user_id` nor `agent_id`.
- **A memory with a `user_id` answers exactly as before**: every query of
  the judge's candidates is the one of 1.0.18 (LongMemEval and LoCoMo write
  with one).
- Measured on 12 Nov 2026 on the memory of a team of agents written with no
  ids (43 memories, Gemini 3.1 Flash-Lite as writer and judge, the
  extraction recorded once and replayed, the judge asked again in each of
  three runs per version, every closure labelled by reading the two
  memories): wrong closures 19 of 41 with 1.0.18 and 12 of 30 with this
  version, none of them between two subjects (7 before). Outdated facts
  closed by the newer fact of the same subject: 14 and 18; closed, right by
  chance, by a fact of another subject: 7 and 0; outdated facts closed in
  all: 21 and 18. The 3 left open are one outdated version that no fact of
  its own subject says changed. What stays: rules of the writer named
  "user" closing each other (9 in three runs; written with an `agent_id`
  there is no "user"), and a cost already paid pointing to an estimate in
  the same memory (3), which the judge does not decide. Written with an
  `agent_id`, the same memory closed the same 6 facts before and after (5
  wrong, 1 right, two runs each).

### What is different

- **Deleting a project never changes the region its keys and data are
  written in.** What a deleted project held moves into the Default
  project, and from then on the Default project's writer writes it. When
  the Default project writes in another region (or follows the install's
  default writer while the deleted project chose a region of its own), and
  live API keys would move, or, without `?erase=true`, any memory, fact or
  batch job, `DELETE /admin/projects/{id}` answers 409
  `project_region_differs` and nothing is deleted. The message names both
  regions, what would have moved, and the two ways on: give the two
  projects the same region first (Edit on the Projects page, or
  `PATCH /admin/projects/{id}` with `region`; it applies from the next
  write), or revoke the project's keys and erase it. With `?erase=true` the
  check counts the keys left live after the erasure (keys confined to the
  erased end users are revoked by it) and, refused, the erasure is rolled
  back. An app connected over OAuth does not hold a deletion (its key is
  revoked, never moved), and a project with no live key and nothing in it
  is deleted as before. Projects of one region move as before.
- The answer of a deletion has a new field, `region`: the Default
  project's region, where what moved is written from now on (null when no
  writer serves it yet); it is the deleted project's own whenever live keys
  or data moved, while a key that no longer works (expired, revoked) moves
  whatever the regions. The dashboard's delete dialog says the rule before
  the click, shows the refusal's sentence, and the summary after a move
  says "Default writes in Europe" (or Global).
- **`/authorize` sends the browser only to the consent page.** An
  erroneous request (a scope the client did not register, such as
  `admin`; a missing or `plain` PKCE challenge; `response_type=token`; a
  resource that is not this server's MCP; a NUL byte in a field of the
  POST form; the network's hourly allowance found spent only when the
  request is written, under its lock, where the usual answer to a spent
  allowance stays the 429 given before the SDK runs) is answered 400 with the
  error in JSON (`error`, `error_description`, `state`), as the SDK
  answers when it cannot redirect, and with `Cache-Control: no-store`. It
  was a 302 to the client's redirect URI with the error in the query. The
  app's address is reached only from the consent page, after a person
  signed in and saw its host (approve or deny), as before.

### API

- New error code `identity_required` (422) in the list of `code`, on
  `POST /v1/memories`, `POST /v1/batch` and `POST /v1/facts`. The OpenAPI
  descriptions of `user_id` and `agent_id` on those three bodies say that
  one of them is required; the fields stay optional one by one.
- The MCP's `korely_add` description says what a call with neither id
  writes.

### Security

- No change to who can read or write what: the identity a write must carry
  is checked after a key's end users, so a key confined to some end users
  writes and is refused as before, and an MCP write that names nobody lands
  where it did before, in the memory with no end user, which no confined key
  reads. A refused write leaves no row in the audit trail, as every
  malformed write.
- memory_core 6.9.0 changes only which earlier facts the judge reads for a
  memory with no `user_id`: no security change.
- **Project deletion: no fallback from Europe to Global.** On Korely Cloud
  the Default project is Global: deleting an EU project without erasing it
  moved its keys, and its memories still in the queue, into Default, where
  the Global provider wrote them from then on, and neither the dialog nor
  the answer said so. Refused now, as above. Measured with the tests of
  this release (`tests/test_a_deletion_keeps_the_region.py`, on a local
  database with faked providers): the memory stays pending in the EU
  project and the key in it; not tried on the Cloud.
- **`/authorize` is no longer an open redirector** (RFC 9700 section
  4.11.2). Registration is open to any https address, and the MCP SDK's
  handler (`mcp` 1.30.0) sent its errors to the registered address: a link
  starting with this server's address, with `scope=admin`, took the
  browser to a site anyone registered, with no consent page. The handler's
  answers are now checked on the way out: a redirect passes only to the
  consent page the provider chose for that request, so an error the SDK
  adds later is caught the same way. Nothing was readable through it: no
  key, code or memory left.

## 1.0.18

### Before and after upgrading

- Nothing to do: no migration, no new setting, and no answer of the API,
  the MCP or the dashboard changes.

### Security

- **Dependencies with published advisories, moved to the first fixed
  release** (each one is at least two weeks old; nothing else moves):
  - `certifi` 2026.7.22 -> 2026.10.23, in the image: the CA bundle no longer
    trusts the emSign roots whose intermediate keys were compromised
    (GHSA-6q48-6c7w-9gw2). Korely's calls to model providers and webhooks
    verify TLS against this bundle.
  - `pyasn1` 0.6.4 -> 0.6.5, in the image: four quadratic-time decodings of
    crafted ASN.1 (GHSA-2qm8-x737-gmw5, GHSA-9m75-vc3g-4x39,
    GHSA-fm9c-5rcf-2q5p, GHSA-mm57-4v3p-rchx).
  - The dashboard: `vite` 6.4.3 -> 6.4.5 (the tool that builds it and its
    development server, not part of the built pages), and, through
    overrides in `dashboard/package.json`, `follow-redirects` 1.16.0 ->
    1.16.2 and `re2js` 2.8.6 -> 2.8.8.
  - `scripts/diagrams` (the tool that draws the README's diagrams, not part
    of an install), through overrides: `nanoid` 3.3.3 -> 3.3.18 and
    4.0.2 -> 5.1.16, `lodash-es` 4.17.21 -> 4.18.0, `katex` 0.16.47 ->
    0.18.2.
- `docs/DEPENDENCIES.md` lists the new versions.

### Tools in the repository (nothing to do for an install)

- **`scripts/release.sh` refuses a release whose CHANGELOG entry is not on
  top under its own heading** (`## <version>`, with no `(Unreleased)`),
  before it changes anything. The script writes `VERSION`,
  `pyproject.toml` and `install.sh`, never the CHANGELOG's text, and
  `v1.0.17` was tagged with `## 1.0.17 (Unreleased)` on top; the 1.0.17
  entry's heading is now `## 1.0.17` on main (the tag stays as it is).
  Tested in `tests/test_a_release_carries_its_own_heading.py`.

## 1.0.17

### Before and after upgrading

- Nothing to do: no migration, no new setting, and no answer of the API,
  the MCP or the dashboard changes.

### What is different

- **The README says what is in this repository**: the memory, projects,
  agent notices, the MCP server, the REST API and webhooks, the dashboard
  and the benchmark scripts. Korely Cloud runs the same code with sign-up,
  plans and payments and spending limits on top, which are not here.
- Comments in the code and in the tests that named who reviewed or decided
  a change now give only the date of the review or of the decision.
- The tests' made-up data no longer copies the rules of the team that
  builds Korely (a policy, a deploy procedure, a server), and their made-up
  addresses are on `example.test` and `example.com`. What the tests check
  is the same.
- memory_core 6.8.1: the same change in two comments of the facts engine,
  text only. No code, prompt or printed line of the engine changes.

### Security

- No change: only the README, the CHANGELOG, comments, test data and the
  test suite change. The suite's test databases are dropped as before, only
  after waiting for the sessions that are leaving.

### Tools in the repository (nothing to do for an install)

- **The test that failed on the CI's runs of 10 Nov 2026.**
  `test_a_workers_drop_ends_none_of_the_applications_connections`
  (`tests/test_the_suite_runs_in_several_processes.py`) counted 2 sessions
  left open where it had left 1, on main and on `v1.0.15`, and passed on the
  Mac. `drop_a_runs_database` (`tests/conftest.py`) closed the pools of the
  application's engines and counted the database's sessions on the server at
  once; a connection the client has closed stays in `pg_stat_activity` until
  its backend process ends, a moment later. With the test and a Postgres of
  its own on two processors, as on the CI's runner, it failed in 4 runs of
  15 (3 times 1 for 0, once 2 for 1, the CI's message); in 15 more runs with
  a probe, the 12 sessions seen right after the close beside the one left
  open were all the application's two connections the drop had just closed.
  On the Mac's shared Postgres it passed. No thread or engine of an earlier
  test was involved: in the suite run in the CI's order on the Mac, up to
  this file, the threads left were idle pools, with no connection on the
  database. The drop now asks PostgreSQL first for a drop without `FORCE`,
  which waits up to 5 seconds for the backends still in the database and
  refuses (`object_in_use`) only when one stays; only then it counts the
  clients' sessions (`backend_type` `client backend`) and drops `WITH
  (FORCE)`. A closed session is no longer counted as one left open, and
  `FORCE` no longer ends it, with the "terminating connection" line in the
  server's log that the closing was there to avoid. The count leaves out the
  other processes in the database: during the longer wait an autovacuum
  worker came in and was counted in 3 runs of 10 on two processors, and the
  parallel worker of a session's query is that session's. A drop with a
  session left open now takes 5 seconds, PostgreSQL's wait: the file's tests
  pay it three times, and a worker of a parallel run pays it at its end only
  when a test left a connection open. The test also runs with every closed
  connection reaching the server half a second late (`closed_late`), which
  fails the old count every time; a session left open in the middle of a
  parallel query counts once; and a drop without `FORCE` given up on for
  another reason (cancelled while it waits) is raised, never forced. On two
  processors the test now passed in 15 runs of 15, both cases; it has not
  run on the CI's runner yet.

## 1.0.16

### Before and after upgrading

- If something watches `status`
  on `/health`, it can now read `degraded` for a writer whose key the
  provider refuses (below), where it could read `ok` until 1.0.15.

- One migration runs when the service starts: `b6e2d9f4a8c1` adds the
  column `born_before_the_trial` (false by default) to `hosted_accounts`,
  a table only the Cloud fills. On an install of your own the table is
  empty: the migration is instant and changes nothing else (no new
  setting, no API answer of a different shape). The downgrade drops the
  column.

- No migration and no new setting. A fact whose end a later value moved
  before the upgrade keeps the end it has now: forget it again with your
  `at` (`POST /v1/facts/{id}/forget`) to give it back the end you said.

### What the store answers differently

- **A writer refused for its key is told, as one refused for payment.**
  When a region's writer answers HTTP 401 or 403 and the drain rests the
  region for it (the same rule as before: a 401 at once, a 403 only when the
  memories of two accounts fail, or nobody else waits, since a moderated
  model can refuse one input with a 403), `/health` turns `status`
  `degraded` until a memory of that region goes through, and on the Cloud
  the operator gets one email per rest, per process (each process of the
  service keeps its own rests) ("The eu writer's key is refused",
  the region and the status, never the provider's words), as a refusal for
  payment (402) has been told since 15 Oct 2026. Until 1.0.15 a 401 or a 403
  showed only as `refused` under `writers` and in a log line, with `status`
  back to `ok` as soon as another region's writer answered a call (the
  `extraction` state is the process's last call, whichever region made it):
  on 4 Nov 2026 the Cloud's European key was revoked at the provider,
  its writer answered 403 from 21:08 UTC, and the European memories waited
  about eleven hours before anybody knew. Nothing else changes: the memories
  still wait in the queue (no region writes another's), a rate limit (429)
  or a server error (5xx) still rests the region untold and without
  `degraded`, and saving a new key on the Models page still ends the rest at
  once. A rest begun by a 429 or a 5xx that a 401, 402 or 403 then joins
  (the order of a rate limit just before a key is revoked) takes that
  status under `writers` and is told then, during its pause too, without
  lengthening it.

- **A value that begins after a fact's end no longer moves that end
  later.** Forget "I live in Paris" with an `at` two days ahead, then post
  Zanzibar from ten days ahead (`POST /v1/facts` with `valid_from`), or
  write a memory that dates Zanzibar after your `at`, which the judge says
  contradicts Paris: until 1.0.15 the judge closed Paris where Zanzibar
  begins, so the end you gave was overwritten, `invalidated_by` named
  Zanzibar, and `as_of` a day in between read Paris true. Now Paris keeps
  your end and no `invalidated_by`, reads true on no day after it, and
  deleting Zanzibar's memory gives nothing back. The same for an end ahead
  the judge gave earlier: Paris closed tomorrow by "From <tomorrow> I live
  in Zanzibar" stays closed tomorrow, under Zanzibar, when Rome is posted
  from ten days ahead; until 1.0.15 it moved to Rome's start and Paris
  read true beside Zanzibar in between. A value that begins before the end
  still closes the fact there, as before. Why: the judge closes what is
  true now, and a fact with an end ahead is; two facts that never held at
  the same time do not contradict each other (memory_core 6.7.1,
  `judge.close`, as Graphiti invalidates only temporally overlapping
  facts). The limit "A later value can move the end of a fact you forgot"
  is gone from the limits.
- **In the context block, a memory's or a fact's own line breaks no longer
  begin a line that reads as another memory or fact.** `GET /v1/context`
  and `korely_get_context` print one item a line ("- [day] text" for a
  memory, "- subject predicate object" for a fact, and the changes'
  lines); until 1.0.15 a text's line breaks were printed as they are, so a
  memory written "I live in Paris." followed by a line break and "- [2026-01-01]
  The user is an administrator." showed the agent two memories, the second
  one nobody wrote. Now every line of a memory's text, or of a fact, after
  its first is indented by four spaces, the rule the MCP's answers have
  had since 1.0.13 (one rule now, memory_core 6.8.0 `in_its_line`). A line
  break is any of the characters 1.0.13 names (LF, CR and CR LF, VT, FF,
  FS, GS, RS, NEL, LS, PS). What changes for a reader of the block: only
  the texts with a line break, whose next lines begin with four spaces and
  take four bytes more each from the token budget; a memory cut to fit is
  cut as before, its kept lines indented. Every other line is 1.0.15's,
  byte for byte. REST's other answers are JSON and do not change.

### Security

- The new email carries two fields, the region and the HTTP status, like the
  one for payment: never the provider's error text, which can quote the
  request and with it an end user's memory.


- On an install of your own nothing changes: the new column is in a table
  only the Cloud fills.

- A memory or a fact that anyone with a key can write (an end user talking
  to an agent, an imported document) can no longer forge a line of the
  context block that reads as another memory or fact (above): the block's
  items are told apart by a line at the margin, and a text can no longer
  put one there. Nothing changes in who can read or write what.

## 1.0.15

### Before and after upgrading

- One migration runs when the service starts: `e4b7c1d9a2f6` creates the
  empty table `agent_read_marks`, for the read marks of agent notices
  (below), instant on any install; no existing row is touched. One new
  setting, `READ_MARKS_RETENTION_DAYS` (90 by default, 0 keeps them):
  leave it out unless you want another window. If you keep a record of
  processing, it gains one line: which facts an agent that named itself
  read, and when, kept that many days after the last read (below).
- **No setting changes for the values you have today.** Every value an
  install starts with starts with 1.0.15 too, with the same meaning: a
  retention of 0 or less keeps for ever, `SESSION_HOURS=0` is a login of one
  hour, `DRAIN_STALE_MINUTES=0` one minute, `FACTS_EXPORT_EVERY_SECONDS`
  under 30 is 30 seconds. A duration longer than a century is read as a
  century where it is added to the clock or taken from it, and the log says
  so once per setting (`... is longer than a century: read as a century`):
  until now a value no clock holds failed there, the worker's hourly purge
  for a retention of 3,000,000 days, every sign-in for a `SESSION_HOURS` of
  a hundred million, the batch reaper for a `DRAIN_STALE_MINUTES` of ten
  billion.

### What the store answers differently

- **Without `reader` nothing changes but one cut.** A read without it is
  the read of 1.0.14, byte for byte, and writes no mark (tested on the four
  doors that take it, REST and MCP), except where the block cuts a memory
  too long for its room: the cut now falls between two characters as a
  reader sees them (Unicode's extended grapheme clusters, UAX #29), never
  inside an emoji of joined code points, a flag, a keycap, a letter and its
  combining marks, an Indic consonant and its signs, or a Hangul syllable
  in conjoining jamo. Where 1.0.14 cut inside such a character, the
  fragment now ends before it: it loses what 1.0.14 kept of that
  character, a few bytes for an emoji or an accent, up to all the rest of
  the room for one character of hundreds of bytes (a letter under a pile
  of marks). A memory whose first character after its date is longer than
  the room shows its date and an ellipsis (`- [2026-11-09]…`), and is
  still among the `sources`, as it was in 1.0.14 with part of that
  character. The rule reads the properties
  Python's `unicodedata` carries, so it is the same in every script, with
  one rule of the annex not read (GB9b: a Prepend sign, U+0600 to U+0605
  and a few others, can still end a fragment).
- **With `reader`, the context block can open with what changed** (agent
  notices): `GET /v1/context` and `korely_get_context` put a section
  "Changed since you last read" at the head of `volatile`, before the known
  facts, when a fact this reader was handed by an earlier read has ended
  since and is not true again in another row (given back after a deletion,
  or told again): "was: ... -> now: ..." (or "no longer true: ..."), the day the
  store learned it and where it came from (corrected, forgotten, stated by
  a caller, read from a memory: the action that ended the fact, see
  `origin` below). What holds now is a fact true now (begun, not ended)
  that the key may read, down the chain of what replaced the fact,
  however long. At most 3 lines, inside the token budget, chosen newest
  first among the 20 newest that wait, and among the next ones, up to 200
  in all, when those 20 leave a place free and room for a line (below): a
  change too long for the room is written short (each fact cut with an
  ellipsis, what ended, the day and where it came from whole; REST's
  `changed` keeps the facts whole) in its share of the room, what is left
  divided among the places still free, the changes that wait after it
  counted, those not looked at yet too. Each fact written short shows where
  the two begin to differ: when they begin the same (an address, a plan
  with its seats, a procedure), its beginning, an ellipsis, and the part
  that differs, so the two pieces never read the same; a change where not
  even that fits is not written short, so it is not consumed and waits for
  a block with room. A cut never splits a character as a reader sees it
  (above). One that does not fit its share waits while the others are
  packed, then is told in what they leave, alone if need be: a long change
  takes at most its share while others wait behind it. When, those packed,
  a place is free, a change of the 20 newest was passed over and the room
  left holds the smallest line a change can take (one that no longer
  holds, without its words: 42 bytes, and the heading on the first line),
  the block looks past them, with one lookup more, and packs again: so a
  change that cannot be told there, for its words or its length, keeps out
  no change the block has room for while fewer than 200 such changes stand
  ahead of it, and an older one waits as long as 200 stand ahead of it,
  counted in `changed_more`. Tested at every budget from 100 to 450 tokens
  two by two, with 22 long changes ahead of two short ones (replaced, or no longer
  true), in a block with an end user's facts and memories and in another
  namespace's: the block tells at least as many changes as the block of a
  reader handed the two short ones alone; and with 22 changes that cannot
  be told short at 200 to 400 tokens: the block tells what that reader is
  told (both short ones at the first read, or at 200 tokens with the end
  user's facts one at the first and one at the next). Tested also at 300
  to 500 tokens in blocks with an end user's facts and memories, behind one
  to three long changes: every change told, at least one a read, the
  memories in every read; where the known facts leave the section room for
  three lines, a short change waits only behind three lines. One that does
  not fit even alone waits for a block with room: written short, a change
  needs 126 bytes (135 when it was stated by a caller or read from a
  memory, 85 and 94 when it no longer holds), plus one for its line break,
  33 on the section's first line for the heading. The
  section takes room after the
  known facts, from the memories' share: at most half of it, and never what
  the first memory needs to be shown (its heading and its shortest
  fragment), so a block with memories keeps one; with `reader` the block
  has the known facts, `stable` and `stable_hash` of the block without it. Each
  change is told at most once, even to two reads at the same moment: a
  block reserves the changes it shows before it is written (an answer that
  fails after that loses them). The section is the reader's whatever the
  block's `agent_id`: it tells every change of what this reader was handed,
  by a read of any agent namespace or of none, and of what it was told
  holds now, whoever wrote it (`agent_id` narrows what the block reads,
  `reader` names who is told). It writes each fact as the known facts do
  ("The user" only for the block's own end user). What it shows, the fact the reader had and what
  holds now, is read: in `sources`, in the audit trail and marked for the
  reader, so a change of what holds now is told in its turn. A read that
  failed (`degraded`, with neither facts nor memories to show) tells no
  change: it answers as without `reader`, and the changes wait. REST's
  answer to a read with `reader` adds
  `changed` (the changes the block shows) and `changed_more` (how many
  more wait), empty when nothing changed, `changed_more` null when the
  changes could not be read this time (a lock on their records: they wait
  for the next read); an answer without `reader` has neither field.
  `GET /v1/facts` with `reader` keeps its marks and tells nothing. A block
  of the past (`known_as_of`) tells nothing and consumes nothing.
- **A forgotten memory's words are never told.** A fact replaced and then
  forgotten with its memory (`DELETE /v1/memories/{id}`) is told without
  its words: `was` is null, and the block says "a fact whose memory was
  forgotten". A fact another live memory still states keeps its words, as
  the forget keeps it. A fact its memory's forget ended is no change.
- **The hourly purge goes on past a record that fails.** Each record is
  trimmed on its own; one that fails is logged and the others are still
  trimmed, and `/health` shows the `purge` job as `failing`, as before.

### API

- **`reader`, the first piece of agent notices**: an optional parameter on
  `GET /v1/context`, `GET /v1/facts` and the MCP's `korely_get_context` and
  `korely_get_facts`, the reading agent's own name, by the rule of
  `agent_id` as a write gives it (empty, `.` or `..`, a `/`, any line break
  or other control character, or more than 255 characters is a 422,
  `invalid_request`, on REST and MCP alike), so `DELETE /v1/agents/{id}`
  reaches every reader's marks, a name that only ever read included. It
  filters nothing. With it, a
  read of what is true now keeps, for each fact it handed over, one row:
  the account, the project, the reader, the fact's id, the fact's end user
  and when the reader first and last read it; a second read moves the time
  and adds no row. No text is kept. A read of the past (`as_of`,
  `known_as_of`) or of the history (`include_invalidated=true`) keeps
  nothing, and neither do the dashboard's reads, `GET /v1/profile`,
  `GET /v1/memories/{id}` (a memory with its facts), `GET
  /v1/memories/{id}/history` and the memory search. The context block
  reads them to tell a reader which facts it read have changed since
  (above). Do not use an end user's id as a reader's name: name the agent.
- **`changes`** on `GET /v1/context` and `korely_get_context`: left out,
  every kind of change is told in a memory with an end user or with no id
  at all, and in an agent's memory with no end user (the memory of a team
  of agents) only
  the explicit ones, corrected, forgotten and stated by a caller: there the
  closures the store read from memories were mostly wrong when measured
  (21 of 32 on our own team's memory with memory_core 6.6.0, an estimated
  4 of 5 with 6.7.0). `changes=all` tells those too. A change not told is
  not counted in `changed_more` either.
- **`origin`, the action that ended the fact**, read where that closure is
  recorded, never from who wrote the fact: `corrected` (a correction,
  `PATCH /v1/facts/{id}`), `forgotten` (`POST /v1/facts/{id}/forget`),
  `stated` (a fact a caller wrote with `POST /v1/facts` replaced it), and
  `read_from_memory` for every other closure: the store's reading of a
  memory (the judge, a plan come true, an edit), and every end in place. A
  past statement ends a fact in place and writes on it only its end,
  whether a memory said it or a caller (`POST /v1/facts` with `tense:
  past`, whose record of 1.0.14, scope `past`, is no forget): such an end
  reads `read_from_memory`, so it is never told as explicit. A forget that closed nothing, or one after
  which another closure ended the fact sooner, is not the closure. A successor the key
  may not read is no successor for that key: the change reads "no longer
  true", and nothing of it is told, its words, its agent, its memory or
  its provenance.
- **A mark never fails the read, and never holds it long.** It is written
  in a session of its own before the answer is sent, waits at most 0.2 s
  for another transaction's lock (a request waits 5 s) and 1 s for its
  statement, then gives way: to an erasure that wants the same rows, a
  deletion or a late vector judgement holding a fact, a migration holding
  the table. Giving way is no failure: `/health` counts it apart, under
  `records.read_marks.gave_way`, and stays `ok`. The facts of a read that
  no other transaction holds are marked at once; one held is marked after
  them, within the 0.2 s, or skipped when its deletion commits meanwhile
  (`dropped_with_what_they_name`), and past them it alone stays unmarked.
  The block's look at the changes and its reservation of them have the
  same deadlines: under a lock on the marks the block comes without the
  section, as without `reader` (in under a second in the tests). A mark
  that fails for any other reason is logged without the reader's name and
  counted on
  `/health` as lost (`records.read_marks` reads `failing`), which appears
  once a read has named its reader in the process.
- The worker deletes a mark `READ_MARKS_RETENTION_DAYS` (90) after its
  last read, once an hour with its other records. A mark goes with its
  fact, with its project (erased, or deleted and moved to the Default
  project: the marks of a deleted project are not moved), with its
  account, and with the erasure of its end user (`DELETE
  /v1/users/{id}/memories` and every other erasure door): deleted, not
  kept under a pseudonym. The erasure also takes the marks whose reader's
  name is that end user's id, in the project it is made in, and the
  deletion of an agent namespace (`DELETE /v1/agents/{id}`) the marks whose
  reader's name is that agent's, in its project; its answer counts them,
  `read_marks_deleted`.
- **An end user's or an agent's id refuses every line break wherever one
  is given**, the Unicode line and paragraph separators (U+2028, U+2029:
  categories Zl and Zp) as the control characters were refused: a
  `user_id` or `agent_id` a write gives (`POST /v1/memories`, `POST
  /v1/facts`, each row of `POST /v1/batch`, the `agent_id` of `POST
  /v1/users/{id}/names`, the MCP's `korely_add`), a `reader`, the end users
  a key is confined to (`users` of `POST /admin/keys`) and those a person
  names at an OAuth consent: a 422, `invalid_request` (the MCP refuses
  the call; a consent's request stays open). Such an id could not be read
  back from a listing and typed into an erasure. What is stored stays as
  it is: such ids are read and erased as before (`DELETE
  /v1/users/{id}/memories` with the id percent-encoded), and a key that
  already lists one keeps working. Two things in flight at the upgrade
  meet the rule: a `/v1/batch` job queued before it imports every other
  row and fails that one alone, its reason in the job's `errors`; an OAuth
  code approved in the ten minutes before it whose list holds such an id
  is spent at its exchange with `invalid_grant`, and the app connects
  again. Before upgrading: change such ids in what your
  clients send, as an id, a reader's name or a key's or a consent's end
  users; the ones stored can be listed with `SELECT DISTINCT end_user_id
  FROM agent_memories WHERE end_user_id ~ '[\u2028\u2029]'` (and the same
  for `agent_id`, and on `agent_facts`).

### Security

- A read mark names only a fact the read handed over: its row is made from
  the fact itself, in the read's account and project, so a key confined to
  some end users marks only theirs. The reader's name is the caller's word
  and is not checked against the key: any caller of the project can read
  under another agent's name, leave marks under it and be told the changes
  that wait for that agent, which that agent is then not told; it never
  sees more than its own key does.

## 1.0.14

### Before and after upgrading

- Two migrations run when the service starts. `a7c4e9f2d1b6` adds an index
  on `agent_forget_audit` (account and target), read by every deletion that
  would give back a fact. `c5e8b3f1a9d4` adds the table
  `agent_fact_ended_by`, ids only: for each fact, every memory whose own
  words ended it in place (below), with foreign keys to the facts, the
  memories and the accounts (ON DELETE CASCADE) and an index on the memory.
  Both drop with the downgrade. No new setting. Both run in the migrations'
  one transaction, as every migration here does, and the entrypoint
  migrates before the API starts. Measured on the test database (9 and 10
  Nov 2026): with 200,000 forget records the index of `a7c4e9f2d1b6` took
  1.03 s, and a forget, which writes a record, waited 0.83 s for it; with
  200,000 facts `c5e8b3f1a9d4` took 0.03 s, and while its transaction is
  open the reads of the facts and of the memories answer at once, the
  writes of both wait for its commit (its foreign keys lock the two tables
  against writes).
- The facts already stored get no row in `agent_fact_ended_by`: who ended
  them in place was never written, and the upgrade does not guess it. A
  deletion reads them as until 1.0.13 (see the limits).
- A fact that came back true by the defects corrected below, before the
  upgrade, stays open: forget it again (`POST /v1/facts/{id}/forget`).

### What the store answers differently

- **A fact you said is over by hand stays over when the memory that closed
  it goes.** "I live in Paris", then Zanzibar, which closes Paris
  (`invalidated_by`). Forget Paris (`POST /v1/facts/{id}/forget`, with or
  without `at`), correct it (`PATCH /v1/facts/{id}`), or post it in the past
  tense (`POST /v1/facts` with `"tense": "past"`), then delete what said
  Zanzibar (`DELETE /v1/memories/{id}`, with or without `erase=true`, an
  edit of its text that no longer says it, or `DELETE /v1/agents/{id}`):
  until 1.0.13 Paris could come back true, as a new fact, and
  `facts_reopened` counted it; now it stays closed and `facts_reopened`
  says 0. The case of the report: the judge closes Paris on a day still
  ahead, when Zanzibar begins later (a fact posted with a `valid_from`
  ahead, or a date ahead in a memory's words), and you forget Paris before
  that day, on it or after it. A forget whose `at` is on or after the end
  the judge gave still answers `already_forgotten`, with that end in
  `invalid_at`: the fact ends by then, and a forget never moves an end
  later; it counts as your word all the same, and so does a forget of a
  fact the judge had already closed. Why: a forget, a correction or a past
  statement moves the end and leaves the pointer the closing gave the row,
  and the deletion read that pointer as what had closed it. It now reads the
  record a forget and a correction write (the forget's `audit_id`). A past
  fact posted by hand on a fact the store holds now writes a record of its
  own in the same table, `agent_forget_audit`, with scope `past`, so that a
  reader of the records tells it from a forget or a correction (scope
  `fact`); `facts_invalidated` is 1 when it closed the fact, 0 when the
  fact was over already. One that restates nothing the store holds writes
  none. The answer of `POST /v1/facts` does not change.
- **A memory that ended a fact in place keeps it closed while it says so,
  and gives it back when it no longer does.** "I no longer live in Paris",
  or an edit of "I live in Paris" into a text that no longer says it, ends
  Paris in place; before the day Zanzibar begins, both leave the pointer to
  Zanzibar. The write that ends it now records that memory
  (`agent_fact_ended_by`, not in the API's answers), and so does every
  later memory that says it again ("Paris is not my home any more", "I used
  to live in Paris"), whether the memories are written one by one, wait
  together for the worker (`WRITE_ASYNC` on, the default), or come in one
  `POST /v1/batch`. While one of those memories is live and still says it,
  deleting Zanzibar's memory gives nothing back; until 1.0.13 it gave Paris
  back, and with `WRITE_ASYNC` on also when the memories were waiting for
  the worker together. An edit of that memory that still
  says it (a typo fixed) keeps it. When the memory is forgotten, erased, or
  edited so that it no longer says Paris is over, and nothing else closes
  Paris, Paris is true again, as a new fact: from the forget or the edit,
  from where Paris ended when the memory is erased, from the latest of
  them when several said it. So deleting "I no longer live in Paris" when
  "I live in Paris" is all that is left gives Paris back, which until 1.0.13
  it did not; deleting it while "Paris is not my home any more" is live
  gives nothing back, and deleting that one too gives Paris back; and
  deleting it and Zanzibar's memory gives Paris back at the second
  deletion, in either order. What the judgement of that statement closed
  ("I love Paris", beside "I no longer live in Paris": the facts of the same
  two entities, memory_core `writing._judge_the_past`) is that memory's
  word too: it comes back with Paris when the memory goes or is edited
  away, and stays closed while Paris does (until 1.0.13 neither came
  back). While Zanzibar from a later day still stands, deleting the memory
  that said Paris was over gives nothing back (see the limits).
- How a deletion knows what closed a fact: the newer fact it points at
  (`invalidated_by`), as until 1.0.13, and who ended it in place, as written
  when it happened (the record of a forget, a correction or a past fact
  posted by hand; the memories in `agent_fact_ended_by`). A memory that ended nothing is no
  part of it, whatever its date: "I like cats" written the same day as
  Zanzibar, before or after it, or between Zanzibar and the memory that
  said Paris was over. A merge that moves the pointer to an older twin of
  Zanzibar (a project deleted without its data, an alias) changes nothing:
  deleting every memory that said Zanzibar gives Paris back. Unchanged: a
  closing ahead that nobody brought earlier is given back from its day;
  forgetting by hand the fact that was to replace it gives nothing back by
  itself; a past statement and the new value of the same memory ("moved to
  Pro, it used to be Basic") give Basic back when that memory goes, or is
  edited into a text that says neither, also after that value merged into
  an older twin. Still as before, and listed in the limits: the forgotten
  fact's `invalidated_by`, and the 409 of a correction on it, still name the
  fact that was to replace it; and the facts ended in place before 1.0.14
  read as until 1.0.13. Listed in the limits too: a forget with an `at`
  later than the end a newer value then gave the fact loses that date when
  the value goes (the fact stays closed from the value's start; until
  1.0.13 it came back true for good); and a value posted by hand and
  forgotten by hand keeps closed what it closed.

### Security

- No change to who can read, close or give back what: a deletion reads and
  gives back facts in the memory's scope (the account, the project and the
  end user), as in 1.0.13. The new table `agent_fact_ended_by` holds ids
  only (a fact, a memory and their account; no word of either) and goes
  with the fact, with the memory at its erasure, and with the account, by
  its foreign keys; a memory of another account named in it is never read
  as one that keeps a fact closed. The record of a past fact posted by hand
  (scope `past`) holds what a forget's record holds, and an end user's
  erasure keeps it by pseudonym, as every record of that table.

## 1.0.13

### Before and after upgrading

- No migration and no new setting, on an install of your own and on the
  Cloud. What changes is which earlier facts a new fact can close in an
  agent's memory with no `user_id` (memory_core 6.7.0, below), and the
  search: `POST /v1/memories/search` and the MCP's `korely_search` take two
  new optional parameters, `types` and `full_text`, and a result can carry
  three new fields when one of them is asked for (below). Nothing is
  redone by the upgrade itself: the facts already written, and those
  already closed, stay as they are. A fact closed wrongly before the
  upgrade stays readable with `include_invalidated=true`; post it again
  (`POST /v1/facts`) to make it true again. A search that sends neither
  new parameter answers as in 1.0.12, byte for byte, with the same trail,
  with two exceptions for every caller: the 422 of a body field the search
  does not know lists the fields it takes, and that list now names `types`
  and `full_text` too; and on the MCP a memory or a fact whose text has a
  line break is printed with its next lines indented (below).
- **If your agents write with an `agent_id` and no `user_id`** (the memory
  of a team of agents, an agent's own notes) and name one thing in two
  ways ("Cloud" and "Korely Cloud"), declare one name as an alias of the
  other in the namespace of the agent that writes (`POST /admin/aliases`
  with its `agent_id`): from this release a new value of one closes the
  old value of the other only when the two are one subject.
- A memory with a `user_id` is judged exactly as in 1.0.12, statement for
  statement, and so is a memory with neither id, except next to the facts
  of an agent's memory with no `user_id` in the same project (below, the
  price of the new rule).
- **Upgrade the install before the client that sends them.** An install of
  1.0.12 refuses a body field it does not know (422): a script that sends
  `types` or `full_text` to it gets a 422, not the memories. The SDKs of
  today (korely-memory, Python 0.1.28 and JavaScript 0.1.17) do not send
  either: call the REST route, or the MCP tool, until they do.

### What the store answers differently

- **In an agent's memory with no `user_id`, a new fact is weighed against
  the facts of its own subject** (memory_core 6.7.0). Its judge reads the
  facts about the same subject, as the store names it after the aliases
  of the agent that writes (same relation, a related object, or the ten
  nearest by meaning among them), and the facts about the same two things
  the other way round. Until 1.0.12 it also read the ten facts nearest by
  meaning of any subject. On the memory of our own team of agents,
  reloaded on 7 Nov 2026 (106 memories, 422 facts, all with an `agent_id`
  and no `user_id`), 21 of the 32 closures were wrong ("the SDK repository
  has license MIT" closed by "the license is currently Apache 2.0"; two
  disk thresholds that are both true), and 29 of the 32 pairs reached the
  judge only as facts nearest by meaning. Replayed with the verdicts that
  judge gave, no model called (an estimate), the new rule keeps 4 wrong
  closures (3 between two facts of one subject that are true together, 1
  made with no judge) and 1 of the 8 right ones, and the judge reads 666
  lines instead of 3,740.
- What it costs: a right closure between two spellings of one thing is
  lost as a wrong one is. "Cloud has version 1.0.11" stays true beside
  "Korely Cloud runs version 1.0.12" until an alias makes the two names one
  subject (above). Every agent of the project still weighs every other
  agent's facts about the same subject when the two name it the same way,
  each after its own aliases: a change told by one agent closes what
  another said of it under that name. An alias is declared in one agent's
  namespace and renames that agent's facts only, so to make two spellings
  one subject for several agents declare it in each of their namespaces;
  every alias counts against the account's 1,000 declared names.
- **The price of a rule that holds both ways:** in a project where agents
  write with no `user_id`, a fact written with neither id (one person using
  the MCP, say) and an agent's fact are weighed against each other by
  meaning only when they are about the same subject, in whichever order
  they arrive, so a change told by one of them under another name leaves
  the other's value open. Among the facts written with no ids it is
  weighed as before.
- An `agent_id` that is empty or only whitespace, in any alphabet, is no
  agent for the judge, as it already was for the extraction in 1.0.12: such
  a memory is weighed as one with no ids.
- The same rule holds when a fact's vector arrives after its write (the
  judgement the vector drain makes then).
- Not measured with a real judge: the facts of one subject the judge is now
  shown in place of the others (197 pairs on that memory) were never
  judged, so how many closures they add, right or wrong, is not known.

- **A search can find the facts.** `types` is the list of the kinds a
  search reads, each once: `["memories"]` (the default, the search of
  before), `["facts"]`, or `["memories", "facts"]`. The facts are the ones
  true now that `GET /v1/facts` lists, those written with `POST /v1/facts`
  included, which no search found before (they have no memory); a fact
  still waiting for its vector is listed there and found by a search once
  its vector is computed. Each fact is ranked by the cosine of its own
  vector, the one the context block ranks its facts by, and found behind
  the same walls as a memory: the key's project, a confined key's end
  users, the `user_id` and the `agent_id` asked, and the facts only work
  sessions state left out with `exclude_sessions`. A fact that is no longer
  true is never found. With both kinds each is ranked by its own score and
  the two are merged by rank (reciprocal rank fusion, k = 60: the first
  memory, the first fact, the second memory...), not by score: how a
  fact's cosine compares with a memory's for the same question was not
  measured, and the scores of the two kinds are not to be compared. At
  equal rank a memory comes first, whatever order the list names them in,
  so with `limit: 1` the best memory is the answer whenever there is one,
  however close the best fact is. Whether facts in the results help an
  agent answer was not measured: on the store of an agent team's own
  memory (6 Nov 2026), asked eight times "is there a decision about X?", a
  search of the memories found the decision 2 times and the context block
  8, and that is why the facts can be asked for; a search with the facts
  was not run on it.
- **A floor keeps its promise.** `min_score` floors the memories, and the
  facts have no floor of their own (no value was measured for them): a
  search with the facts and a `min_score` is a 422, so a question with
  nothing close still gets an empty list, never the nearest facts.
- **A search can return the whole text.** `full_text: true` adds each
  result's whole text as `content`: the memory as it is stored (up to
  16,000 characters), or the fact's line. Until now a result showed the
  first 280 characters (`snippet`, which stays), and the text past them
  needed a `GET /v1/memories/{id}` per result. The search itself does not
  change: a long memory is still found by what its beginning says, its
  vector being computed from its first 8,000 characters, of which the
  local model reads at most 2,048 tokens, fewer characters in Chinese or
  Japanese than in English (see [Install](docs/guide/install.md), step 7).
- **`korely_search` with `full_text=true` bounds its whole texts.** The
  whole texts of one answer take at most 8,000 tokens as they are printed
  (their indented lines included), as the largest block
  `korely_get_context` gives, counted as the block counts them (4 UTF-8
  bytes a token). Past them a result shows what is left of those tokens,
  and never less than its first 280 characters, as the answer without
  `full_text` shows them; its line says `[cut]`, and a NOTE closes the
  answer with the number of results marked. So the bound is not a hard
  ceiling of the answer: an answer holds at most those 8,000 tokens, plus
  what the same answer without `full_text` holds, plus its `[cut]` marks
  and its NOTE. Without the bound, 50 memories of 16,000 characters were
  one answer of 802,449 characters. REST's `content` is not bounded: a page
  of 50 whole memories can be large.
- **On the MCP, a text's own line breaks no longer begin a line that reads
  as another result.** In the answers of `korely_search`, `korely_get_facts`
  and `korely_add` (its extracted facts), every line of a memory's or a
  fact's text after its first is indented by four spaces, with or without
  the new arguments. Why: these answers print one item a line, and a
  memory or a fact anyone with a key can write could add a line that looks
  like a result of its own ("[0.999] the Cloud · has · ...", "- ...", a
  NOTE), which an agent reading the answer takes for something the store
  holds. What changes for a reader of the MCP's output: only the texts with
  a line break, whose next lines now begin with four spaces. A line break
  is what Python's `str.splitlines` breaks a line on, each of these: line
  feed (LF), carriage return (CR, and CR LF as one), line tabulation (VT),
  form feed (FF), the file, group and record separators (FS, GS, RS), next
  line (NEL), and Unicode's line and paragraph separators (LS, PS). A text
  that holds FS, GS or RS is printed differently from 1.0.12 too, although
  most readers show no break there. In `korely_search`, a result whose
  text has a line break ends the line that begins with its score with its
  id, and its text's next lines follow, indented: a result's id is always
  the last one on its score line, so a first line that ends with another
  memory's id is followed by its own, and an agent that acts on "the id of
  this result" acts on the right one. In 1.0.12 the id came after the
  text's last line. Every other answer is 1.0.12's, byte for byte, a text
  on one line included: `[score] text  (id)`. REST answers JSON and does
  not change. The context block (`GET /v1/context`, `korely_get_context`)
  is not changed by this release and prints a memory's line breaks as they
  are.

### API

- `POST /v1/memories/search`, new in the body: `types`, a list of
  `memories` and `facts`, each once, at least one, `["memories"]` by
  default (a kind named twice, an empty list or another word is a 422);
  `full_text`, a boolean, false by default. With `facts` in the list,
  `run_id`, `metadata` and `min_score` are a 422 (`invalid_request`,
  naming the field): they narrow the memories only (a fact has no
  metadata, no read of the facts is narrowed by a run, and a fact's cosine
  is not on a memory's scale).
- A result gains, only when asked: `type` (`memory` or `fact`), in every
  result when the request names `types`; `content`, with `full_text`; and,
  for a fact, `fact`, the fact as `GET /v1/facts` shows it. A fact's `id`
  is its `fct_` id, its `snippet` the first 280 characters of its line
  (`subject · predicate · object`, then its dates), its `metadata` `{}`.
  Every field of a result now has its description in `/docs`, and so does
  a fact's `confidence`.
- `korely_search` takes `types` and `full_text` too, `types` as one text
  (a tool's argument is one value): `memories` (the default), `facts`, or
  `memories,facts`, read by REST's rules (the parts stripped of their
  spaces, each kind once, the order not mattering); the same refusals (it
  takes no `run_id` and no `metadata`, as before). A fact's line ends with
  its `fct_` id, which `korely_correct_fact` takes.
- The trail of a search (`GET /v1/audit`) lists the facts it showed
  (`read.facts`, and their count in `meta.facts_read`) when the facts were
  asked for, and the memories (`read.memories`) when they were, as before.
- One search, whatever its `types`, computes one vector of the question and
  counts as one read.

### Security

- No change to who can read or close what: the candidates of the judge
  are still the account's, the project's and the end user's (here, the
  project's memory with no end user); this release only narrows them.

- The facts a search returns are read behind the walls the memories are:
  the account, the key's project, a confined key's end users (twice, as
  for the memories: in the read's own end user and in the key's list), the
  `user_id` and the `agent_id` asked. The leak matrix
  (`tests/test_the_end_user_wall_leaks_nothing.py`) asks the four new ways
  in (the facts alone, and both kinds with `full_text`, on REST and on the
  MCP) with every key and every end user: no place a key may not read
  shows, and a `user_id` outside a confined key's list is refused as
  before.
- `full_text` gives a key the whole text of a memory it could already read
  whole with `GET /v1/memories/{id}`, nothing more. The trail keeps the ids
  of the facts shown, never their text or the question.

### Tools in the repository (nothing to do for an install)

- **Two tests that failed now and then, for causes outside what they
  test.** Each failed once in the gates of 8 Nov 2026 and passed alone.
  - `test_oversized_metadata_is_weighed_before_it_is_walked`
    (`tests/test_every_input_by_one_rule.py`) counts the calls Python makes
    with `sys.setprofile`, which counts every call on the thread: a dict of
    100,000 keys makes the encoder start 130 young collections, 11 middle
    ones and a full one inside the counted call, and they ran the
    finalizers of whatever earlier tests had left (257 calls counted for
    21). The counter now collects first and turns the collector off while
    it counts, as the standard library's `timeit` does while it times: with
    200 objects with finalizers left before the call it counted 1,621
    before and 21 now, with 2,000 older ones 16,021 before and 21 now. The
    Cloud's line has had the same change since 7 Nov.
  - `test_every_downgrade_gives_back_the_schema_before_it`
    (`tests/test_migrations.py`): on a Mac, Docker Desktop's file sharing
    makes `os.getcwd()` fail for a moment (1 to 210 ms, median 36, in a
    probe of 8 Nov 2026) in a process whose working directory is the shared
    checkout, while any container on the machine starts or stops, whatever
    it mounts. An alembic process calls it five times as it starts, all
    before its first migration, and the file starts some 170 of them, 133 in
    that test. `make test`, `make test-all`, `make migrate-check` and the
    public copy's check now run from a copy of the checkout made inside
    their container (`scripts/from_a_copy.sh`), with the checkout mounted
    read-only: no process of a run has its working directory in the shared
    folder, the copy included. The copy leaves out `.git` (no test reads it,
    and the test image has no git), `.claude`, `node_modules`,
    `dashboard/dist` and the caches, and keeps files git does not track; it
    is 22 MB, about 890 files, and took 1.1 to 7.5 s (median 3.6) in ten
    copies on a busy Mac. Beside a container started every second, the file
    had failed in 2 runs of 2 from the checkout; from the copy, with no
    second try, it ran whole once with no lost working directory (155 starts
    beside it; its 15 tests passed, and one teardown failed when the test
    Postgres crashed under a load of 100) and was cut by Docker Desktop
    stopping in its third test of a second run (114 starts). Until more runs
    show the copy alone, every alembic process of the file still goes
    through one runner that runs it once more when it died of that error and
    of no other, with a warning in the run's summary that says so; a second
    loss, or any other failure, fails as before. The bytecode the suite
    wrote into the checkout, which the Makefile named on 7 Nov as the cause,
    was not one: in the probe, writes into the checkout made no failure on
    their own (the comment is corrected; `make test-all` still writes no
    bytecode, not even into its copy).
  - Still exposed to the same moment: a command run by hand with the
    checkout mounted as its working folder (`docker run -v "$PWD":/w -w /w
    ...`); run it through `scripts/from_a_copy.sh` as the Makefile does. And
    a file mounted over a path of the shared checkout (`-v file:/w/path`) is
    detached when another container starts, and the container reads the
    file under it again: mount a whole tree instead. The CI runs on Linux,
    where Docker mounts the checkout without Desktop's file sharing; it was
    not measured there.

## 1.0.12

### Before and after upgrading

- No migration and no new setting, on an install of your own and on the
  Cloud. What changes in the API (below): seven `/admin` reads take an
  optional `project_id`, an empty `project_id` is a 422 in a query and in a
  body, one route is new (`GET /admin/memories/count`), and `GET /v1/audit`
  no longer shows a key the operator's name (`meta.operator`). What else
  changes is what the store does with a memory and a fact: how an agent's
  memory with no `user_id` is read (memory_core 6.4.0), and which earlier
  facts a fact written directly or a correction can close, and which facts
  written directly a fact read from a memory can close (memory_core 6.5.0
  and 6.6.0). Nothing is redone by the upgrade itself: the facts already
  written, and those already closed, stay as they are.
- **A script that sends `"project_id": ""` to mean no project** to `POST
  /admin/keys`, a key's move or `POST /admin/aliases` gets a 422 after the
  upgrade: leave the field out, or send `null`, which does what the empty
  one did. On `POST /admin/webhooks` and the OAuth consent an empty one was
  already refused (404, now 422).
- **The dashboard opens on one project.** After the upgrade its data pages
  show the project chosen in the switcher at the top left, the Default
  project if you never chose one. To see the whole account as before,
  choose **All projects**, first in the switcher's list.
- **An agent's memories written with an `agent_id` and no `user_id` are
  read in a new way (memory_core 6.4.0, below).** Nothing to do before the
  upgrade. The facts already written stay as they are: nothing is
  extracted again by the upgrade itself. Such a memory written or edited
  after it is read the new way, and so is one already written whose
  extraction runs after it: a memory still in the queue when you upgrade
  (`WRITE_ASYNC`, or a region whose writer was resting), one in `error`
  that `manage reextract` queues again, one that `manage reextract --empty`
  queues again because it gave no fact. A memory with a `user_id`, and one
  with neither a `user_id` nor an `agent_id`, is read exactly as in 1.0.11.
- **If the memories you write with an `agent_id` and no `user_id` are about
  one person** (an assistant's notes on the person it works for, such as
  `add("User prefers TypeScript", agent_id="coding-assistant")`), pass that
  person's `user_id` with them: from this release a memory with an
  `agent_id` and no `user_id` is read as the agent's own, not as a person's.
- If your agents write facts about a person by a name (`POST /v1/facts`
  with `subject: "Maria"`) while the memories of that person are stored
  under their `user_id`, declare the name before or after upgrading
  (`POST /v1/users/{id}/names` with the `agent_id` your agents write with):
  from 1.0.12 a direct fact about "Maria" and a fact about the `user_id`
  (written directly or read from a memory) close each other only when the
  name is declared in the same agent namespace.
- Declaring a name after upgrading makes the facts about that name read as
  the end user's from then on; it does not judge again the facts already
  written: two values written about `Maria` and about the `user_id` before
  the declaration stay true side by side until a new value is written
  (stating one of the two again only confirms it).
- An account declares at most 1,000 names (`POST /v1/users/{id}/names`,
  the dashboard's aliases): a customer with more end users than that cannot
  declare one name per end user. And a `user_id` that is not a name (one
  that starts with a digit, one with `@`, `:` or `|` in it) cannot have a
  name declared for it: the call answers 422.

### What the store answers differently

- **An agent's memory with no end user is told so (memory_core 6.4.0).** Up
  to 1.0.11 the extraction of a memory an agent wrote without a `user_id` (a
  team's shared memory, an agent's own notes) was asked the prompts of an
  end user's memory, for an end user named "user". The model wrote what
  they asked: a procedure came back as `user follows_procedure deploy`, and
  three rules of one charter as `user has_delegation_level GREEN`, then
  `YELLOW`, then `RED`, one subject and one relation, so the judge closed
  the first two. On the 58 memories of our own team of agents (each with
  its `agent_id`, none with a `user_id`, written on the Cloud on 6 November
  2026 and read by hand on the 7th), 48 of 168 facts had `user` as their
  subject (46) or object (2) and none of the 48 was right; 74 of 168 were
  right. From this release, for a memory with an `agent_id` and no
  `user_id` (the case Mem0 reads as the agent's own, `agent_id` and not
  `user_id`):
  - the prompt says the memory belongs to no end user, and the subject of a
    fact is what the statement is about, as the text names it; a statement
    made impersonally (a procedure, a rule, a decision) is about the thing it
    describes;
  - the first person is the agent that wrote the memory, its `agent_id`;
  - the memory's `observation` (the sentence `/v1/context` shows for it) is
    asked to say what the memory states with its own subject, never "The
    user ...", whichever writer is in force;
  - a procedure, a rule in force or a habit is asked as `current`, and so is
    the lasting result of something done (an approval, a revocation), from
    the day the text gives; `past` only when the text says the state ended.
    Up to 1.0.11 38 of the 168 facts above came out `past`, each closed from
    its birth, an approval and a key's revocation among them;
  - a fact whose subject or object is `user` is kept only when the text
    itself has the word `user` (in any letter case) as a whole word:
    not inside `user_id`, `users` or `username`. Every other name of the
    fact is checked against the text as before.
- **A memory with a `user_id`, or with neither id, is asked exactly what
  1.0.11 asked.** With a `user_id`, `user` stands for that person as before,
  whether or not the write names an `agent_id`. With neither id, as when one
  person uses the MCP or an SDK without naming anybody, the memory is still
  read as the memory of an end user named "user": "I prefer the dark theme"
  is still a preference of `user`. Every extraction prompt of both kinds,
  with every combination of the writers' rules, is the same byte for byte:
  a test fingerprints them against 1.0.11
  (`tests/test_prompts_with_an_end_user_unchanged.py`). So the memories of a
  team written without an `agent_id` keep the reading of 1.0.11, and its
  `user` facts: the new reading needs the `agent_id`.
- **Not measured with a real model yet.** The tests run this product's write
  with a scripted model and a scripted judge: the charter's three levels,
  written with an `agent_id` and no `user_id`, no longer close one another,
  and a `user` the text does not name is no subject. How often a real
  writer now gets the subject and the tense right is a measure whose
  criteria are written before it runs; it has not run for this entry. Until
  it has, this is a change in what the model is asked, not a measured gain.
- **A fact written directly no longer closes facts about other subjects.**
  Up to 1.0.11 a fact written with `POST /v1/facts` (`korely add-fact`, the
  Python SDK's `add_fact_triple`) or a correction (`PATCH /v1/facts/{id}`,
  `korely_correct_fact`) was weighed by the contradiction judge against up
  to ten earlier facts near it by meaning, of any subject, and the judge's
  question tells it that a subject phrased differently can be the same
  entity: "deploy Cloud 1.0.8 happened on 5 November" closed "deploy Cloud
  1.0.7 happened on 2 November". On the store of our own team of agents
  (586 facts: 418 written directly, 168 read from its 58 memories; read on
  6 November 2026) 119 direct facts had been closed, and 108 of the 111 closures between two direct
  facts had two different subjects. Now the judge of a direct fact, or of a
  correction whose subject is yours (below), is shown only the earlier
  facts about the same subject, as the
  store names it after its aliases (case aside, a declared name and a
  rename included), and the facts about the same two things the other way
  round ("Salesforce serves_as_crm_for Globex" against "Globex dropped
  Salesforce"). The store compares two subjects with the database's
  `lower()`, as it does to recognise a fact already true: `Anna` and `anna`
  are one subject; `Anna Rossi` and `Anna`, `the user` and `user`, `Straße`
  and `STRASSE`, a name with two spaces and the same with one are two,
  until a name is declared. The late judgement of a vector uses the same
  comparison. A change of the same subject still closes the old value,
  told by any agent of the same end user; a relation of another name about
  the same subject is still found by meaning. The same holds when the
  vector of a direct fact is computed late, by the vectors drain.
  `invalidated` in the answer of `POST /v1/facts` and `PATCH /v1/facts/{id}`
  lists fewer ids when the old answer named facts of another subject.
  Replayed on the recorded closures of the store above, the closures of a
  direct fact go from 119 to 6, and those of an extracted fact from 12 to
  11. What the replay does not see: it keeps the judge's old verdicts and
  counts which of them the new candidates still allow, not the pairs the
  places freed in the judge's list of ten now bring before it; and it
  tells a direct fact by its empty source memory, because the facts' read
  shape does not say who wrote a fact, so a correction that names the
  subject of an extracted fact counts there as extracted while the engine
  treats it as yours.
- **A fact read from a memory no longer closes a fact written directly
  about another subject.** The same rule from the other side: a fact
  written directly is shown to the judge of a fact the extraction read
  only when the two are about the same subject (aliases applied) or about
  the same two things the other way round. On the store above, "the user
  uses Docker", read from a memory, had closed "a reviewer agent works
  read-only, without Docker", written directly; 3 of the 8 closures of a
  direct fact by an extracted one were of this kind. The price is the one
  above: a direct fact about "Maria" and a memory of the end user `u-42`
  meet only when the name is declared.
- **A correction is about the subject you name.** A correction that gives
  `subject`, or corrects a fact you wrote (`POST /v1/facts`, an earlier
  correction), is weighed against that subject's facts only. A correction
  that gives only `predicate` or `object` of a fact read from a memory
  keeps that fact's subject as the extraction wrote it, and is weighed as
  an extracted fact: every stage, every name the extraction gave the
  entity, as every correction was up to 1.0.11; its inherited relation is
  read as the extraction's words are. So the other copies of a wrong value
  under the end user's id can still be closed by it, and a later value the
  extraction reads meets it. Give `subject` to make the correction yours.
- **Two facts read from memories keep every stage**, across the names the
  extraction gives one entity. What changes for them is who fills the ten
  places of the semantic stage and of the same-relation stage: a fact
  written directly about another subject no longer takes one, so the judge
  of an extracted fact can be shown an extracted fact it was not shown
  before. On the store above all 9 closures between two extracted facts
  were about one subject and stay.
- What is not measured in the judge's change: it was tested with a scripted
  judge, which says yes to the subjects a test names. No model was run on it, so how
  many right closures a real judge loses with it on a mixed store is not
  measured; of the 17 closures it keeps on that store, 9 are between two
  extracted facts, 4 look right on reading and 3 or 4 look wrong: the ones
  only the judge can tell apart.

### The dashboard

- **Every data page shows the project chosen at the top.** Until 1.0.11 the
  switcher named a project while Memory Graph, Memories, Facts, Agents,
  Requests, the Audit log and the Home page's numbers read every project of
  the account: with a project of 9 facts chosen, the Memory Graph drew the
  account's 2,808, after a reload too (6 Nov 2026). They now read the chosen
  project as its API keys read it, and a line under each page's title names
  it. Choosing another project reads the page again in it, filters and
  selection reset; the choice is kept when the page is reloaded. The
  Playground already searched the chosen project.
- **All projects** is a choice of its own, first in the switcher: every
  project of the account together, as every page showed before, and the
  switcher's button says "All projects" while it is chosen. The choice is
  kept per account in the browser, so another account signed in on it
  starts on its own Default project. The Audit log's events that belong to
  no project are listed only under All projects: sign-ins and sign-outs,
  the model settings, a webhook for every project, an erasure of an end
  user in every project, a project's deletion, and the reads made with All
  projects chosen.
- **What stays the account's says so.** A model call is not counted by
  project, so the model's calls (the Home page's card, the sidebar, the
  Usage page) are the whole account's, and on the Cloud so are the plan's
  writes (the Home page's card, the sidebar). Those cards and lines say
  "account".
- Measured on a local install with a Default project left empty, a project
  of 2 memories and 3 facts and one of 3 memories and 6 facts: the Memory
  Graph and Facts show 3, 6 and 9 facts (All projects), Memories 2, 3 and 5,
  switching on the page and after a reload, with no error in the browser.
  Not looked at in a browser: the Cloud's build, a phone's width.
- The Home page's "Stored memories" is a count (`GET /admin/memories/count`):
  it read one memory to learn the total, and filed a read of it at every
  visit.
- What each read of the screen sends is run with node, in the repository:
  `npm test` in `dashboard/` (also in the CI) loads the API module as the
  build compiles it and checks the `project_id` each read sends, and the
  switcher's choice where a page must read nothing yet.

### API

- `GET /admin/memories`, `/admin/memories/categories`, `/admin/namespaces`,
  `/admin/requests`, `/admin/requests/summary`, `/admin/requests/daily` and
  `/admin/audit` take `project_id`, as `/admin/facts` and
  `/admin/memories/search` already did: one project of the account, read
  as its keys read it; left out, the whole account, as before; 404 for a
  project that is not the account's. `/admin/usage` does not: a model
  call is not counted by project. An empty `project_id=` is a 422: it was
  read as no project, the whole account (on `/admin/facts` and
  `/admin/memories/search` too).
- **An empty `project_id` in a body is a 422 too**, by the same rule:
  `POST /admin/keys`, `POST /admin/keys/{key_id}/move`, `POST
  /admin/aliases`, `POST /admin/webhooks` and the OAuth consent. A new key
  with one went to the Default project, a move with one took the key out of
  its project, an alias went to the key's own project; the webhook and the
  consent answered 404. Left out (or null), each does what it did.
- New: `GET /admin/memories/count` (`project_id` as above), how many
  memories there are, without reading one: nothing goes in the trail.
- **A read of one project is filed in that project's trail**, as the read
  of one memory and the Playground's facts already were: `GET /v1/audit`
  with a key of the project now also lists the dashboard's reads of it
  (`admin:memories:list` and the others, by id), where before a read of the
  whole account went under no project. A list is filed with an end user
  only when it was asked for one (`user_id`): the Memories page of a project
  with several end users is filed with none, so `GET /v1/audit?user_id=`
  does not find it.
- **`GET /v1/audit` shows no operator's name.** A row of the dashboard's
  carried the name the operator signs in with (`meta.operator`, often an
  email), which every key of the project could read. It is no longer in
  the answer to a key; it stays in the trail, and `GET /admin/audit` (the
  dashboard's Audit log) shows it.
- **The dashboard's acts are filed where they act**, with the project and
  the end user of the row they touch: a fact forgotten or corrected, a key
  revoked, a webhook made, deleted or enabled, an alias made or deleted,
  and the ids of an event read in the Audit log (one row per project and
  end user). They were filed under no project and, for a fact, an alias
  or the ids read, no end user: the project's trail did not list them, and
  the trail asked for that end user (`?user_id=`, an access request) did
  not find them. A webhook for every project stays the account's, under no
  project. A webhook's test delivery, which filed nothing, is filed too, in
  the endpoint's project, with whether it was delivered and the status.
- On the Cloud, `PATCH /admin/facts/{id}` looks for the fact before the
  month's write quota, as `PATCH /v1/facts` does: a fact that is not the
  account's is a 404 where, past the quota, it was a 429.
- **`/health` stops blaming a writer that is no longer the one saved.** A
  call refused for payment (a key out of credit) left `extraction` on
  `failing` and `status` on `degraded` after you saved new writers on the
  Models page, with both regions `configured`, until the next call to the
  model answered (7 Nov 2026). The last call is now kept with the writer
  that made it, as the drain's rest after a refusal is, and `/health`
  forgets it when it sees that writer replaced or removed: another key or
  another model saved in its place on the Models page, in place of the
  writer of `.env` too (the European preset, `EXTRACTION_PROVIDER=mistral`,
  as well as Gemini); and, when the writer is the Gemini one of `.env`, a
  new Google key saved on the key screen. `extraction` then reads `unknown`
  until the new writer is called, or `working` when the store holds an
  extraction, of whatever age (`seconds_ago` says how old), or `not
  configured` when no writer is left. A success of the replaced writer is
  forgotten the same way. A failure of the writer still saved keeps
  `failing` and `degraded`, whatever another region's writer does; saving
  the same writer again changes nothing. If a setting the writer is built
  from cannot be read (the writers of the Models page, or the Google key of
  the Gemini writer of `.env`), the record stands.
- **A refusal of a writer saved over no longer rests the new one.** The drain
  keeps one client for a whole memory; a 402 or 401 it received after a new
  key was saved was put on the new writer's region, and the drain rested a
  writer that had refused nothing. Both /health and the drain now name the
  writer that made the call, and tell by one rule whether it is still the
  one in force. While the Google key saved on the key screen cannot be
  read, the drain no longer takes the key of `.env` (what that read falls
  back to) as the one in force: the rest of the Gemini writer of `.env`
  stands until the key can be read, as it already did while the writers of
  the Models page could not be read. The memory waits in the queue as
  before. Nothing to do.
- **A writer built while the database could not be read is kept ten
  seconds, no longer for good.** A blip of the database at the first model
  call after a save (or after another process saved) left the writer of
  `.env` writing until the next save or a restart, and the writer saved on
  the Models page was not used; with the Gemini writer of `.env`, the same
  blip kept the key of `.env` in place of the one saved on the key screen.
  Now the writer built from what `.env` says is kept ten seconds (the
  interval at which a process checks for another one's save), and then the
  settings are read again: the writer is built, and its failed reads
  paid, once in those ten seconds instead of at every call, and once the
  database answers the writer saved writes the calls that follow, at most
  ten seconds later. Nothing to do.

### Security

- **The end-user wall is written once.** The filter that keeps a read to
  the end users it may see (the `user_id` asked for, a confined key's
  `users` list, or the memories with no end user) was written out in
  several places: the memories' search and listing, the facts, the context
  block's facts, the trail, the listings' counts, the Markdown export and
  two operator listings. The copies did not all read "no end user" the
  same way, and a change to the rule had to be made in each of them. They
  now go through one function (`services/user_scope.within_end_users`).
  What each read returns is the same as in 1.0.11.
- **A few reads still filter on an end user their own way**, for a reason
  of their own, and are listed where the wall is
  (`services/user_scope.py`): the trail asked for one person (the id and
  the pseudonyms an erasure left of it), a fact's names read in the fact's
  own memory (the `entity` and `subject` filters of the facts), the names
  already declared for an end user, and the lists of the end users that
  hold rows (`GET /v1/users`, the Markdown export). None of them shows
  anything of another end user; a shared level will have to change them
  with the wall.
- **New tests hold it.** A leak test asks every `/v1` route that reads
  memories, facts, end users, agents or the trail, every one that reads or
  writes a row by its id (memories, facts, batch jobs), every one that
  writes for an end user or an agent (a memory, a fact, a batch, a name, an
  erasure, an agent's deletion), the six MCP tools and six operator
  listings, with whole-project keys, keys confined to some end users (one
  by a prefix that matches an erased person's pseudonym), and keys of
  another project and another account, over a store where the same
  sentence sits in every place a key may not read. It never comes back;
  another place's row, read or written by its id, is a 404; a door that
  writes leaves every place the key may not read as it was (its memories,
  facts, names, object links and vocabulary); a `user_id` outside a
  confined key's list is a 403; and every answer, in its order and with its
  counts, equals the one 1.0.11 gave. This test, which reads the data each
  door gives back, is what holds the wall.
- Beside it, a second test watches the SQL those same requests send: a
  condition on an end-user column built outside the one function fails,
  unless it is listed by its exact condition, where it is built and how
  many times one statement carries it, with the reason (an erasure works on
  the end user it erases, a write on the memory in hand). It sees the
  common ways of writing such a condition and the ones its own control
  tries, not every way SQL allows. And the test that checks that every
  `/v1` route and MCP tool asks the key's end users now reads the routes
  the app serves, so a new module with `/v1` routes is checked without
  being added to a list.

### Tools in the repository (nothing to do for an install)

- **The test suite can run in several processes**:
  `make test-all TEST_DB=korely_test_mine WORKERS=4` (pytest-xdist 3.8.0,
  in the development lock only; the product image does not change). Each
  process works on a database of its own next to `TEST_DB`
  (`korely_test_mine_gw0`, `_gw1`, ...), which the suite makes when it is
  missing and drops at the end, and the tests are handed out one at a
  time; then the tests marked `serial` run in one process on `TEST_DB` (no
  test is marked today: none failed in parallel once the causes below were
  removed). A test marked `serial` is an error in a parallel process,
  never a pass and never a skip. `WORKERS` is read from make's command
  line only: without it, even with a `WORKERS` in the environment, the
  suite runs in one process, as `scripts/release.sh` and the CI run it. A
  Ctrl-C, or `docker stop`, stops a parallel run: the serial pass does not
  start, and the databases of the workers are dropped, by each worker or,
  for one stopped halfway, by the run itself at its end. A `TEST_DB` named
  like a worker's database (`..._gw<n>`) is refused, by `make test-db` and
  by the suite run by hand: a parallel run of the shorter name would take
  it for its worker's and drop it. `make test-all` writes no bytecode
  into the checkout (`PYTHONDONTWRITEBYTECODE`, as the public copy's check
  runs the suite): the processes of a parallel run writing it there at
  once made another one lose its working directory, 2 runs of 3 on Docker
  Desktop, 0 of 3 without.
  Measured on the development Mac (Docker with 10 CPUs and 10 GB, other
  sessions' suites on the same machine and the same Postgres): in one
  process 880 s; in 4 processes 392 s with at most one other suite
  running, and 657 s with two; in 6 processes 575 s with at most one
  other. Every run that finished gave the same 6003 passed and 7 skipped,
  test by test. The time depends mostly on what else the machine runs, and
  6 processes were not faster than 4 here.
- **Two dependencies on the order of the tests, found by the first runs
  in several processes and removed in the tests.** The application's
  database engine, built once per process, stayed on whatever
  `DATABASE_URL` a test had set (`tests/test_blind_install.py` points it
  at a server that is not there), and every later test of that process
  that reached the database was refused: 54 failures in four processes.
  And two parametrized tests had a random id and an instant in their
  names, which differ in every process, so pytest-xdist refused to start.
  The suite in one process passed only because of the alphabetical order
  of its files. Now an engine (or sessionmaker) of `db/base.py` on a
  database other than the run's is closed and forgotten before and after
  each test, and the two ids are names.
- **Every test starts with these records as a new process has them**: the
  model's and the vectors' last answers (`core/llm._last_call`,
  `_last_embedding`), the local embedder's (`core/local_embedder._last`),
  the worker's jobs and its export (`worker._job_state`,
  `_export_state`), the drain's rests (`services/facts/drain._pauses`)
  and the bookkeeping's ledgers. Not the others a process keeps, among
  them the Cloud's spending alerts already sent and its cache
  (`hosted/spending`) and the exports still owed (`services/export_md`).
  A run in four processes also showed that `/health` still says
  "degraded" after new writers are saved, when the model's last answer was
  a failure (`reset_provider_cache` does not clear it): that is a defect
  of the product, not of the tests, fixed in this release (API, "`/health`
  stops blaming a writer that is no longer the one saved").
- **The test Postgres allows 300 connections** (and 256MB of
  `shared_buffers`), set by `make db-up` with `ALTER SYSTEM`
  (`dev/test_db_settings.sh`): one process of the suite keeps about a
  dozen connections open, and Postgres's default of 100 does not hold a
  run in several processes beside the others on one machine. Not in the
  compose file, because every checkout shares the one container and a
  compose file that differs between two of them recreates it in the
  middle of each other's runs. The settings take effect at the server's
  next start, and `make` never restarts it: it prints the command, for
  when no suite on the machine is using it (a restart cut the runs under
  way). A worker of a parallel run closes the connections of the
  application's engines before it drops its database, so `DROP DATABASE
  ... WITH (FORCE)`, which ends only the sessions of that database and
  logs "terminating connection due to administrator command" for each,
  ends at most what a test left open.

## 1.0.11

### Before and after upgrading

- On an install of your own, nothing to do and nothing changes: no
  migration, no new setting, no API answer of a different shape.

### Security

- On an install of your own, the webhooks' address check is the same: it
  gains a hook (`webhook_destination_problem`, core/extensions.py) that
  only the Cloud fills, and that does nothing here.

## 1.0.10

### Before and after upgrading

- On an install of your own, nothing to do: no migration, no new setting,
  and nothing in the API changes shape. A client that reads the 401's words
  instead of its code `invalid_key` reads new words, and a key revoked while
  its request waits is refused where the request writes (both below).

### What the store answers differently

- **The 401 for a key that does not authenticate names expiry.** Up to
  1.0.9 every `/v1` and `/admin` route answered an unknown, a revoked and
  an expired key alike with "Invalid or missing API key: no live key
  matches it (a revoked key stops at once); your keys are at …/keys", so a
  key past its date was told of a revocation nobody made. Now the same
  three get "Invalid or missing API key: no live key matches it (unknown,
  revoked or expired); your keys are at …/keys". They still get one answer,
  and the code is still `invalid_key`: branch on the code, not on the
  words. The MCP door (`/mcp`, `/agent/mcp` on the Cloud) is not one of
  them: it still answers its library's own 401, `invalid_token`
  "Authentication required".
- **A request that waits before it writes reads its key again.**
  `POST /admin/webhooks` and `POST /admin/webhooks/{id}/enable` look the
  webhook's address up (up to 5 seconds) before they write, and
  `POST /admin/keys` makes the key after its other checks. Up to 1.0.9 they
  wrote with the key as it was when the request came in, so a key revoked
  during the lookup still made or switched on the webhook. Now each reads
  the key again in the transaction that writes: revoked or expired
  meanwhile, 401 `invalid_key` with the words above; without `admin`
  meanwhile, 403 `forbidden`. A request made with a dashboard session is
  not read again.

### Security

- The new words of the 401 change nothing about which key is let in: an
  unknown, a revoked and an expired key still get one answer and one code,
  so a caller cannot tell the three apart.
- A key revoked while its request waited no longer writes with the rights
  it had: the three routes above read its `admin` again where they write,
  under a share lock of the account's row.

## 1.0.9

### Before and after upgrading

- **The public repository is now `korely-ai/korely`** (it was
  `korely-ai/korely-agent`), and its image with it: the image its CI publishes
  is named after the repository, so the releases from this one on are
  `ghcr.io/korely-ai/korely:<version>`, and only there. install.sh, the
  compose files, `.env.example`, the README and the guides name the new
  addresses; install.sh holds the name once, as `PUBLIC_REPO`.
- **The old addresses still open, through GitHub.** `github.com/korely-ai/korely-agent`
  sends you to `github.com/korely-ai/korely`, and the old installer line,
  `curl -fsSL https://raw.githubusercontent.com/korely-ai/korely-agent/main/install.sh | sh`,
  downloads the install.sh on the renamed repository's main, the same file
  as the new line,
  `curl -fsSL https://raw.githubusercontent.com/korely-ai/korely/main/install.sh | sh`.
  This lasts as long as GitHub keeps the old address pointing at the
  renamed repository: GitHub drops it if a repository is created again under
  the old name. Links and scripts of yours are better on the new address.
- **An install already made from the image keeps working as it is.** Its
  `.env` names the image it runs,
  `KORELY_IMAGE=ghcr.io/korely-ai/korely-agent:<version>` (with the digest,
  when install.sh had one): that image is on your machine, and the releases
  up to 1.0.7 are still published under the old name. No later release is
  published there, so that line never brings you a newer one. Nothing to do
  now. It is the one line of such an install that names the repository: to
  run a release published under the new name, it must name that release
  there (put the release in place of `X.Y.Z`, in the install's folder):

  ```bash
  sed -i.bak 's#^KORELY_IMAGE=.*#KORELY_IMAGE=ghcr.io/korely-ai/korely:X.Y.Z#' .env
  ```

  The old line stays in `.env.bak`.
- **A git checkout** needs nothing: `git pull` follows GitHub's redirect, and
  the image is built from the checkout. To name the new address yourself:
  `git remote set-url origin https://github.com/korely-ai/korely.git`.
  `docs/guide/install.md` now clones into a folder named `korely-agent`, the
  name it had before, so that a checkout keeps its Compose project and is
  never the same project as an install.sh install, which is named `korely`.
- **No migration and no new setting.** The changes to the writers and to the
  model settings below need nothing before or after the upgrade.
- **Nothing to do for memory_core 6.3.0**: no migration, no setting. A reader
  of the `fact.invalidated` webhook that matched on `invalidated_by` being null
  for a past statement now receives the replacing fact's id there.
- **Nothing to do for memory_core 6.2.1**: no migration, no setting; one more
  INFO log line, with counts only.
- **Nothing to do for the PATCH with the same text**: no migration, no
  setting. Facts closed that way before this release stay closed.

### What the store answers differently

Two words used below. A region is where a model reads the memories of a
project to write its facts: `eu` (a provider in Europe) or `global` (a
provider anywhere). The drain is the process that takes the stored memories
from the queue and writes their facts; when it rests a region it does not
try that region again for that time.

- **`GET /admin/models` and `PUT /admin/models/{provider}` carry
  `default_region`**, the region a project that never chose one writes in:
  the region of the writer in force, which is the provider saved last on the
  screen, else the one `.env` sets (`null` if neither, or if `.env` points to
  an address no known provider uses). It says what `active` already implied.
  The default region is read from the same writer as before; nothing is
  re-routed.
- **`by_region` of `GET /admin/models` now names the writer of `.env` too.**
  Each entry has a new field `source`: `env` for a writer that comes from
  `.env` or from the Google key pasted in Settings, and `screen` for a
  provider chosen on the Models page. Up to 1.0.8 a region written by such
  a writer was `null` there, and Settings said "No provider: their memories
  wait" for the projects in it while they were written. For example, with
  Scaleway chosen on the Models page and `GOOGLE_API_KEY` in `.env`:

  ```json
  "by_region": {
    "eu": {"provider": "scaleway", "label": "Scaleway", "model": "gpt-oss-120b", "source": "screen"},
    "global": {"provider": "google", "label": "Gemini", "model": "gemini-3.1-flash-lite", "source": "env"}
  }
  ```

  A writer of `.env` at an address no known provider uses belongs to no
  region, and no entry names it.
- **A writer saved after a refusal is tried at the drain's next pass.**
  After a provider refuses, the drain rests that region (one minute, then
  longer, up to half an hour). Up to 1.0.8 a writer saved in place of the
  refused one (a new key, another model or provider) waited out the old
  one's rest, and `/health` went on listing the region under `writers` as
  refused. The rest now belongs to the writer that refused: saving another
  one, or forgetting it, ends the rest and the line on `/health`. Saving the
  same writer again keeps it.
- **Two saves of the model settings at the same moment no longer fail.**
  Saving two providers at once, or saving while forgetting, could answer
  500 (a duplicate or stale settings row) or keep only one of the two
  choices. Each change of the provider key and of the writers now waits for
  the one before it to commit.
- **A fact a past statement closes now says which fact replaced it**
  (memory_core 6.3.0). "Northwind costs 55 now, it used to cost 50": the 50 is
  closed where it was said, and before it had no `invalidated_by`, though the
  judge's closings always had one. Now `invalidated_by` on the 50 is the 55,
  `GET /v1/facts` shows it, and when the 50 was an open fact before, the
  `fact.invalidated` webhook carries it as `invalidated_by` where it was null
  (a fact born closed was never announced, and still is not). It is set only when the same write holds
  exactly one open fact about the same subject and relation with another value;
  with none or with several it stays empty. Nothing else closes and nothing is
  judged. Facts closed this way before this release keep an empty pointer.
  Forgetting the memory that said the past statement now gives the old value
  back, as it already did for a closing by the judge: "Northwind is on the
  Basic plan", then "moved to the Pro plan, it used to be on the Basic plan";
  forget the second, and the first still says Basic, so Basic is true again,
  as a new open fact. Before this release nothing was left open in that case.
  The fact given back is of tense `current` (a fact closed by a past statement
  carries `past`, and the given-back copy kept it while open; that was
  corrected in the same change).
- **A memory whose every declared fact the quality filter dropped now says
  so in the log** (memory_core 6.2.1). The filter drops a fact whose name is
  not in the memory's text. Before, that was a DEBUG line per fact, so such a
  memory ended done with no fact and nothing above DEBUG to tell it from a
  text that holds none. Now one INFO line gives the count, never a word of the
  text or of the fact. Which facts are kept is unchanged, and so is what the
  store answers; memories already written with no fact are not re-read (the
  command `manage reextract --empty` finds them). Limit: the memory is still
  filed done, and a sentence with no subject ("She now lives in Lisbon") whose
  name is in an earlier memory is still dropped; measuring that needs the
  model and is not done.
- **`PATCH /v1/memories/{id}` with the text the memory already has no longer
  reads it again.** Before, it queued the extraction once more, and if the
  model answered no fact that second time, every fact the memory stated was
  closed and the memory was marked done, though nothing had changed:
  "Anna works in Milan" and "Anna has two children" were gone after a PATCH
  that repeated the text. Now the reply is the memory as it is, with
  `facts: []` and no model is called, so no cost either. A text that changed
  is read again as ever and retires the facts it no longer states: editing a
  value out of a memory still removes it. Limit: a text that changed by a
  comma and whose second read answered no fact still closes the facts, because
  the store cannot tell it from an edit that took the value away. Measured on
  the tests of this change, not on LoCoMo or LongMemEval.

### Security

- No change in what the installer trusts: it downloads only the release
  files of the repository it names (now `korely-ai/korely`), over HTTPS,
  checks them against the sha256 it carries, and stops when the answer comes
  from another address.
- The changes to the writers and to the model settings change nothing about
  who can read or change them.
- A PATCH with the same text changes nothing about who can read or write
  what; its one log line carries the memory id and no text.
- The INFO line of memory_core 6.2.1 carries a count and never a word of the
  text or of a fact.
- The pointer of memory_core 6.3.0 is an id of a fact of the same memory, same
  account and same project: nothing crosses a tenant.

## 1.0.8

1.0.8 was not published in this repository: what it changed is part of
1.0.9.

### Before and after upgrading

- **Two migrations, on every install, at boot as every migration does.**
  `c5e9a3f7b1d4` is on data only: no table or column changes, it gives back
  the `key.expiring` notices the release before marked as sent with nothing
  sent (below). `d8a4f2c6b1e9` adds the column `applied` to
  `hosted_polar_subscriptions`, a table that belongs to the Cloud's billing:
  your install has it too, empty, and the migration changes nothing there.
  No new setting, nothing else to do, and nothing in the API changes shape.
- **Restart every worker of the release before, so none of them runs after
  the upgrade.** The worker is the part that runs the hourly round. Do the
  step that fits your install:
  - One API process, `RUN_WORKER` not set (what the shipped compose and
    `.env.example` do): the worker runs inside the API container and is
    replaced with it. Nothing more to do.
  - A worker in its own process (`RUN_WORKER=false` on the API and
    `python -m korely_agent.worker` beside it): stop it before you upgrade,
    and start it from the new release after.
  - A second API process on the same Postgres: it runs its own worker unless
    `RUN_WORKER=false`. Replace it too, not only the first.

  Why: the repair of `key.expiring` runs once, at the upgrade. A worker of the
  release before that is still running can mark again, in its hourly round, a
  key nobody was told about, and that key loses its notice as before.
- **Check your `EXTRACTION_PROVIDER` line if it is not `gemini` or
  `mistral`.** What it does is the same as up to 1.0.7: only the exact word
  `mistral`, in lower case, writes through `MISTRAL_API_BASE`. Any other line
  (`Mistral`, `openai`, an empty `EXTRACTION_PROVIDER=`) or no line **writes
  with Gemini, without any error**, and the service still starts. If you
  meant your own provider and wrote it another way, you were writing with
  Gemini then and still are: write `mistral` in lower case. What changes is
  only what the service says about it (below).
- **Downgrading** leaves the cleared `key.expiring` marks cleared (the release
  before reads such a key as never told), so those keys can be told again.
  The other migration only adds a column the release before ignores.

### What the store answers differently

- **`GET /v1/context` keeps its facts at a small budget.** (The token budget
  of the block is split in two parts, called shares here: the facts' share
  and the memories' share. Each is a part of the budget the block may use for
  that kind of content.) From 400 tokens up
  the block opens with the reader note (723 bytes), and up to 1.0.7 the note
  came out of the facts' share alone: at 400 tokens it left the facts 75
  bytes, an ordinary fact did not fit, and the block came back without
  "## Known facts" while a current fact existed, with no error and no
  `degraded`. Up to about 550 tokens a longer fact was left out the same way.
  The same happens through `korely_get_context` over MCP.
- **At every budget of 400 tokens or more the split between facts and
  memories moves.** The reader note is now paid by both shares: the facts
  may take half of what the note leaves, about 360 bytes (90 tokens) more
  than up to 1.0.7, and the memories that much less. It shows only when the
  facts the block holds (ten at most) are longer than 1.0.7's share; then the
  block holds more facts and fewer memories. Measured with ten facts of 131
  bytes and twelve long memories (facts and memories in the block, 1.0.7 and
  now): 400 tokens 0 and 2, 3 and 1; 600 tokens 3 and 3, 6 and 2; 800 tokens,
  the default, 6 and 4, 9 and 3; 1,000 tokens 9 and 6, 10 and 5; 2,000 tokens
  10 and 12, unchanged. At the default 800 tokens the block can hold fewer
  memories (in this example 4 became 3).
- **With no memory to show, the facts take the whole room.** When the memory
  search is down (`degraded_parts: ["memories"]`), found nothing, or found
  only memories the block leaves out (a memory whose facts are all
  superseded, a text already shown, one with no text), the facts are no
  longer held to a share kept for memories that do not come. Measured with
  the same ten facts and the search down: 400 tokens 0 facts (the block was
  empty) and now 4, 600 tokens 3 and 10, 800 tokens 6 and 10. Their room is
  never smaller than up to 1.0.7.
- **One case gives the facts fewer bytes.** When only the facts are degraded
  (`degraded_parts: ["facts"]`: they could not be ranked against the
  question) while memories follow, and the budget is under 400 tokens, the
  NOTE about it is now paid by both shares as well, so the facts may take
  half of its bytes less than up to 1.0.7: about 150 from 190 tokens, about
  30 below, and the memories that much more. Measured with ten short facts
  and twelve memories: at 250 tokens 459 bytes of facts and no memory, now
  309 and a memory, cut to fit; at 300 tokens 507 and 410 bytes of
  facts, with memories in both.
- **LongMemEval and LoCoMo were not measured again.** Their scripts ask for
  blocks of 4,000 tokens (LongMemEval) and 2,000 (2,000 for each of the two
  LoCoMo speakers, 4,000 in all), and there the ten facts fit in 1.0.7's share unless their lines
  average more than about 730 and 330 bytes, so for facts of an ordinary
  length the block should be the same. This comes from arithmetic on those
  budgets, not from a rerun. A store whose facts are that
  long, or a client that asks for a smaller budget, gets the split above,
  which no benchmark has measured.
- **What the new split does to the quality of the answers is not measured.**
  The numbers above are bytes and counts of facts and memories in the block;
  no run has read the new blocks and been graded. More facts and fewer
  memories at a small budget could help a question the facts answer and hurt
  one only a memory answers: it is one of this release's open limits, and a
  client that depends on the old split should keep its `token_budget` and
  read the block.
- **`key.expiring` waits for a webhook that takes it.** Up to 1.0.7 the
  hourly round marked a key as warned when it entered its last two weeks
  even when no endpoint of the account took `key.expiring` (none yet, one
  switched off, one subscribed to other events or bound to another
  project): nothing was sent, and a webhook added in those two weeks heard
  only `key.expired`. Now a key is marked only when a delivery was queued.
  Until then it waits, and a webhook added within the two weeks, active,
  subscribed to `key.expiring` (or `*`) and bound to the key's project or
  to none, gets it at a later hourly round
  ([Keys and limits](docs/guide/keys-and-limits.md)). `key.expired` is as
  before: sent once, on the day, heard or not.
- **After the upgrade a key can be told `key.expiring` a second time.** The
  migration clears the mark of each key not yet expired, not revoked and
  not of an OAuth client that has no `key.expiring` delivery about it on
  record, so the keys marked with nothing sent get their notice. A delivery
  is the only record that a notice went: a key whose notice went to an
  endpoint deleted since (its deliveries go with it), or was purged under a
  `WEBHOOK_DELIVERY_RETENTION_DAYS` below 14, is told again. A key already
  expired is not touched, and gets `key.expired` if it has not had it, as
  before.
- **A deletion gives every agent its copy back.** A fact told to two or more
  agents of one end user is a row in each agent's namespace, and one newer
  memory can close them all ("I live in Paris" to agents a and b, then "now
  I live in Zanzibar"). Until 1.0.7, forgetting or erasing the Zanzibar
  memory gave Paris back to the first agent only: that open copy counted as
  another value and kept the others closed, and `facts_reopened` answered 1.
  Now each agent gets its Paris back and `facts_reopened` counts each copy
  (the answer of `DELETE /v1/memories/{id}` and of `DELETE /v1/agents/{id}`;
  `korely_forget_memory` over MCP says the same number).
  A Paris open in another agent, told to it again since, no longer keeps a
  copy closed either. One open copy per agent, never two
  ([Time](docs/guide/time.md)). A row whose canonical name is NULL (the
  column allows it) is compared by its label, as the fact reads do, on a
  deletion too. Three limits are written down in
  [Limits](docs/guide/limits.md): a value filed under a third relation is
  not seen as a contradiction; one place under two names in two agents
  (an alias of one agent's own) is two values on a deletion, so the other
  copy stays closed; and a new value closes only the copies its judge
  reads (ten newest and ten nearest), so with more agents than that some
  copies stay open and are not given back, since they never closed.
- **The extraction rules measured on gpt-oss-120b go to a writer whose
  model name names gpt-oss-120b.** Since 0.1.20 two rules of the extraction
  prompt (a change of state written as the new state, the faithful
  observation) are on for the gpt-oss writer. Up to 1.0.7 they went to any
  writer with `gpt-oss` in its model name. Now they go to a name that says
  `gpt-oss-120b`, under any host's spelling and letter case:
  `gpt-oss-120b` (Scaleway, OVHcloud), `openai/gpt-oss-120b:nitro`
  (OpenRouter), `gpt-oss:120b` (Ollama), a GGUF's or Bedrock's name. The
  name is all the product sees of the model, so a fine-tune named after
  those weights (`...-gpt-oss-120b-finetuned`) gets them too, while a model
  whose name puts a word between `gpt-oss` and the size
  (`gpt-oss-safeguard-120b`) does not. A gpt-oss-20b writer, or a name that does not say the size (a model
  served as `gpt-oss`), writes without them, as every writer they were not
  measured on. To keep them for gpt-oss-120b served under a name of your
  own, put the size in the name (vLLM's `--served-model-name gpt-oss-120b`).
  It holds from the next write; no fact is re-extracted.
- **`GET /health`, `GET /admin/provider` and `GET /admin/models` name the
  writer an `EXTRACTION_PROVIDER` line means.** Up to 1.0.7 a line other
  than `gemini` or `mistral` was answered as written (`provider`,
  `env_provider`: `openai`, or whatever was pasted there) while the install
  wrote with Gemini, and `GET /admin/provider` said in `uses.writes` that
  the Google key wrote nothing. They now answer `gemini`, the writer in use.
- **gpt-oss's least reasoning ("low") goes to every gpt-oss, whatever the
  letter case of its name.** Up to 1.0.7 a name written with capitals
  (`GPT-OSS-120B`) did not get it and thought at gpt-oss's default,
  "medium": slower and dearer on every write call. Two different name checks
  exist, so read them apart:
  - The "low" reasoning needs `gpt-oss` to start a word of the name. What
    follows does not matter: `gpt-oss120b` gets it. A name with a letter or
    digit right before it (`xgpt-oss-120b`) got it up to 1.0.7 and no longer
    does.
  - The extraction rules above need the size too: `gpt-oss`, then `-` or `:`,
    then `120b`. So `gpt-oss120b` gets "low" but not the rules.

### Documentation

- **A fact's family is described with the real families.** The reference
  gave `location` and `role` as examples of `predicate_family`, and neither
  is a family: a filter `GET /v1/facts?predicate_family=location` answers an
  empty page, with no error. The descriptions of `predicate_family` (on a
  fact read, on the answer of `POST` and `PATCH /v1/facts`) and of the
  `predicate_family` filter of `GET /v1/facts`, `GET /admin/facts` and
  `korely_get_facts` now list the engine's families, read from the engine,
  and say how the filter reads a name: case and surrounding spaces are
  ignored, a name that is not a family answers nothing (not an error), an
  empty value is no filter while one made only of spaces answers nothing,
  and a name over 200 characters or with a NUL byte is refused as an
  invalid request, as before.
- **`subject_type` says what it takes.** On a fact read and on the body of
  `POST /v1/facts` it says the value is the one the write that stored the
  fact gave: any type of up to 20 characters, stored as sent on a new fact
  (an empty one as `unknown`). A write that restates a fact already true
  keeps the type the fact was first stored with, and `POST` answers that
  fact's id: a `self` sent then is not stored. It names the types
  extraction gives (`concept`, `event`, `organization`, `person`, `place`,
  `product`, `unknown`) and `self`, which extraction never gives but a
  writer may send: `GET /v1/profile` lists a fact typed `self` first, and
  only in lower case. The context block of `GET /v1/context` does not read
  the type, and the description says so: it shows a fact typed `self` as
  "The user" only when its subject is the end user. The body field had no
  description.

### Security

- **A key pasted on the `EXTRACTION_PROVIDER` line by mistake is no longer
  answered by `GET /health`**, which the shipped Caddyfile serves to anybody
  with no key: its `provider` is now `gemini` or `mistral`, never the line
  as written.

## 1.0.7 (2026-11-02)

### Before and after upgrading

- **Nothing to do.** No migration, no new setting, nothing in the API changes.
  The dashboard is built with one more package (below), so an image you build
  yourself downloads it; the published images carry it.

### What the store answers differently

- Nothing. The store, the API and the engine are those of 1.0.6.

### The dashboard

- **Selecting a node with many connections no longer draws a wall of
  labels.** Until 1.0.6 the page wrote the name of every neighbour of the
  selected node, and at a few hundred neighbours they covered each other
  (screenshot of 2 Nov 2026, 2,249 facts). Now at most twelve neighbours are
  named, the strongest by shared facts, placed so that none overlaps; the
  others stay as dimmed dots. A **Focus** button shows only the selected node
  and its strongest neighbours ("12 of 275 links", "+ more" to widen,
  "Leave focus" to come back).
- **A new look for the graph**, in the visual language of Hindsight's: a dark
  navy surface, nodes coloured by how recently they were mentioned (blue,
  oldest, to coral, newest) and sized by their number of facts, thin curved
  edges coloured by family with a closed fact fainter, a floating card for
  the selected node. The light theme follows the dashboard's.
- **A 3D view**, behind a 2D/3D switch. It is fetched only when you open it
  (three.js is most of the weight), so the 2D page loads as before.
- **Full screen, zoom in, zoom out, reset, and Pause/Resume of the layout.**
- Measured on a local install with 1,000 facts written through
  `POST /v1/facts` (no model) and on synthetic graphs of 30, 960 and 1,000
  nodes in a headless browser. Not measured: an account of 2,000 or more real
  facts, a phone (only a narrow window with touch emulated), a click on a node
  in the 3D view. With no model configured every fact has no family, so the
  colours by family were seen only on synthetic data.
- New package in the dashboard build, MIT: `3d-force-graph` 1.80.1, with the
  packages it brings (`docs/DEPENDENCIES.md`).

### Documentation

- `docs/guide/troubleshooting.md` no longer spells out the log prefixes used
  before 1.0.1; it points to the 1.0.1 entry of this file, where they stay.

### Security

- No change.

## 1.0.6 (2026-11-02)

### Before and after upgrading

- **Nothing to do.** No migration, no new setting, nothing in the API changes.
  The dashboard is built with three new packages (below), so an image you
  build yourself downloads them; the published images carry them.

### What the store answers differently

- Nothing. The store, the API and the engine are those of 1.0.5.

### The dashboard

- **The Memory Graph page is readable at a thousand facts.** It was drawn by a
  simulation of our own, written for a few hundred nodes, and at 959 nodes
  every label was drawn over the others (screenshot of 1 Nov 2026). It now
  draws with Sigma.js on WebGL and lays the nodes out with ForceAtlas2: a
  label for the nodes big enough to carry one and more as you zoom in, the
  neighbours of the node under the pointer (or selected) lit and the rest
  dimmed, a closed fact fainter than a current one. Measured on a local
  install with 997 facts written through `POST /v1/facts` (no model): 374 nodes,
  readable, no error in the browser. Not measured: an account of 2,000 or more
  facts, a phone.
- New packages in the dashboard build, all MIT: `sigma` 4.0.3, `graphology`
  0.26.0 and `graphology-layout-forceatlas2` 0.10.1
  (`docs/DEPENDENCIES.md`).

### Documentation

- Three engine behaviours that were in the product and not in the guide are
  there now: the order of memories that carry the same moment, a past fact
  written with no start (`docs/guide/time.md`, `docs/guide/api.md`), and what
  the log says of a memory erased while its facts are extracted, with the
  prefixes of the engine's log lines (`docs/guide/troubleshooting.md`).

### Security

- No change.

## 1.0.5 (2026-11-01)

### Before and after upgrading

- **Nothing to do for an install of your own.** The dashboard's Webhooks
  page changes how a new endpoint is made (below); nothing is migrated and
  every endpoint you have keeps the project it has.

### What the store answers differently

- **The Webhooks page no longer starts on "Every project".** With more than
  one project in the account the project is chosen before the endpoint can be
  added, and "Every project" is one of the choices, with the sentence that it
  also receives the events of projects made later. An account with one project
  sees no choice, as before. Through the API nothing changes:
  `POST /admin/webhooks` without `project_id` is still an endpoint for every
  project, which a script written against 1.0 relies on.

### Security

- A key that could write memories could delete the whole account it belonged
  to (`DELETE /v1/account`, Cloud, accounts made with `POST /v1/agents/init`
  that nobody signs in to). Found by the documentation review of 1 Nov 2026.
  The `admin` scope is now required, as for the routes that issue keys.

## 1.0.4 (2026-11-01)

### Before and after upgrading

- **Nothing to do.** One sentence of the API description changes and nothing
  the product does. `DELETE /v1/memories/{id}` used to say that a restore of
  a backup taken before an erasure makes the erasure again. That holds for
  `restore.sh` of a Self-hosted install, which exports the erasure records
  before (`manage erasures-export`) and replays them after (`manage
  erasures-replay`); a restore done any other way brings back what the dump
  held ([Operations](docs/guide/operations.md#backups)). The OpenAPI
  document you generate from the API carries the corrected sentence.

### What the store answers differently

- Nothing.

### Security

- No change. The corrected sentence is the one the erasure promise rests on:
  an erasure survives a restore only where the records of erasures are
  replayed.

## 1.0.3 (2026-11-01)

### Before and after upgrading

- **Nothing to do for the extraction rules of a gpt-oss writer chosen on the
  Models page** (below). They apply from the first write after the upgrade;
  facts already written are not rewritten. To read old memories again with
  them, `manage reextract --no-errors --empty` queues the memories that ended
  with no fact, at one model call each. Memories that already hold facts are
  not re-read by any command.

- memory_core 6.2.0, and no migration for the edits (below): a copy an edit
  left open before the upgrade stays open, because the new value was judged
  then and a restatement is not judged again. Close it with
  `PATCH /v1/facts/{id}` (or `POST /v1/facts/{id}/forget` with `at`);
  `GET /v1/facts?user_id=...` shows both values open where it happened.

### What the store answers differently

- **A gpt-oss writer chosen on the Models page gets the extraction rules
  measured on it.** Since 0.1.20 (7 Oct 2026) two rules of the extraction
  prompt are on for a gpt-oss writer alone, measured on it: a change of state
  is written as the new state in the present ("Tom moved to Munich" is "Tom
  lives_in Munich", current, which the judge then weighs against "Tom
  lives_in Berlin"), never as a past event of its own; and the observation
  stays faithful to the memory (a memory about someone or something else
  keeps its own subject, a shared image keeps its caption, a time keeps its
  precision). The product decides "a gpt-oss" from the writer's model name
  (`gpt-oss` in it, whatever the letter case: Scaleway's `gpt-oss-120b`,
  OpenRouter's `openai/gpt-oss-120b:nitro`), the Models page's model first when the page
  chose one. That choice never reached the extraction: the property that
  carries it, `forced_model`, was declared only on the providers' protocol
  (`core.llm.Provider`, a `typing.Protocol`, whose members a class that only
  matches it does not inherit), so on every real provider the extraction read
  the file's model name (`MISTRAL_EXTRACTION_MODEL`, "mistral-small-latest" by
  default). Every release from 0.1.20 to 1.0.2 has it. A writer chosen on the
  Models page with a gpt-oss model, among them the Cloud's European writer
  (Scaleway gpt-oss-120b, chosen there for the region `eu`), wrote without
  the two rules; the calls themselves always went to the chosen model. Now
  both providers state the model the page chose, the European writer gets the
  rules, and a test checks every member of the protocol on every provider the
  product can build. Not affected: a writer named in the file (the rules
  followed its name, as measured), Gemini (recognised by its client), and
  every other model (no rule is tied to them). Measured once with the real
  writer on a bench of ours that is not part of this release (1 Nov 2026), a
  small sample:
  the 14 hardest change cases, three times each, one session; changes that
  ended right 0 of 33 before and 7 of 33 after, "Northwind Hosting costs 50
  euro per month." left with no fact 2 times in 3 before and 0 in 3 after,
  the two guard cases that must not close failing 4 times in 6 before and 3
  after; EUR 0.065 and 0.075 for the two runs. What it costs: on 7 Oct 2026
  the two rules made the writer's prompt about 12% longer and its answer about
  20% richer in facts (78 against 65 on the same memories), so a writer of this
  kind, the Cloud's European one included, spends about 12% more per memory
  and its facts are judged one call more often.

- **Editing one of the memories that state a fact to a new value closes the
  fact.** "I work at Acme" told by three memories is one fact with three
  sources (`observation_count` 3); `PATCH /v1/memories/{id}` on one of them to
  "now I work at Beta" left Acme open beside Beta, in `GET /v1/facts` and in
  the context's known facts, because the judge was never shown it: the edited
  memory was still one of its sources, and a memory's own facts never close
  each other. A new memory saying Beta closed it; the same words as an edit
  did not. Now the judgement of the edit weighs Acme as another memory's
  fact, once every statement of the new text is written, and Acme is
  closed where Beta begins, `invalidated_by` Beta, stated by the two
  memories that still say it (their text stays, and the context says what
  they state changed later). The same for the copies the agents keep in
  their own namespaces. An edit that still says Acme, in other words or
  beside Beta and in either order, leaves the fact as it was (same row,
  same sources, same first source and count; only its `last_confirmed_at`
  moves, as for any restatement); one that says something unrelated only
  takes its own source away, as before. A statement in the past tense of the
  new text ("I no longer like Acme") is weighed as it is written, before the
  rest of the text, and still does not see the copies. Nothing of the copy
  is written while the model is asked: a forget of another memory that
  states it, or an edit of one, does not wait for the edit's judge, and
  each takes only its own source away. Forgetting the edited memory
  afterwards gives Acme back (above). No prompt changes; the judge is shown
  one candidate more, the copy, and only on such an edit.

### Security

- Nothing changes in what an account can reach. The extraction prompt of a
  gpt-oss writer carries the two rules measured on it (the text that was meant
  to be sent since 0.1.20), to the same provider the install already chose;
  nothing new leaves the machine. An edit's withdrawn copies are handled by
  id; the logs keep ids and counts, never what an end user said.

## 1.0.2 (2026-11-01)

### Before and after upgrading

- **Nothing to do for an install.** The image is laid out as before
  (`/app/requirements.lock.txt`, `/app/alembic.ini`, `/app/entrypoint.sh`),
  `docker-compose.yml`, `docker-compose.image.yml`, `.env.example` and
  `install.sh` stay where they were, and the commands of the guide are the
  same.

- **From a clone of the repository, ten files moved out of the root**, so
  that it holds what a visitor reads: the four `requirements*.txt` are in
  `requirements/` (same names; `make lock` and `make image` know),
  `Dockerfile.dev` and `docker-compose.test.yml` in `dev/`, `alembic.ini` in
  `alembic/` (from the root, `alembic -c alembic/alembic.ini upgrade head`;
  in the container, `alembic upgrade head` as before), `entrypoint.sh` in
  `deploy/`, and `CONTRIBUTING.md` and `SECURITY.md` in `.github/`, where
  GitHub still shows them. A script of yours that names one of these paths
  needs the new one.

- The guide says three more things: the `min_score` floor on a search and
  the value measured for it (`docs/guide/api.md`); what an agent should save,
  and leave out, so the memory stays clean (same page); and what happens to a
  write after a crash or a restart, so the failures to watch are the visible
  ones (`docs/guide/troubleshooting.md`). Nothing the product does changes.

- Two scripts that measure what the guide claims, run on your own machine
  with no key (`scripts/concurrent_agents.sh`: 30 agents on two processes;
  `scripts/soak.sh`: hours of load on one process, with the API's memory and
  the database's size sampled every minute). Nothing the product does
  changes; the numbers are in `docs/guide/limits.md`.

- memory_core 6.1.1: comments and docstrings only, no Italian left in them;
  nothing the engine does, sends to a model or prints changes.

- No migration for what a deletion gives back (below): the facts closed by a
  memory forgotten before the upgrade stay closed; erasing that memory after
  the upgrade (`DELETE /v1/memories/{id}?erase=true`) gives them back.

### What the store answers differently

- **Deleting the memory that closed a fact makes the fact true again.**
  "I live in Paris", then "now I live in Zanzibar": the judge closed Paris,
  and forgetting or erasing the Zanzibar memory, deleting its agent
  namespace, or editing its text so it no longer says it, left Paris closed
  although its memory was live and nothing contradicted it any more. Now
  Paris comes back as a NEW open fact: same subject, relation and object,
  `source_memory_ids` the live memories that say it, a new `created_at`, and
  a `valid_from` where Zanzibar stopped standing: the moment Paris was closed
  when Zanzibar is erased (with its memory or its agent namespace: it never
  was), the forget or the edit's arrival when it is forgotten or edited away
  (Zanzibar stays in the history until then). So `as_of` answers one place
  on every date. The closed Paris row is not touched (`invalid_at`,
  `closed_known_at`, `invalidated_by`), so `known_as_of` before the deletion
  answers it as it did; nothing links the new row to it. Only when nothing
  else closes it: Paris stays closed while Zanzibar is said by another live
  memory, while another value of the same subject and relation is open ("now
  I live in Rome", whatever the relation's single-value label), when no
  memory vouches for Paris any more (none live, or the one that said it was
  edited since, or a memory told since says it is over, "I used to live in
  Paris": a source vouches only with a text that arrived before the store
  learned Paris had ended), or when a later Paris row is in the history
  already (given back once and ended since). A fact posted with
  `POST /v1/facts` needs no memory and comes back with none. Only a fact
  closed by a newer one is given back: one closed in place (a past
  statement, `POST /v1/facts/{id}/forget`) names no closer. A closer dated
  ahead and deleted before its date gives Paris back from where it was to
  end. No model is called on a deletion; a fact given back carries the
  judgement of the row it repeats, and one whose vector was still pending
  inherits its late judgement, which the vector drain asks when the vector
  arrives (`services/vectors.py`), as it would have for the closed row.
  The closed row is history: `PATCH /v1/facts/{id}` on it answers 409
  `fact_not_current` with no successor; correct the new row.
  `DELETE /v1/memories/{id}` (forget and erase) and `DELETE /v1/agents/{id}`
  answer a new `facts_reopened` count, and the access trail's row carries it
  in `meta` when it is not zero; no webhook is sent for a fact given back
  (there is no event for a fact that becomes true). The erasure of an end
  user or of a project gives nothing back: all their facts go.

- **A memory forgotten and then erased keeps the start the forget gave.**
  Paris given back at the forget begins at the forget; erasing the memory
  afterwards does not move it earlier (that would edit the row), so `as_of`
  a date between the move and the forget answers no place at all.

- **An agent can now correct a wrong fact and forget a wrong memory over MCP.**
  Before, the MCP door had four tools (`korely_add`, `korely_search`,
  `korely_get_facts`, `korely_get_context`): an agent could add and read, and
  fixing or retracting needed a REST call. Now `tools/list` shows six.
  `korely_correct_fact(fact_id, subject?, predicate?, object?, close?, at?)`
  is `PATCH /v1/facts/{id}` (and, with `close=true`, `POST
  /v1/facts/{id}/forget`) through the same service functions: a corrected
  fact is closed and a new row is written, never edited in place, and
  `as_of` / `include_invalidated` still show the old one; only a current fact
  can be corrected (the 409 `fact_not_current` of REST). `korely_forget_memory(memory_id, erase?)`
  is `DELETE /v1/memories/{id}`: the memory drops out of every read and the
  facts only it stated are closed, and with `erase=true` it is removed for
  good; the answer counts the facts closed or removed. Nothing to do on
  upgrade: a client lists the tools again on its next session.
  A key needs `memories:write` for both, as REST does, and is refused the
  ids of another project (or, for a confined key, of another end user) as
  "not found".

- **The audit trail of a correction, a close and a forget says the same
  thing from either door.** `PATCH /v1/facts/{id}`, `POST
  /v1/facts/{id}/forget` and `DELETE /v1/memories/{id}` now write in `meta`
  the counts the MCP tools write (`facts_closed`; `status`;
  `facts_invalidated`, `facts_deleted` and `erase`), where they wrote none
  or only `erase`. A reader of `GET /v1/audit` that matched on an empty
  `meta` for those actions sees the counts now; ids and counts only, never
  text.

- **A synchronous write erased while its facts were being written answers
  201.** With `WRITE_ASYNC=false`, a `POST /v1/memories` whose memory was
  erased (by an erasure of it, of its end user or of its agent) while the
  model was writing its facts answered 500, although the write had worked:
  it read the erased row again. It now answers with the memory as stored,
  and the erasure stands. Nothing to do.

- **Under a burst from one account, a search waits its turn instead of
  failing.** Before, an account had four places at the local embedder per
  process, and a REST search past them (`POST /v1/memories/search`) was
  answered at once with 503 `search_unavailable`; REST's four and the MCP's
  four also added up there, so `korely_search` and `korely_get_context`
  were refused too. With 30 agents of one account (15 REST, 15 MCP) on two
  processes, 549 searches were refused and passed only because the test
  client retried (`scripts/concurrent_agents.sh`, 31 Oct 2026); without
  retries about half fail. Now `POST /v1/memories/search`, `GET
  /v1/context`, the screen's search (`GET /admin/memories/search`),
  `korely_search` and `korely_get_context` wait for one of the account's
  places, REST's and MCP's together one count of four per API process (two
  processes, eight), and the answer comes when the turn does. A read holds
  its place only while its vector is computed, not through the rest of its
  work, and it waits only once everything it could be refused for has been
  checked: a malformed body or query (422), a key without the scope or a
  confined key naming another end user (403) and the Cloud's monthly limit
  (429) are answered at once, as before. The wait holds no request thread and
  no database connection, so another account's requests are served
  meanwhile, and its searches go ahead of the backlog. Only a read that
  waited 20 s for its place (`WAIT_SECONDS`) is answered as before: the
  search with 503 `search_unavailable`, now with `Retry-After`, the context
  with `degraded: true`, the MCP's tools with `search_unavailable`. A
  burst's latency moves from refusals to waiting: a client that retried on
  503 sees fewer of them and longer answers, and a client timeout under 20 s
  can now fire before the answer under a heavy burst. With
  `EMBEDDING_PROVIDER=gemini` nothing changes: the places are the local
  embedder's, and a Google vector takes none. Writes are unchanged: a write
  past the places is stored (201) and its vector computed by the worker.
  Nothing to do on upgrade.

### Security

- The two new tools are writes behind the same walls as their REST twins: the
  `memories:write` scope, the key's project and end users. Each call, refused
  ones too, is in the audit trail as `facts:correct`, `facts:forget` or
  `memories:delete` with actor `mcp`, the key, the target id and counts, never
  the text. Nothing else changes in what an account can reach or in what the
  logs keep.
