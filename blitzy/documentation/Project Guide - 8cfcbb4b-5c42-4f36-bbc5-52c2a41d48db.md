# 1. Executive Summary

## 1.1 Project Overview

`hello_world` is a 14-line Node.js HTTP server that answers every request on `127.0.0.1:3000` with a fixed greeting. This delivery is the record of what that service actually does: a one-page QA report on its test surface, the exact bytes a live request returns, and the failure paths nobody has exercised — written for the engineer who must trust the server without reading its source. No application code changed: the work adds one document, `QA_REPORT.md`, beside six untouched files.

## 1.2 Completion Status

89% of the scoped work is complete: 12.5 of 14.0 hours. The deliverable is the only path the work adds, and every value it states was reproduced against the running process on Node `v22.24.0`. The 1.5 remaining hours are the three items in 1.4 and 2.2.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 89% Complete
    "Completed Work (12.5h)" : 12.5
    "Remaining Work (1.5h)" : 1.5
```

| Metric | Hours |
|---|---|
| Total Hours | 14.0 |
| Completed Hours (Baseline: Human with agentic-assist) | 12.5 |
| Remaining Hours | 1.5 |
| Completion | 89% |

## 1.3 Key Accomplishments

- The test surface is recorded as it behaves: one placeholder script that always exits `1`, a runner that discovers nothing, an empty dependency tree, coverage unmeasured (`QA_REPORT.md:5-11`).
- The live response is captured to the byte — `HTTP/1.1 200 OK`, `text/plain`, `Content-Length: 14`, body `Hello, World!\n` — and reproduced on a second path (`QA_REPORT.md:13-27`).
- Both exercisable failure modes are recorded with the exit code and the reply each produced; five further paths are named untested with the reason (`QA_REPORT.md:29-39`).
- The six files the document describes are byte-identical to commit `8bb4eb6`; the document is the only path the work adds.
- The one-page cap holds: 39 lines, 14 one-line bullets, three areas, no severity model, no finding identifiers, no remediation register, no coverage percentage.

## 1.4 Critical Unresolved Issues

Three items remain open — 3 of the 17 scoped work items, which are 16 requirements and one record the repository lacks. None blocks handing over the document; each needs a small edit or a decision.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| The coverage area establishes the empty dependency tree but never states that the manifest declares no `engines` field, nor that the two `test*` files are zero-byte ignore lists (`QA_REPORT.md:7-8`) | A reader must open `package.json` for the declared shape; nothing stated is false | Document owner | 0.5h |
| The `npm create` instruction was never executed and nothing in the repository records why | A later reader could reinstate it and rewrite `package.json` and `package-lock.json`, breaking the byte-identical tree | Repository owner | 0.5h |
| Two of the five untested error rows — `EACCES` on a port above 1024, and client disconnect against a handler that answers synchronously — describe paths this process can barely reach (`QA_REPORT.md:36-37`) | The untested list reads as a fuller failure surface than the code supports | Document owner | 0.5h |

## 1.5 Access Issues

No access issues identified. The service binds loopback only, resolves no packages, reads no environment variable and needs no credential or external service; every check ran against the local process.

## 1.6 Recommended Next Steps

1. [High] Treat the four recorded wire values and the two exercised outcomes as the contract for `server.js` until a suite pins them.
2. [Medium] Add the clause naming the absent `engines` declaration and the two zero-byte ignore lists — 0.5h.
3. [Medium] Record the scaffolding disposition inside the repository so the manifest and lockfile are not rewritten later — 0.5h.
4. [Low] Reword the two doubtful-reachability error rows — 0.5h.
5. [Low] Re-run the two requests and the two error checks whenever `server.js` changes.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Coverage area — test-surface assessment | 2.5 | Manifest and lockfile read, filename and keyword sweep for test markers, both runner commands run, the empty dependency tree captured, and the five-bullet area written with the unmeasured-coverage statement (`QA_REPORT.md:5-11`). The 0.5h balance is carried in 2.2. |
| Response confirmation and wording reconciliation | 3.5 | One readiness-gated live run; two requests captured for status line, `Content-Type`, `Content-Length` and exact body bytes; byte-identity compared across paths; the three citations, the entry-point reason and the differences sentence written (`QA_REPORT.md:13-27`). |
| Error-path area and its two exercised checks | 2.5 | Enumeration of every reachable failure from `server.js:1-14`, the bound-port and malformed-head checks with verbatim stderr and the 47-byte reply, and the seven-row inventory with five untested paths (`QA_REPORT.md:29-39`). The 0.5h balance is carried in 2.2. |
| Report shape, caps and apparatus discipline | 2.0 | One-page budget held across 39 lines and 3533 bytes; three areas in the prompt's order; 14 one-line bullets, one value table, each of six cited commands once; no severity values, finding identifiers, remediation register, appendix or coverage percentage. |
| Tree preservation, single runtime, check budget, evidence location and teardown | 1.5 | Six delivered files byte-identical to `8bb4eb6`, one runtime recorded once, exactly two requests and two error checks, captures kept outside the checkout, readiness taken from the startup line, port 3000 released after the run. |
| User-rule disposition | 0.5 | Both rules read to the end and the `npm create` clause settled against the no-modification requirement without executing it. |
| **Total** | **12.5** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| State the manifest's absent `engines` declaration and the zero-byte ignore-list evidence in the coverage area (`QA_REPORT.md:7-8`) — coverage-area balance | 0.5 | Medium |
| Record the `npm create` disposition inside the repository so the scaffolding command is not reinstated — path to production | 0.5 | Medium |
| Reconcile the two doubtful-reachability error rows (`QA_REPORT.md:36-37`) — error-path-area balance | 0.5 | Low |
| **Total** | **1.5** | |

Completed 12.5h plus remaining 1.5h gives the 14.0h total in 1.2 and the 89% completion figure. No hours are counted for the operator-level improvements in Section 6 — an automated suite, a configurable bind address, client-error logging, a signal handler, a corrected manifest entry point and a CI gate — because each lies outside the scope this delivery was agreed against, which forbids adding tests or dependencies and forbids any change to `server.js` or `package.json`.

# 3. Test Results

The project ships no test suite, so the results below are the runners the manifest and runtime provide, the one static gate the tree supports, and the acceptance checks run against the live process on Node `v22.24.0`. Every row was executed in this checkout and the totals are what those runs produced.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Declared suite — `npm test` | npm 10.9.9, npm-init placeholder | 0 tests (1 command) | 0 | 1 command, by design | Unmeasured — no coverage tool is configured | The manifest's only wired command cannot assert behaviour, so its red result says nothing about `server.js` |
| Runtime runner — `node --test` | `node:test` / TAP, Node `v22.24.0` | 0 discovered | 0 | 0 | Unmeasured — nothing is instrumented | A green runner that exits `0` with `1..0` is the same signal as an absent suite |
| Static parse gate — `node --check server.js` | Node's own parser | 1 file | 1 | 0 | Not applicable | `server.js` parses clean; this is the only static gate the project has |
| Manifest and dependency tree — `npm ls --all`, `npm run` | npm 10.9.9 | 2 commands | 2 | 0 | Not applicable | Zero packages resolve and one placeholder script is declared, so nothing is installed before the server runs |
| HTTP response contract — two paths | `curl` 8.21.0 against the live process | 2 requests | 2 | 0 | Unmeasured — nothing is instrumented | Every path answers `200` / `text/plain` / `Content-Length: 14` / `Hello, World!\n`, byte-identical for a root and a non-root path |
| Error-path checks — bound port, malformed head | Node 22 runtime plus a raw TCP socket | 2 checks | 2 | 0 | Unmeasured — nothing is instrumented | A bound port fails a second instance with exit `1` while the first keeps serving; a malformed head draws the parser's `400` with `Connection: close` and no body |
| Lifecycle and teardown | OS listener probe plus a Node socket | 1 cycle | 1 | 0 | Unmeasured — nothing is instrumented | The readiness line prints only after the socket binds, and teardown releases port 3000 for the next run |
| Document against the running process | Recorded value and citation comparison | 12 assertions (6 values, 6 citations) | 12 | 0 | Not applicable | Every value the document states — runtime, both paths' four fields, the exit code, the `400` reply, both runner results — matches the process, and every bracketed citation points at the lines it names |

**Not Covered**

- **The five named error paths** — `SIGINT`/`SIGTERM` handling, `EACCES` on bind, client disconnect mid-request, oversized request headers (`431`) and `MODULE_NOT_FOUND` for the absent `index.js` — were never provoked by any test or run. A human should exercise signal handling and the permission-denied bind before relying on either.
- **Coverage of `server.js`** is unmeasured: no coverage tool is configured, nothing was ever instrumented over the module, and installing one is outside this delivery. No percentage can be stated — not `0%` and not any other figure.
- **Rendering of `QA_REPORT.md`** was never exercised, because the project contains no Markdown renderer; the page cap and the structure were verified by line and byte counts (39 lines, 3533 bytes, three areas, 14 bullets) rather than by rendering.
- **The `curl.exe -si` form the document prints** was executed against the root path only; the second path's four values were captured with separate header and body files, so the `-si` form itself was not used there.
- **Behaviour under any Node version other than `v22.24.0`**, and under concurrent or sustained traffic, was not exercised: only sequential single requests were made, and the literal port allows one instance per host.

# 4. Runtime Validation & UI Verification

Every flow below was driven against the delivered process as it stands in the checkout, started with `node server.js` and stopped afterwards.

- ✅ **Start-up** — the process prints `Server running at http://127.0.0.1:3000/` (41 bytes on stdout) only after the socket binds, and stderr stays at zero bytes throughout a normal run.
- ✅ **Response contract** — `GET /` returns `HTTP/1.1 200 OK`, `Content-Type: text/plain`, `Content-Length: 14` and a 14-byte body `Hello, World!\n`, verified byte for byte.
- ✅ **Path independence** — `GET /does-not-exist` returns the same status, type and length with a body byte-identical to the root response.
- ✅ **Dependency-free start** — `npm ls --all` reports an empty tree and no `node_modules` exists; nothing is installed before the server runs.
- ✅ **Bind conflict** — a second instance against the bound port exits `1` on an unhandled `'error'` event naming `EADDRINUSE`, while the first instance keeps answering `200` with 14 bytes.
- ✅ **Malformed request head** — a garbage request line draws exactly 47 bytes of `HTTP/1.1 400 Bad Request` with `Connection: close` and no body; the handler never runs and the process survives to answer the next valid request.
- ✅ **Teardown and port release** — stopping the process that owns the port ends it, and a re-probe of port 3000 succeeds immediately afterwards.
- ⚠ **Graceful shutdown** — never exercised: `server.js` has no signal handler and no `server.close()`, so behaviour beyond process death on `SIGTERM` is unverified.
- ⚠ **Concurrency** — never exercised: no load, parallel-client or sustained-traffic run was made, and the literal port allows only one instance per host.

