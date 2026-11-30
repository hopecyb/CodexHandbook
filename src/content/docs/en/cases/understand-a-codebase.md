---
caseCategory: development
directoryOrder: 60
contentType: case
title: 'Understand a Codebase: Map a Verifiable Main Request Path'
description: Explore a synthetic 20-file Python project read-only and verify a request-to-response map using file and line references, inputs and outputs, and counterexample correction.
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: The synthetic 20-file project, reference map, 3 required citations, and 8 request tests were checked locally; real repositories, network deployment, and model comprehension success rates were not verified.
  environment: Darwin / arm64, Python 3.12.11; offline request simulation using the standard library, with no third-party dependencies.
  evidence:
    - label: View this page's actual execution record
      href: "#实际运行记录"
prev:
  link: /en/cases/
  label: Choose a hands-on task
next:
  link: /en/cases/workflows/explore-plan-execute-verify/
  label: Explore—plan—execute—verify
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: A 20-file synthetic project, a reference path map, citation validation scripts, and counterexamples
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

When you first take over a project, its directory tree tells you “which files exist,” not “which files a request passes through.” Use a synthetic 20-file project to practice read-only exploration and deliver a main request-to-response path map that others can check against the code, rather than trusting a plausible-sounding architecture overview.

This exercise is for developers who can read a little Python but do not yet know this project. The 45–75 minute estimate is editorial and has not been timed with readers. Reference commands require Python 3.10+; no dependencies, network connection, or advance understanding of every file is needed.