**Never exercised at runtime:** the five error paths listed in Section 3, any user interface (the project contains no HTML, CSS, template or asset file, and the only output is `text/plain`), any external integration (there is no datastore driver, outbound client, queue or third-party API anywhere in the tree), and any rendering of the Markdown document. The server writes nothing — no file, log sink or record beyond its one startup line.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | Benchmark | Status | Progress |
|---|---|---|---|
| Coverage area (`QA_REPORT.md:5-11`) | Accurate statement of the delivered test tooling and of what is absent | ⚠ Partial — the empty dependency tree is stated; the absent `engines` declaration and the zero-byte ignore-list grounding are not | 85% |
| Response confirmation and path independence (`QA_REPORT.md:13-26`) | Recorded wire values match the running process, on more than one path | ✅ Pass | 100% |
| Wording reconciliation (`QA_REPORT.md:27`) | Bytes quoted as observed, real differences named, the quote never smoothed | ✅ Pass | 100% |
| Error-path inventory and no-handler statement (`QA_REPORT.md:29-39`) | Two paths exercised, the remainder named untested, the absence of handlers stated once | ⚠ Partial — two of the five untested rows describe paths this process can barely reach | 85% |
| Report shape and caps | One page, three areas, 14 one-line bullets, no severity model, no finding identifiers, no remediation register, no coverage percentage | ✅ Pass | 100% |
| Single-file scope and tree preservation | One added path; six pre-existing files byte-identical to `8bb4eb6` | ✅ Pass | 100% |
| Single runtime and evidence location | One Node version recorded and used; nothing written inside the checkout | ✅ Pass | 100% |
| User Rule 1 — `npm create` | No scaffolding executed and no scaffold residue in the tree | ⚠ Sanctioned override — the rule's literal intent is undelivered by design, because the no-modification instruction outranks it | 100% |
| User Rule 2 — empty body | No requirement arises | ✅ Pass (vacuous) | 100% |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| Specification §0.6.1: the coverage area establishes the manifest's declared facts, including that no `dependencies`, `devDependencies` or `engines` field is declared | `QA_REPORT.md:7-8` establish the empty dependency tree from `package-lock.json` and `npm ls --all` but never state the absent `engines` field, and do not restate that the two `test*` files are zero-byte ignore lists | The area was written from the manifest's single declared script and the missing test tooling; the declared-shape list was not revisited when the dependency-tree evidence was added | None to accuracy — a reader must open `package.json` for the declared shape | Add one clause naming the two facts (0.5h) |
| Specification §0.6.3: a seven-row error inventory, two rows exercised and five named untested with one line each | `QA_REPORT.md:31-39` reproduce the seven rows exactly, with both exercised outcomes recorded verbatim | The seven-row set was fixed by the specification, so reproducing it was mandatory; `EACCES` above port 1024 and a mid-request client disconnect barely occur against a handler that answers from a literal | The untested list reads as a fuller failure surface than the code supports | Reword the two rows as unlikely rather than merely unexercised (0.5h) |
| User Rule 1 "New-rules Attach-01dec", whose entire body is the scaffolding command `npm create` | Not executed. No skeleton, no new directory, no manifest rewrite and no lockfile regeneration; the tree holds the same nine paths | **Sanctioned** — the instruction not to modify any file or add a dependency, carried at specification §0.1.3 and §0.3.2, outranks the rule, and the rule body names no target or constraint that survives that prohibition | Any genuine scaffolding intent is undelivered; in exchange the six delivered files stay byte-identical and the lockfile is untouched | Confirm no scaffolding was wanted and record the disposition inside the repository (0.5h) |
| Specification §0.2.2, §0.6.2 and §0.7: the runtime recorded is Node `v22.23.5` with npm `11.21.3` | `QA_REPORT.md:3` records Node `v22.24.0` — the value `node --version` returns here — and quotes no npm version | **Sanctioned** — accuracy of every recorded value governs this document, and a document whose purpose is to record what it observed cannot name a runtime the environment does not run | None; the recorded value is the one every check ran under | None — the value must not be reverted to the pinned one |
| Specification §0.6.2: the differences from the prompt's "Hello World" are enumerated as the comma, the capital `W`, the exclamation mark and the trailing newline | `QA_REPORT.md:27` names the comma, the exclamation mark and the trailing newline, and states that the capital `W` matches the prompt | **Sanctioned** — the prompt's own wording capitalises the `W` and the delivered bytes carry `0x57`, so the specification's enumeration was the imprecise statement and accuracy governs | None; the sentence is the accurate one | None — the sentence is correct as written |

**The declared shape of the manifest.** `QA_REPORT.md:7` tells the reader that `package.json` declares one script and no test infrastructure, and `:8` proves the dependency tree is empty from the lockfile and `npm ls --all`. What neither line says is that the manifest also declares no `engines` field, and that the only two files whose names contain `test` are zero-byte ignore lists rather than test artifacts. Those are exactly what make the absence claim checkable from the document alone, without opening the manifest. The fix is a single clause on one line; it changes no value and no other sentence. Decide whether the coverage area should carry that evidence inline or leave it to `package.json`.

**The scaffolding instruction.** Rule 1's entire body is `npm create`. Executing it would generate a project skeleton and rewrite `package.json` and `package-lock.json` — the two files the work is required to leave byte-identical, along with `server.js` and the three ignore lists. The no-modification instruction outranks the rule, so the command was not run and nothing in the tree records the decision. That last point is the residual risk: a reader who finds the rule beside an untouched manifest has nothing telling them it was settled deliberately, and could reinstate the command. Record the disposition where the repository is read, and confirm that no scaffolding was intended.

**Two error rows the process can barely reach.** Two of the five untested rows are `EACCES` on bind and client disconnect mid-request. Port 3000 sits above 1024, so an unprivileged bind does not raise `EACCES` here, and the handler answers from a literal without ever awaiting the peer, so a mid-request disconnect has almost no window to matter. Both are named as untested, which is truthful, but the list reads as a fuller picture of the server's failure surface than `server.js` supports. Either reword the two rows to say these paths are unlikely rather than merely unexercised, or replace them with paths the process can reach, such as accept-time descriptor exhaustion. Neither change touches the two exercised rows.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| No automated regression protection: the single behaviour is asserted by nothing, `npm test` exits `1` unconditionally and `node --test` exits `0` having discovered nothing, so neither signal can detect a change | Technical | High | High | Add a `node:test` suite that starts the server and asserts the four wire values plus the two exercised error paths; until then treat the document's recorded values as the contract | Open |
| Recorded values drift silently: nothing links the document's four wire values, exit codes or `400` reply to the code that produces them | Technical | High | Medium | Re-run the two requests and the two error checks whenever `server.js` changes, or land the suite above | Open |
| Hard-coded host-global port: the literal `127.0.0.1:3000` at `server.js:3-4` has no configuration, fallback or retry, so a second instance exits `1` and any concurrent run on a shared host collides | Technical / Operational | Medium | High on a shared host | Probe before binding and hold the port only for the check window; longer term make host and port configurable | Accepted |
| No graceful shutdown: no signal handler and no `server.close()`, so termination drops in-flight requests | Operational | Medium | Medium | Register a `SIGTERM`/`SIGINT` handler that closes the listener with a timeout before exit | Accepted |
| Client-triggered `400` responses leave no trace: the parser replies with `Connection: close` while the process writes nothing to stdout or stderr | Operational | Medium | Medium | Add a `clientError` listener that logs the remote address and error code | Accepted |
| Loopback-only bind is the sole access control: no authentication, no TLS, no rate limiting, and no body or header limit beyond the runtime defaults | Security | High if the bind widens | Low | Keep the literal loopback bind; add authentication and TLS before any change to a wider address | Accepted |
| Dead manifest entry point: `main` names `index.js`, which does not exist, so `node .` and `require('.')` fail with `MODULE_NOT_FOUND` and any tool consuming the manifest breaks | Integration | Low | Medium | Correct `main` or declare an explicit `start` script if a tool ever consumes the manifest | Open |
| No CI pipeline and no static analysis beyond `node --check`: no linter, formatter, type checker, coverage tool or workflow exists | Integration | Low | High | Gate changes on `node --check server.js` plus the suite above in a minimal workflow | Open |