![A magnifying glass traces a small ball's path through connected modules, while unconnected modules beside it stay dark](/illustrations/en/a1-codebase-path.webp)

## Minimal example

Open `examples/complete-workflows/developer/codebase-tour/starter/mini-service/` and run from that directory:

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

This command simulates a task query. Input comes from standard input; output is one JSON line whose body should contain `T01` “检查灯塔” and `T04` “整理索引,” with business `status` `200` and process exit code `0`. It does not launch a browser, listen on a port, or start a real HTTP service.

`PYTHONDONTWRITEBYTECODE=1` prevents Python from writing bytecode caches into the input project. “Read-only” here means more than leaving functions unchanged: it also means not adding configuration, installing dependencies, or generating temporary files in the original project. Write your map to the exercise pack's `my-output/`, not back into `starter/`.

The smallest question this exercise must answer is: why does `team-a` receive T01 and T04, but not T02 or T03? “Because the service layer handles it” is not enough to guide a change. A satisfactory answer identifies the filter expression, data source, caller, and output return location.

## Materials and delivery contract

[View the materials README](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). You can also [Download the complete exercise pack v1.0.0 (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). All requests, task titles, and modules are synthetic teaching examples; see the materials' `LICENSE.md`.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Exactly 20 project files
│   ├── app/                   # Entry point, routing, handlers, business logic, data access
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

`starter/mini-service/` is the boundary of the unfamiliar repository; do not mistake the teaching materials' `solution/` for the project implementation. Finish your own map before reading the reference answer. Check the current directory before running commands: commands inside the project differ from validation commands at the exercise pack root.

Deliver `my-output/map.md` with the entry point, a main path of roughly seven steps, file and line references, data filtering, failure branches, side branches, and unanswered questions. Line references are relative to `starter/mini-service/`, for example `app/router.py:10`. References are not decoration: every important transition should locate an actual call or import.

## Full exercise

### 1. Find the entry point from how the project runs, not directory names

Give Codex `prompts/01-explore.md`, or use this shorter prompt:

```text
Read only starter/mini-service, not solution, and first list the 20 files.
Find the real entry point from the README's python3 -m app and trace the given request to its JSON response.
Give a reading order first, then a main path of at most 8 steps, with file:line and a short code snippet for every call edge.
Mark calls you have not seen as unconfirmed; do not invent connections from the names handler, memory, or audit.
Do not change source code, install dependencies, or start network services; write the map only in my-output.
```

This example runs with `python3 -m app`. The module entry point imports `cli.main` at `app/__main__.py:1` and executes `raise SystemExit(main())` on line 3. This fact is a stronger exploration starting point than “the project contains a file named handler.”

Next read `app/cli.py`: it reads JSON from standard input, calls `parse_request`, then `dispatch`, and finally serializes the response. Seeing a function definition does not confirm the main path; return to its call sites to check arguments and return values. Otherwise, the map may accidentally include old code in the same directory.

Directory browsing helps locate code, but the first pass does not need a file-by-file summary. Narrow the question to the given input, follow the path that actually executes, then add exception branches. This reduces the risk of describing “components that might be used later” as “components already running now.”

### 2. Deliver a map that can be checked edge by edge

Continue with `prompts/02-map.md`:

```text
Write the given request's main path in my-output/map.md without modifying the input project.
Cover entry, parsing, dispatch, owner validation, business filtering, data reading, response wrapping, and serialization.
For every call edge, include file:line, a short snippet, input, and output; keep the main path within 8 steps.
Explain why T01/T04 remain and T02/T03 are excluded, and describe at least two failure branches.
Separate facts read in code, inferences, and unconfirmed items; check whether legacy_handler and audit are actually called.
```

The reference main path has seven steps. This is not a directory-responsibility table; its structure follows the actual locations this request visits:

| Step | Evidence location | How input or state changes |
|---|---|---|
| Entry | `app/__main__.py:3` | Calls `main()`, eventually returning a process exit code |
| Parsing | `app/cli.py:11`, `app/http.py:12` | JSON text becomes a `Request` object |
| Dispatch | `app/cli.py:15`, `app/router.py:10` | Enters `list_tasks` after path and method checks |
| Field validation | `app/handlers/tasks.py:8`, `app/validation.py:5` | Restricts owner in query to two known values |
| Data reading | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | Reads the task list from the local JSON file identified by configuration |
| Filtering and projection | `app/services/task_service.py:6`, `:7` | Excludes other owners and archived items, sorts by ID, and keeps only id/title |
| Output | `app/responses.py:2`, `app/cli.py:16` | Wraps status and body in a dictionary, then serializes to standard output |

Distinguish the two return layers carefully: `responses.response` returns a Python dictionary; `cli.main` converts it to a JSON string. Describing “returns a dictionary” as “sends a network response” overstates this example's implementation.

The complete reference map, `solution/map.md`, adds call snippets and sources for every step. It is not meant for word-for-word copying; it demonstrates evidence density. Someone reading your map should be able to follow the arguments through the code, rather than imagine connections between a few module names.

### 3. Explain business rules with specific records

`data/tasks.json` contains four synthetic tasks: T01 and T04 belong to `team-a` and are not archived; T02 also belongs to `team-a` but is archived; T03 belongs to `team-b` and is not archived.

The key expression on the main path is at `app/services/task_service.py:6`:

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

For this request, `owner` is `team-a`, so T02 is excluded because it is archived, and T03 because its owner differs. The next line sorts by ID and projects the results to the two fields id/title. “Projection” here means keeping only the fields to return to the caller, rather than returning every original field unchanged.

Although the data-access module is named `memory.py`, it reads JSON with `DATA_FILE.read_text` on every call. `app/config.py:3` determines the file location. The absence of “database” in a name does not prove there is no database, and “memory” does not prove caching: read the implementation.

### 4. Add error branches that change the path

A success-only map is a starting point, but does not sufficiently identify troubleshooting entry points. This project requires at least these distinctions:

| Input | Decision location in code | Business status / process exit code |
|---|---|---|
| Unparseable JSON or query is not an object | Exception branch at `app/cli.py:12` | `400` / `2` |
| Missing or invalid owner | Exception branch at `app/handlers/tasks.py:9` | `400` / `0` |
| Path is not `/tasks` | `app/router.py:6–7` | `404` / `0` |
| Non-GET method for `/tasks` | `app/router.py:8–9` | `405` / `0` |

Business status expresses the request result; the process exit code expresses whether the simulator handled this command normally according to its input structure. Do not claim that every `400` means process exit `2`. This also shows why “no execution error” does not prove business success.

Data-read failures are not yet caught gracefully. If the data file is corrupt, the current implementation may raise an exception and exit. The reference map lists this as an unconfirmed robustness issue instead of inventing a nonexistent `500` response handler. Record gaps found during exploration; do not use this task to refactor them as a side activity.

## Incorrect example and rewrite

`solution/wrong-map.md` is an author-designed counterexample, not a real model conversation:

> The command first enters legacy_handler, then writes logs through audit; memory reads tasks from a database, and router returns tasks for all owners.

The problem is not a lack of detail: the core connections lack source-code evidence. `legacy_handler.py` defines an old handler, but `router.py` imports `handlers.tasks.list_tasks`. `audit.py` has a formatting function but is not connected to the current main path. Reading the source also reveals no database connection.

| Incorrect claim | Evidence to check | Correction |
|---|---|---|
| legacy_handler is the entry point | Imports and calls in `__main__.py` and `cli.py` | The entry point calls `cli.main` |
| Every request writes an audit log | audit's definition and references in the project | The file exists, but the current main path does not call it |
| memory reads a database | `repositories/memory.py:7` and `config.py:3` | It actually reads local JSON |
| Returns tasks for all owners | `services/task_service.py:6` | Filters by both owner and archived |

The correction prompt is in `prompts/04-correct.md`. Its key is returning to call evidence rather than asking the model to improvise again:

```text
This map treats filenames as execution relationships. Start again at app/__main__.py and follow actual calls.
Find evidence separately for the four claims about legacy_handler, audit, a database, and “all owners.”
Output “old claim / file:line and short snippet / correction”; retract unsupported claims or mark them unconfirmed.
Rewrite only my-output/map.md; do not add source code to make the old map correct. Keep the incorrect sample.
```

Deleting “unused files” would be a separate change task. This page only asks you to show that this path does not pass through them; one request not calling them does not establish that they are useless for every future purpose.

## Verification

First perform three specific line-reference spot checks instead of asking Codex broadly, “Is this map right?”:

1. Open `app/__main__.py:3`, verify `raise SystemExit(main())`, and check above it that main is imported from `cli`. This checks the entry point and source of the process exit.
2. Open `app/router.py:10`, verify `return list_tasks(request)`, and confirm that the import target is `handlers.tasks`. This checks one real call edge in the map.
3. Open `app/services/task_service.py:6`, verify the complete combined condition, and inspect the data source on line 5 and return projection on line 7. This checks the filtering rule, not just a function name.

Use `prompts/03-verify.md` and run in `starter/mini-service/`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

The 8 tests cover the team-a success path, team-b, missing owner, unknown owner, extra query fields, route and method errors, invalid JSON, and invalid request structure. Route and method each send one request within the same test; test count is not request count.

Return to the exercise pack root and run:

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

The first checks the reference map. The second checks that your map includes the three required anchors and code snippets, verifies that all matched citation line numbers fall within their files, reruns the fixed request and tests, and checks the 20 file hashes.

This checker is not a judge of natural-language comprehension. It cannot prove that an arrow between two correct citations is correct, or detect every unsupported claim without a citation. Even after it passes, a human must read call sites edge by edge and move unsupported conclusions about “caching, authentication, and deployment” into the unconfirmed section.

## Failure recovery

| Symptom | Check first | Next step |
|---|---|---|
| `No module named app` | Are you in `starter/mini-service/`? | Correct the current directory; do not install third-party packages first |
| `400` with exit `0` | Is this a business-field error or a JSON structure error? | Compare handler branches; do not change exit codes arbitrarily |
| Line references do not match | Did you read a different version or a same-named file elsewhere? | Return to the bundled source, locate evidence again, and update your map |
| Input hashes changed | Were source files changed, files added, or caches generated? | Compare diffs, move self-generated files out of the exercise copy, and reread the original materials |
| Incorrect map fails validation | Are entry, routing, or filter anchors missing? | Retrace with the correction prompt; do not mechanically paste three snippets into the answer |
| Exception after data-file corruption | Does the implementation actually catch it? | Record an unhandled branch; do not invent a recovery mechanism in the map |

If the map itself is wrong, keep the previous version and correction record, and redraw it in a new artifact; leave the source project unchanged. If you accidentally changed the source, inspect the diff first and restore this exercise's files from clean materials. Do not run a whole-repository reset that could affect other work.

<span id="实际运行记录"></span>

## Actual execution record

On 2026-11-30, the valid request, 8 unittest tests, and independent check were actually run on Darwin / arm64 with Python 3.12.11. The reference check printed:

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

The process exited `0`. The valid request returned T01 and T04; all 20 input-project file hashes stayed unchanged before and after execution. Execution records and machine-captured output are in the materials' `validation/record.md` and `validation/run-output.json`.

The reference map's three key lines and adjacent calls were checked against source code. The counterexample teaches correction; it is not an actual failure by a particular model. Network servers, databases, concurrency, real authentication, and ordinary reader completion rates were not tested; one passing script does not establish those results.

## Completion criteria and next step

- The map starts at the actual runtime entry point, with checkable locations for every important call edge.
- You can explain the two included and two excluded records, distinguishing business status from process exit code.
- Side branches are explicitly marked as not traversed; filenames are not treated as execution evidence.
- Three citations, one successful request, and error branches are checked; input hashes stay unchanged.
- Facts read, actual execution, inferences, and unconfirmed items each have their place, without invented system capabilities.

Keep your `map.md`. Before the next change, update the relevant paths and then narrow the task to one verifiable change. Continue with the [understanding template](/en/prompts/templates/understand/) or [explore—plan—execute—verify](/en/cases/workflows/explore-plan-execute-verify/), using the map as evidence for planning rather than skipping exploration and editing code immediately.