The four Accepted rows describe deliberate properties of the delivered code rather than oversights: the fixed port, the loopback bind, the absent shutdown path and the absent client-error logging are precisely what the QA record documents, and changing any of them would invalidate the values it states. The four Open rows all follow from one fact — nothing pins the behaviour — and the first mitigation in the table covers most of them.

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (12.5h)" : 12.5
    "Remaining Work (1.5h)" : 1.5
```

The scoped work resolves to 12.5 completed hours and 1.5 remaining hours out of 14.0, which is the 89% reported in 1.2 and the same 1.5h itemised in 2.2.

**Requirement status across the 16 requirements in scope**

| Status | Count | Requirements |
|---|---|---|
| Completed | 14 | Response confirmation and path independence; wording reconciliation; the three-area shape; caps and apparatus discipline; the single recorded runtime; tree preservation; check budget, readiness and teardown; file mapping; Rule 1 (sanctioned override); Rule 2 (vacuous); the in-place improvement of the document; `server.js` preserved as its subject; the documentation files left untouched; live observation of every recorded value |
| Partially completed | 2 | Coverage area — the manifest's absent `engines` declaration and the zero-byte ignore-list grounding are not stated; error-path area — two of the five untested rows describe paths this process can barely reach |
| Not started | 0 | — |

**Remaining work by priority**

| Priority | Hours | Items |
|---|---|---|
| High | 0.0 | — |
| Medium | 1.0 | State the absent `engines` declaration and the ignore-list evidence; record the `npm create` disposition inside the repository |
| Low | 0.5 | Reword the two doubtful-reachability error rows |

No remaining item is High priority. Every capability the delivery promised is present and reproduced, and the three open items are accuracy refinements a reader can act on without blocking use of the document; one of them — recording the scaffolding disposition — is a path-to-production record rather than a requirement. The High-tagged action in 1.6 is an operating practice (re-check the recorded values whenever the module changes), not a work item, and it carries no hours.

# 8. Summary & Recommendations

This delivery produced one document and left the codebase otherwise untouched. `QA_REPORT.md` is 39 lines long, carries three areas, and states three things a reader can act on: the project has no test suite at all, the server answers every path with a fixed 14-byte greeting, and seven failure paths exist of which two were exercised and five were not. Every value in it was reproduced against the running process — `HTTP/1.1 200 OK`, `text/plain`, `Content-Length: 14` and `Hello, World!\n` on both a root and a non-root path, the parser's `400 Bad Request` with `Connection: close` for a malformed head, and exit `1` with an unhandled `EADDRINUSE` when a second instance meets the bound port. The six files the document describes are byte-identical to commit `8bb4eb6`, and the document itself is the only path the work adds.

The work is 89% complete: 12.5 of 14.0 hours. What remains is not missing functionality but three small closings — one clause in the coverage area naming the manifest's absent `engines` declaration and the two zero-byte ignore lists, a note inside the repository recording why the `npm create` instruction was not executed, and a reword of the two error rows that describe paths this process can barely reach. Each is half an hour and none changes a value the document records. No requirement was left unstarted, and the two rules the project was given are either settled by a higher instruction or empty.

Two metrics say most about the delivered state. First, the runners the project offers are uninformative in opposite directions: `npm test` exits `1` unconditionally and `node --test` exits `0` having discovered nothing, so neither can report a regression in the greeting, the header, the status or the bind address. Second, every value the document states is empirical — measured on a live process and true of the code as committed — which is why the six reference files being byte-identical to `8bb4eb6` matters as much as the values themselves. The success measures follow from those two facts, and all four hold: three areas present, four wire values plus both exercised error paths reproduced, the page and shape caps kept, and the reference files unmodified.

Production readiness separates into two answers. As a documentation deliverable this work is ready to hand over: accurate, internally consistent and inside every cap it was given. As a service, `hello_world` is a loopback-only demonstration — no authentication, no TLS, no rate limiting, no graceful shutdown, no operator-visible logging of rejected traffic, and a bind address hard-coded to a single host and port. Before it serves anything beyond a local check, add the suite that pins its behaviour, a `clientError` log, a signal handler that closes the listener, and authentication with TLS in front of any widening of the bind. Those are operator improvements outside the scope of this delivery; they appear in Section 6 with that caveat and are not counted in the remaining hours.

The critical path to a production handover is therefore short and ordered: pin the recorded contract with a suite, close the three documentation items, then decide how far the listener should reach and add the controls that decision requires. Nothing in the current tree blocks the first step, and the four wire values already recorded are the specification that suite should assert.

# 9. Development Guide

All commands below are PowerShell, and each was run in this checkout with the result stated. On Linux or macOS the three host-specific steps differ and are given in the note at the end.

## System prerequisites

- **Node.js 22** — the delivered, verified runtime here is `v22.24.0`. The code needs nothing newer and declares no `engines` constraint.
- **npm 10.9.9** — ships with the runtime and is used only to read the manifest and run its one script.
- **curl** — `curl.exe` on Windows PowerShell, where bare `curl` is the `Invoke-WebRequest` alias; use `curl.exe` explicitly.

```powershell
node --version    # v22.24.0
npm --version     # 10.9.9
```

## Environment setup and dependencies

There is nothing to install and nothing to configure. The project resolves zero packages, reads no environment variable, and has no `.env` file, no build step, no transpilation and no virtual environment:

```powershell
Set-Location <repository-root>
npm ls --all    # hello_world@1.0.0, then `-- (empty); exit 0
npm run         # one lifecycle script: test = echo "Error: no test specified" && exit 1
```

Do not run `npm install`, `npm ci` or `npm add`: there is nothing to install, and they would rewrite `package-lock.json`, which must stay byte-identical to the committed file.

The only static gate the project has is a syntax check:

```powershell
node --check server.js    # exit 0, no output
```

## Starting the application

The entry point is `node server.js` from the repository root. It binds the literal `127.0.0.1:3000` with no fallback, so only one instance can run per host: probe the port first, and wait with a growing backoff if it is held by something you did not start.

```powershell
# 1. probe: no output means port 3000 is free
Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue

# 2. start, keeping stdout and stderr outside the checkout
$log = "$env:TEMP\hello_world.out.log"
$err = "$env:TEMP\hello_world.err.log"
$p = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> `
     -RedirectStandardOutput $log -RedirectStandardError $err -PassThru -WindowStyle Hidden

# 3. wait for the readiness line rather than sleeping
while (-not ((Test-Path $log) -and ((Get-Content $log -Raw) -match 'Server running at'))) { Start-Sleep -Milliseconds 100 }
Get-Content $log    # Server running at http://127.0.0.1:3000/
```

Readiness is that stdout line — 41 bytes, printed from the `listen` callback only after the socket binds. Wait for it rather than sleeping, or a slow bind turns a healthy server into a false failure. `npm start` also works because npm falls back to `node server.js` when the manifest declares no `start` script, but the manifest itself declares none; use `node server.js` in scripts. `node .` and `require('.')` fail, because `main` names an `index.js` that does not exist.

## Verification steps

```powershell
curl.exe -si http://127.0.0.1:3000/
#HTTP/1.1 200 OK
#Content-Type: text/plain
#Date: <the runtime sets this>
#Connection: keep-alive
#Keep-Alive: timeout=5
#Content-Length: 14
#
#Hello, World!

# the same four values on a second path, with an identical body
curl.exe -sS -D "$env:TEMP\h2.txt" -o "$env:TEMP\b2.bin" http://127.0.0.1:3000/does-not-exist
(Get-Content "$env:TEMP\h2.txt" | Select-String 'HTTP/|Content-Type|Content-Length') -join "`n"
([System.IO.File]::ReadAllBytes("$env:TEMP\b2.bin") | ForEach-Object { $_.ToString('x2') }) -join ''   # 48656c6c6f2c20576f726c64210a
```

The two exercised failure modes, both safe to reproduce while the server is running:

```powershell
# 1. bind conflict: a second instance exits 1 while the first keeps serving
$p2 = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> `
      -RedirectStandardOutput "$env:TEMP\s2.out" -RedirectStandardError "$env:TEMP\s2.err" -PassThru -Wait -WindowStyle Hidden
$p2.ExitCode          # 1
Get-Content "$env:TEMP\s2.err" | Select-Object -First 6   # node:events:497 throw er; // Unhandled 'error' event
                                                          # Error: listen EADDRINUSE: address already in use 127.0.0.1:3000
curl.exe -sS -o NUL -w "%{http_code} %{size_download}" http://127.0.0.1:3000/   # 200 14
```

```powershell
# 2. malformed request head: the parser replies 400, the handler never runs
#    write this to a .js file and run it — PowerShell 5.1 drops the quotes inside `node -e`
$probe = @'
const net = require('net');
const s = net.createConnection({ host: '127.0.0.1', port: 3000 }, () => s.write('GARBAGE REQUEST HEAD\r\n\r\n'));
const c = [];
s.on('data', d => c.push(d));
s.on('end', () => { const b = Buffer.concat(c); console.log(b.length, b.toString('hex')); process.exit(0); });
'@
Set-Content -Path "$env:TEMP\probe.js" -Value $probe -Encoding ASCII
node "$env:TEMP\probe.js"    # 47 485454502f312e3120343030204261642052657175657374...  (400 Bad Request, Connection: close, no body)
```

Tear the process down and confirm the port is free — never stop a process you did not start:

```powershell
$owner = (Get-NetTCPConnection -LocalPort 3000 -State Listen).OwningProcess
if ($owner -eq $p.Id) { Stop-Process -Id $owner -Force }
Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue   # nothing
git status --porcelain                                                            # nothing
```

The two runners the manifest and runtime provide, for reference — neither is a regression signal:

```powershell
npm test        # exit 1: Error: no test specified   (the npm-init placeholder)
node --test     # exit 0: TAP version 13, 1..0, # tests 0, # pass 0, # fail 0
```

## Example usage

A complete check from a cold start, in one pass:

```powershell
$p = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> -PassThru -WindowStyle Hidden
Start-Sleep -Milliseconds 500
curl.exe -si http://127.0.0.1:3000/
Stop-Process -Id $p.Id
```

The server answers every method and every path identically — it never reads the request — so there is no route to exercise beyond the greeting itself. **On Linux or macOS** the equivalents are `ss -ltn 'sport = :3000'` for the probe, `node server.js > "$log" 2>&1 &` followed by `until grep -q 'Server running at' "$log"; do sleep 0.1; done` for the start, and `kill "$(pgrep -f 'node server.js')"` for the teardown; `curl -si` and `node server.js` are identical.

## Troubleshooting

- **`EADDRINUSE` on start, exit 1** — another process holds port 3000. The server has no `'error'` listener, so the conflict surfaces as an unhandled event with a stack trace. Find the owner and wait, or stop the instance you started; do not stop a process that is not yours.
- **The readiness line never appears** — check stderr first: a bind failure prints there and the process exits `1`. If stdout is empty and the process is alive, the bind has not completed; keep polling rather than assuming failure.
- **`npm test` fails** — expected. The script is the npm-init placeholder and always exits `1`; it asserts nothing.
- **`node --test` reports zero tests but exits `0`** — expected. Nothing in the tree matches the runner's discovery patterns.
- **`node .` or `require('.')` throws `MODULE_NOT_FOUND`** — expected. `package.json:5` names `index.js`, which does not exist; start with `node server.js`.
- **`node -e "…"` fails with `SyntaxError: missing ) after argument list`** — PowerShell 5.1 strips the inner double quotes. Write the script to a `.js` file and run that file.
- **Port 3000 stays bound after a run** — the previous instance is still alive. Confirm with the probe above, stop the instance you started, and check that `git status` is clean before leaving the checkout.

# 10. Appendices

## Appendix A — Command Reference

| Command | Purpose | Expected result |
|---|---|---|
| `node --version` | Confirm the runtime | `v22.24.0` |
| `npm --version` | Confirm the package manager | `10.9.9` |
| `npm ls --all` | Confirm the dependency tree | `hello_world@1.0.0` with `(empty)`, exit `0` |
| `npm run` | List declared scripts | one script: `test` = `echo "Error: no test specified" && exit 1` |
| `node --check server.js` | Syntax gate | exit `0`, no output |
| `node server.js` | Start the server | prints `Server running at http://127.0.0.1:3000/` |
| `Get-NetTCPConnection -LocalPort 3000 -State Listen` | Probe the port | no output when free; the owning pid when bound |
| `npm start` | Start via npm's implicit default | runs `node server.js`; no `start` script is declared in the manifest |
| `curl.exe -si http://127.0.0.1:3000/` | Response check | `200` / `text/plain` / `Content-Length: 14` / `Hello, World!` |
| `npm test` | Declared test command | exit `1`, `Error: no test specified` |
| `node --test` | Runtime test discovery | exit `0`, `1..0`, `# tests 0` |
| `node .` | Manifest entry point | exit `1`, `Cannot find module '<root>\index.js'` |

## Appendix B — Port Reference

| Port | Binding | Protocol | Notes |
|---|---|---|---|
| 3000 | literal `127.0.0.1`, hard-coded at `server.js:3-4` | HTTP/1.1, plain text | No configuration, no fallback, no `reusePort`. One instance per host; a second bind exits `1`. Probe before binding and release before the run ends |

## Appendix C — Key File Locations

| Path | Role |
|---|---|
| `server.js` | The entire application: 14 lines, one handler, one listener |
| `package.json` | Manifest: name, version, `main` (absent `index.js`), one placeholder script, no dependency or `engines` block |
| `package-lock.json` | Lockfile, `lockfileVersion` 3, root entry only, zero resolved packages |
| `QA_REPORT.md` | The delivered record: 39 lines, three areas, one value table |
| `.blitzyignore.txt`, `test.blitzyignore.txt`, `test1.blitzyignore.txt` | Zero-byte ignore lists; the two `test`-named files are not test artifacts |
| `blitzy/documentation/` | The technical specification and the project status document that accompany the branch |

## Appendix D — Technology Versions

| Component | Version | Source of the value |
|---|---|---|
| Node.js | `v22.24.0` | `node --version` |
| npm | `10.9.9` | `npm --version` |
| curl | `8.21.0` | `curl.exe --version` |
| Runtime HTTP module | built-in `http`, no version of its own | `server.js:1` |
| Third-party packages | none declared, none resolved | `package.json`, `package-lock.json`, `npm ls --all` |
| Module format | CommonJS, no build or transpile step | `server.js:1` |

## Appendix E — Environment Variable Reference

None. `server.js` reads no `process.env` value, the manifest declares no `config` block, and no `.env` file exists in the tree. The bind address and port are literals at `server.js:3-4`, so no environment variable can change them. No secret, token or credential participates in any part of the application or of the checks that verify it.

## Appendix F — Developer Tools Guide

| Tool | Present on this host? | Use |
|---|---|---|
| `node`, `npm` | yes | start, syntax check, runner discovery, script listing |
| `curl.exe` | yes | response and header capture |
| `Get-NetTCPConnection` | yes | port probe, listener and owning-pid check |
| Node `net` socket script | yes | sending a malformed request head |
| `[System.IO.File]::ReadAllBytes` / hex formatting | yes | byte-level inspection of response bodies |
| `git status`, `git diff` | yes | confirming the tree is unmodified after a run |
| Linter, formatter, type checker | no | `node --check` is the only static gate |
| Markdown renderer | no | verify the document by line and byte counts instead |

## Appendix G — Glossary

| Term | Meaning here |
|---|---|
| Readiness line | The stdout line `Server running at http://127.0.0.1:3000/`, printed from the `listen` callback only after the socket binds |
| npm-init placeholder | The script npm writes into a fresh manifest: `echo "Error: no test specified" && exit 1` |
| Path independence | The property that any request path returns the same status, headers and body, because the handler never reads the request |
| `EADDRINUSE` | The error a second bind raises when the port is already held; unhandled here, so the process exits `1` |
| Unhandled `'error'` event | A server-level error with no listener, which the runtime turns into a thrown exception and a non-zero exit |
| `clientError` | The server event emitted for a request the HTTP parser rejects; with no listener, the runtime sends a bare `400 Bad Request` and closes the connection |
| Unmeasured coverage | No coverage figure exists because nothing was ever instrumented over `server.js` and no coverage tool is installed |
