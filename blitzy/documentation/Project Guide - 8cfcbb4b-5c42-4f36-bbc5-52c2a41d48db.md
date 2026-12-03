# 1. Executive Summary

## 1.1 Project Overview

`hello_world` is a 14-line Node.js HTTP server that answers every request on `127.0.0.1:3000` with a fixed greeting. This project delivers the record of what that service actually does: a one-page QA report covering the delivered test surface, the exact bytes a live request returns, and the failure paths nobody has exercised. It is written for the engineer who must trust the server without reading its source. No application code changed: the delivery adds one document, `QA_REPORT.md`, beside six untouched files, so its value is a verified, quotable statement of current behaviour.

## 1.2 Completion Status

86% of the scoped work is complete: 12 of 14 hours. The deliverable is the only changed path in the repository, and every value it states was reproduced against the running process. The 2 remaining hours are the four closing items in 1.4 and 2.2.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 86% Complete
    "Completed Work (12h)" : 12
    "Remaining Work (2h)" : 2
```

| Metric | Hours |
|---|---|
| Total Hours | 14.0 |
| Completed Hours (Baseline: Human with agentic-assist) | 12.0 |
| Remaining Hours | 2.0 |
| Completion | 86% |

## 1.3 Key Accomplishments

- The delivered test surface is recorded as it behaves: a placeholder script that always exits `1`, a runner that discovers nothing, coverage stated as unmeasured (`QA_REPORT.md:5-10`).
- The live response is captured to the byte — `HTTP/1.1 200 OK`, `text/plain`, `Content-Length: 14`, body `Hello, World!\n` — and reproduced on a second path, proving the path cannot change it (`QA_REPORT.md:16-24`).
- Both exercisable failure modes are recorded with the exit code and reply they produced, and five further paths are named untested with the reason each was not provoked (`QA_REPORT.md:28-36`).
- The six files the report describes are byte-identical to commit `8bb4eb6`; the report is the only path added.
- The deliverable holds its one-page cap: 36 lines, 13 one-line bullets, no severity model, no finding identifiers, no remediation register, no coverage percentage.

## 1.4 Critical Unresolved Issues

Four open items remain — 4 of the 17 requirements the work was scoped to. None blocks release of the deliverable; each needs a human decision or a small edit.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| The manifest's absent `dependencies`, `devDependencies` and `engines` declarations are not restated in the coverage area (`QA_REPORT.md:7`) | A reader must open `package.json` to see them; the statement itself stays accurate | Document owner | 0.5h |
| The `npm create` instruction is unexecuted and nothing in the repository records why | A later reader could reinstate it and rewrite `package.json` and `package-lock.json`, breaking the byte-identical tree | Repository owner | 0.5h |
| Two error-path rows describe paths this process can barely reach (`EACCES` on an unprivileged loopback port; client disconnect against a synchronously answering handler) | The untested-path list slightly overstates the failure surface | Document owner | 0.5h |
| The governing plan still names "a capital `W`" among the differences from the prompt's wording, which the delivered bytes do not show | Plan and report disagree; the report is the accurate one | Plan owner | 0.5h |

## 1.5 Access Issues

No access issues identified. The service binds loopback only, resolves no packages, reads no environment variable and needs no credential, external service or deployment target; every check ran against the local process.

## 1.6 Recommended Next Steps

1. [High] Treat the recorded values in `QA_REPORT.md` as the contract for `server.js` until a suite enforces them.
2. [Medium] Add the clause at `QA_REPORT.md:7` naming the absent dependency and `engines` declarations.
3. [Medium] Record the `npm create` disposition where the repository is read.
4. [Low] Reword the two doubtful-reachability bullets at `QA_REPORT.md:33-34`.
5. [Low] Align the plan's wording on the "capital `W`" item with `server.js:9`.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Test-surface assessment and its report area (R1) | 2.0 | Manifest, tree and runner inspection, then the four bullets at `QA_REPORT.md:5-10` recording the placeholder script, the absent test infrastructure, both runner results and the unmeasured coverage. The 0.5h balance for the not-restated declarations is carried in 2.2. |
| Response-contract verification and wording reconciliation (R2) | 3.0 | Live run of the delivered server, readiness-gated, with two requests captured for status line, `Content-Type`, `Content-Length` and exact body bytes, plus the punctuation reconciliation at `QA_REPORT.md:24`. |
| Error-path inventory with two exercised checks (R3) | 3.0 | Enumeration of every reachable failure from `server.js:1-14`, the bound-port and malformed-head checks, and the seven-row inventory with five untested paths at `QA_REPORT.md:28-36`. |
| Report shape, caps and one-line scope note | 1.5 | One-page discipline, three areas, 13 one-line bullets, one inline appearance per command, no severity model, no finding identifiers, no remediation register, no appendix, and the scope note naming commit `8bb4eb6`, Node `v22.23.5` and the no-modification fact. |
| Tree preservation, single runtime, request cap and teardown | 1.5 | Byte-identity of the six pre-existing files, dependency-free start, one runtime version recorded, exactly two HTTP requests, evidence kept outside the checkout, and port 3000 released after the run. |
| User-rule disposition | 1.0 | Reading both rules to the end and settling the `npm create` clause against the no-modification requirement without executing it. |
| **Total** | **12.0** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Restate the manifest's absent dependency and `engines` declarations in the coverage area (`QA_REPORT.md:7`) — R1 remainder | 0.5 | Medium |
| Record the `npm create` disposition inside the repository so the scaffold command is not reinstated | 0.5 | Medium |
| Reconcile the two doubtful-reachability error-path rows (`QA_REPORT.md:33-34`) | 0.5 | Low |
| Align the plan's wording on the "capital `W`" item with the delivered bytes (`server.js:9`) | 0.5 | Low |
| **Total** | **2.0** | |

Completed 12.0h plus remaining 2.0h gives the 14.0h total in 1.2 and the 86% completion figure. No hours are counted for the operator-level improvements in Section 6 — an automated suite, a configurable bind address, client-error logging, a signal handler and a CI gate — because each lies outside the scope this delivery was agreed against, which forbids adding tests, dependencies or changes to `server.js`.

# 3. Test Results

The project ships no test suite, so the results below are the two commands the manifest and runtime provide, the single static gate the tree supports, and the acceptance checks run against the live process on Node `v22.23.5`. Totals are what those runs produced.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Delivered suite — `npm test` | npm 11.21.3, npm-init placeholder | 0 tests (1 command) | 0 | 1 command, by design | Unmeasured — no coverage tool exists | The manifest's only wired command cannot assert behaviour, so its red result says nothing about `server.js` |
| Runtime test runner — `node --test` | `node:test` / TAP, Node `v22.23.5` | 0 discovered | 0 | 0 | Unmeasured — nothing is instrumented | A green runner result and an absent suite are the same signal in this tree |
| Static parse gate — `node --check server.js` | Node's own parser | 1 file | 1 | 0 | Not applicable | `server.js` parses clean; this is the only static gate the project has |
| HTTP response contract | `curl` plus raw TCP | 2 requests | 2 | 0 | Unmeasured — nothing is instrumented | Every path returns `200` / `text/plain` / `Content-Length: 14` / `Hello, World!\n`, byte-identical for a root and a non-root path |
| Error-path checks | Raw TCP plus a second process | 2 checks | 2 | 0 | Unmeasured — nothing is instrumented | A bound port fails a second instance with exit `1` while the first keeps serving; a malformed head draws the parser's `400 Bad Request` with `Connection: close` and no body |
| Lifecycle and teardown | Node `net` probe plus `/proc/net/tcp` | 1 cycle | 1 | 0 | Unmeasured — nothing is instrumented | The readiness line prints only after the socket binds, and teardown releases port 3000 for the next run |

**Not Covered**

- **The five named error paths** — `SIGINT`/`SIGTERM` handling, `EACCES` on bind, client disconnect mid-request, oversized request headers (`431`) and `MODULE_NOT_FOUND` for the absent `index.js` — were never provoked by any test or run. A human should exercise signal handling and the permission-denied bind before relying on either.
- **Coverage of `server.js`** is unmeasured: no coverage tool is configured, nothing was ever instrumented over the module, and installing one is outside this delivery. No percentage can be stated — not `0%` and not any other figure.
- **Rendering of `QA_REPORT.md`** was never exercised, because the project contains no Markdown renderer; the page cap and structure were verified by line and character counts (36 lines, 2845 bytes, three areas, 13 bullets) rather than by rendering.
- **Behaviour under any Node version other than `v22.23.5`**, and under concurrent or sustained traffic, was not exercised; only sequential single requests were made.

# 4. Runtime Validation & UI Verification

Every flow below was driven against the delivered process as it stands in the checkout, started with `node server.js` and stopped afterwards.

- ✅ **Start-up** — the process prints `Server running at http://127.0.0.1:3000/` only after the socket binds, and stderr stays at zero bytes throughout a normal run.
- ✅ **Response contract** — `GET /` returns `HTTP/1.1 200 OK`, `Content-Type: text/plain`, `Content-Length: 14` and a 14-byte body `Hello, World!\n`, verified byte for byte.
- ✅ **Path independence** — `GET /a-non-root-path` returns the same status, type and length with a body identical to the root response.
- ✅ **Dependency-free start** — `npm ls --all` reports an empty tree and no `node_modules` exists; nothing is installed before the server runs.
- ✅ **Bind conflict** — a second instance against the bound port exits `1` on an unhandled `'error'` event naming `EADDRINUSE`, while the first instance keeps answering `200`.
- ✅ **Malformed request head** — `GET / HTTP/9.9` draws a 47-byte `HTTP/1.1 400 Bad Request` with `Connection: close` and no body; the handler never runs and the process survives to answer the next valid request.
- ✅ **Teardown and port release** — termination ends the process, and a re-probe of port 3000 succeeds immediately afterwards.
- ⚠ **Graceful shutdown** — never exercised: `server.js` has no signal handler and no `server.close()`, so behaviour beyond process death on `SIGTERM` is unverified.
- ⚠ **Concurrency** — never exercised: no load, parallel-client or sustained-traffic run was made, and the hard-coded port allows only one instance per host.

**Never exercised at runtime:** the five error paths listed in Section 3, any UI (the project contains no HTML, CSS, template or asset file, and the only output is `text/plain`), and any external integration (there is no datastore driver, outbound client, queue or third-party API anywhere in the tree). The server writes nothing — no file, log sink or record beyond its one startup line.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | Benchmark | Status | Progress |
|---|---|---|---|
| Test-surface record (`QA_REPORT.md:5-10`) | Accurate statement of the delivered test tooling | ⚠ Partial — the manifest's absent dependency and `engines` declarations are not restated | 80% |
| Response confirmation and path independence (`QA_REPORT.md:16-23`) | Recorded wire values match the running process, on more than one path | ✅ Pass | 100% |
| Wording reconciliation (`QA_REPORT.md:24`) | Bytes quoted as observed, real differences named, quote never smoothed | ✅ Pass | 100% |
| Error-path inventory and no-handler statement (`QA_REPORT.md:28-36`) | Two paths exercised, remainder named untested, absence of handlers stated once | ✅ Pass | 100% |
| Report shape and caps | One page, three areas, 13 one-line bullets, no severity model, no finding identifiers, no remediation register, no coverage percentage | ✅ Pass | 100% |
| Single-file scope and tree preservation | One added path; six pre-existing files byte-identical to `8bb4eb6` | ✅ Pass | 100% |
| Single runtime and evidence location | One Node version recorded and used; nothing written inside the checkout | ✅ Pass | 100% |
| User Rule 1 — `npm create` | No scaffolding executed and no scaffold residue in the tree | ⚠ Overridden, sanctioned — the rule's literal intent is undelivered by design | 100% |
| User Rule 2 — empty body | No requirement arises | ✅ Pass (vacuous) | 100% |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| Agent Action Plan §0.6.1(a): the coverage area establishes the manifest's declared facts, including that no `dependencies`, `devDependencies` or `engines` field is declared | `QA_REPORT.md:7` states that one script is declared (the placeholder, cited to `package.json:7`) and that no test file, directory, runner, assertion library or coverage tool exists — but does not restate the three absent declarations | Not carried into the report when the coverage area was written; the facts are true of `package.json:1-11` and simply left unstated | None to accuracy; a reader must open the manifest to see the absent dependency surface | Add one clause naming the three absent declarations (0.5h) |
| AAP §0.1.1, §0.3.3 and §0.6.2: the wording reconciliation names "a capital `W`" among the differences from the prompt's "Hello World" | `QA_REPORT.md:24` names the comma after `Hello`, the exclamation mark after `World` and the trailing newline, and states that the capital `W` matches the prompt | The plan's item is false against `server.js:9`: the prompt wording and the delivered string both capitalise the `W`. The plan's controlling requirement — record the bytes as observed and never smooth the quote — cannot be satisfied by the literal list | The report is accurate and internally consistent; the frozen plan text is inconsistent with the code and with the report | Revise the plan's three references to the item (0.5h); no code or report change needed |
| User Rule 1 "New-rules Attach-01-dec", whose entire body is the scaffolding command `npm create` | Not executed. No skeleton, no new directory, no manifest rewrite and no lockfile regeneration: the tree holds the same seven paths | **Sanctioned** — the human instruction not to modify any file or add a dependency, carried at AAP §0.1.3, and AAP §0.3.2 and §0.9 outrank the rules; the rule body names no target or constraint that survives that prohibition | Any genuine scaffolding intent is undelivered; in exchange the six-file tree stays byte-identical and the lockfile is untouched | Confirm no scaffolding was wanted and record the disposition inside the repository (0.5h) |
| AAP §0.6.3 fixes a seven-row error-path inventory, two of whose rows describe paths of doubtful reachability: `EACCES` on a port above 1024, and client disconnect against a handler that answers synchronously | `QA_REPORT.md:33-34` name both as untested, exactly as the plan fixes the list | The plan fixes the seven rows as the report's third area, so reproducing them was mandatory | The untested-path list slightly overstates the server's failure surface, which a reader may over-read | Reword the two bullets to describe the paths as unlikely rather than merely untested (0.5h) |

**Rule 2 "New-rules-refineAAP"** has an empty body: it imposes no requirement and is satisfied vacuously, so it produces no divergence. Beyond the four rows above, every other clause of the plan holds as written — one new file at the repository root, the other six files reference-only, exactly two HTTP requests, exactly two representative error checks, one runtime, no severity model or finding identifiers or remediation register, no command catalogue or output appendix, no fixed template, and one page.

**The unstated manifest declarations.** `QA_REPORT.md:7` tells the reader that `package.json` declares one script and that no test infrastructure exists, but it stops short of the absent `dependencies`, `devDependencies` and `engines` declarations that `package.json:1-11` shows and that the plan's coverage clause enumerates. Nothing stated is wrong — the tree holds `"scripts": {"test": ...}` and no dependency block of any kind — but the absent declarations are exactly what makes "no assertion or coverage tool can exist without an install the user forbade" checkable from the report alone. The fix is a single clause on that line; it changes no value and no other sentence. Decide whether the coverage area should carry that evidence inline or leave it to the manifest.

**The capitalisation that is not a difference.** `server.js:9` sends `Hello, World!\n`; the prompt wording the report reconciles against is "Hello World". A byte comparison yields exactly three insertions — a comma after `Hello`, an exclamation mark after `World`, and the trailing newline — with the capital `W` present in both strings. `QA_REPORT.md:24` states precisely that, while the plan still lists the capitalisation among the differences. Reproducing the plan's literal list would have asserted a difference that does not exist and contradicted the same sentence's "only in punctuation and formatting" frame. The report is correct as delivered; the plan text is what needs the edit, and no reviewer should "fix" the report back toward it.

**The scaffolding instruction.** User Rule 1's entire body is `npm create`. Executing it would generate a project skeleton and rewrite `package.json` and `package-lock.json` — the two files the human explicitly forbade touching and the two whose byte-identity this delivery is built to preserve, along with `server.js` and the three ignore lists. Under the stated precedence the human instruction outranks the rule, so the rule was not executed and nothing in the tree records why. That last point is the residual risk: a reader who finds the rule has nothing beside it saying it was settled, and could reinstate the command. Record the disposition where the repository is read, and confirm that no scaffolding was intended.

**Error paths the process can barely reach.** Two of the five untested rows are `EACCES` on bind and client disconnect mid-request. Port 3000 sits above 1024, so an unprivileged bind does not raise `EACCES` here, and the handler answers from a literal without ever awaiting the peer, so a mid-request disconnect has almost no window to matter. They are named as untested, which is truthful, but the list reads as a fuller picture of the server's failure surface than the code supports. Either reword the two bullets to say these paths are unlikely rather than merely unexercised, or replace them with paths the process can actually reach — an accept-time descriptor exhaustion, for instance. Neither change touches the two exercised rows.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| No automated regression protection: the single behaviour is asserted by nothing, `npm test` is permanently red and `node --test` permanently green, so neither signal can detect a change | Technical | High | High | Add a `node:test` suite that spawns the server and asserts the four wire values plus the two error paths; until then treat `QA_REPORT.md`'s recorded values as the contract | Open |
| Recorded values drift silently: nothing links the report's four values, exit codes or `400` reply to the code that produces them | Technical | High | Medium | Re-run the recorded checks whenever `server.js` changes, or land the suite above | Open |
| Hard-coded host-global port: the literal `127.0.0.1:3000` at `server.js:3-4` has no configuration, fallback or retry, so a second instance exits `1` and any concurrent run on a shared host fails | Technical / Operational | Medium | High on a shared host | Probe before binding and retry with backoff, hold the port only for the check window; longer term make host and port configurable | Accepted |
| No graceful shutdown: no signal handler and no `server.close()`, so termination drops in-flight requests | Operational | Medium | Medium | Register a `SIGTERM`/`SIGINT` handler that calls `server.close()` with a timeout before exit | Open |
| Client-triggered `400` responses leave no trace: the parser replies with `Connection: close` while the process writes nothing to stdout or stderr | Operational | Medium | Medium | Add a `clientError` listener that logs the remote address and error code | Open |
| Loopback-only bind is the sole access control: there is no authentication, no TLS, no rate limiting and no body or header limit beyond the runtime defaults | Security | High if the bind widens | Low | Keep the literal loopback bind; add authentication and TLS before any change to `0.0.0.0` | Accepted |
| Dead manifest entry point: `main` names `index.js`, which does not exist, so `node .` and `require('.')` fail with `MODULE_NOT_FOUND`; `npm start` happens to work only through npm's implicit default to `node server.js` | Integration | Low | Medium | Correct `main`, or declare an explicit `start` script, if any tool ever consumes the manifest | Open |
| No CI pipeline or static analysis beyond `node --check`: no linter, formatter, type checker, coverage tool or workflow exists | Integration | Low | High | Gate changes on `node --check server.js` plus the suite above in a minimal workflow | Open |

The two Accepted rows describe deliberate properties of the delivered code, not oversights: the fixed port and the loopback bind are what the QA record documents, and changing either would invalidate it. The Open rows are all consequences of a single fact — the project has no suite — and the first mitigation in the table resolves most of them.

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (12h)" : 12
    "Remaining Work (2h)" : 2
```

The scoped work resolves to 12.0 completed hours and 2.0 remaining hours out of 14.0, which is the 86% reported in 1.2 and the same 2.0h itemised in 2.2.

**Requirement status across the 17 scoped requirements**

| Status | Count | Requirements |
|---|---|---|
| Completed | 16 | Response confirmation, path independence, wording reconciliation, error-path inventory, one-page scope, tree preservation, single runtime, request cap, error-check cap, no audit apparatus, one appearance per command, no fixed template, scope note, evidence location, readiness and teardown, Rule 1 (sanctioned override), Rule 2 (vacuous) |
| Partially completed | 1 | Test-surface record — the manifest's absent dependency and `engines` declarations are not restated |
| Not started | 0 | — |

**Remaining work by priority**

| Priority | Hours | Items |
|---|---|---|
| High | 0.0 | — |
| Medium | 1.0 | Restate the absent manifest declarations; record the `npm create` disposition |
| Low | 1.0 | Reword the two doubtful-reachability bullets; align the plan's "capital `W`" wording |

No remaining work item is High priority: every capability the delivery promised is present and reproduced, and the four open items are accuracy refinements a reader can act on without blocking use of the report. The High-tagged action in 1.6 is an operating practice — re-check the recorded values whenever the module changes — not a work item, and it carries no hours.

# 8. Summary & Recommendations

This delivery produced one document and left the codebase otherwise untouched. `QA_REPORT.md` is 36 lines long, carries three areas, and states three things a reader can act on: the project has no test suite at all, the server answers every path with a fixed 14-byte greeting, and seven failure paths exist of which two were exercised and five were not. Every value in it was reproduced against the running process: `HTTP/1.1 200 OK`, `text/plain`, `Content-Length: 14` and `Hello, World!\n` on both a root and a non-root path, the parser's `400 Bad Request` with `Connection: close` for a malformed head, and exit `1` with an unhandled `EADDRINUSE` when a second instance meets the bound port. The six files the report describes are byte-identical to commit `8bb4eb6`, and the report is the only path added to the tree.

The work is 86% complete: 12 of 14 hours. What remains is not missing functionality but four small closings — one clause at `QA_REPORT.md:7` naming the manifest's absent dependency and `engines` declarations, a note inside the repository recording why the `npm create` instruction was not executed, a reword of the two error-path bullets that describe paths this process can barely reach, and an alignment of the plan's wording on a capitalisation difference the bytes do not show. Each is half an hour and none changes a value the report records. No requirement was left unstarted, and the two rules the project was given are either settled by a higher instruction or empty.

Two metrics say most about the delivered state. First, the two runner commands the project offers are uninformative in opposite directions — `npm test` exits `1` unconditionally and `node --test` exits `0` having discovered nothing — so neither can report a regression in the greeting, the header, the status or the bind address. Second, every value the report states is empirical: it was measured on a live process and is true of the code as committed, which is why the six reference files being byte-identical to `8bb4eb6` matters as much as the values themselves. The success measures follow from those two facts: three areas present, four wire values and both exercised error paths reproduced, the page and shape caps held, and the reference files unmodified — all four hold.

Production readiness separates into two answers. As a documentation deliverable this work is ready to hand over: accurate, internally consistent and inside every cap it was given. As a service, `hello_world` is a loopback-only demonstration — no authentication, no TLS, no rate limiting, no graceful shutdown, no operator-visible logging of rejected traffic, and a bind address hard-coded to a single host and port. Before it serves anything beyond a local check, add the suite that pins its behaviour, a `clientError` log, a signal handler that closes the listener, and authentication with TLS in front of any widening of the bind. Those are operator improvements outside the scope of this delivery; they appear in Section 6 with that caveat and are not counted in the remaining hours.

# 9. Development Guide

## System prerequisites

- **Node.js 22** — the delivered, verified runtime is `v22.23.5`; no other version was exercised.
- **npm 11.21.3** — ships with the runtime and is only used to read the manifest.
- **curl** for the HTTP checks. No compiler, database, container runtime, message queue or service account is required.

Confirm both tools before anything else:

```bash
node --version    # v22.23.5
npm --version     # 11.21.3
```

## Environment setup and dependencies

There is nothing to install and nothing to configure. The project resolves zero packages, reads no environment variable and has no `.env` file, no build step and no transpilation:

```bash
cd <repository-root>
npm ls --all      # hello_world@1.0.0, then `-- (empty); exit 0
npm run           # lists exactly one script: test = echo "Error: no test specified" && exit 1
```

Do not run `npm install`, `npm ci` or `npm add`. They have nothing to install and would rewrite `package-lock.json`, which must stay byte-identical to the committed file.

The only static gate the project has is a syntax check:

```bash
node --check server.js    # exit 0, no output
```

## Starting the application

The entry point is `node server.js` from the repository root. It binds the literal `127.0.0.1:3000` with no fallback, so only one instance can run per host: probe the port first, and retry with backoff if it is taken. Keep the server's log outside the checkout so the working tree stays clean.

```bash
node -e 'const s=require("net").createServer();s.once("error",()=>process.exit(1));s.once("listening",()=>s.close(()=>process.exit(0)));s.listen(3000,"127.0.0.1")'
#exit 0 means the port is free, exit 1 means it is occupied

LOG="$HOME/hello_world-server.log"
node server.js > "$LOG" 2>&1 &
until grep -q 'Server running at' "$LOG"; do sleep 0.1; done
cat "$LOG"
#Server running at http://127.0.0.1:3000/
```

Readiness is that stdout line, printed only after the socket binds. Wait for it rather than sleeping, or a slow bind turns a healthy server into a false failure. `npm start` also works because npm falls back to `node server.js` when the manifest declares no `start` script, but the manifest itself declares none — use `node server.js` in scripts. `node .` and `require('.')` fail, because `main` names an `index.js` that does not exist.

## Verification steps

```bash
curl -sS -D- http://127.0.0.1:3000/
#HTTP/1.1 200 OK
#Content-Type: text/plain
#Content-Length: 14
#Hello, World!

curl -sS -D- http://127.0.0.1:3000/a-non-root-path
#identical status, type and length, and a byte-identical body

cmp <(curl -sS http://127.0.0.1:3000/) <(curl -sS http://127.0.0.1:3000/anything) && echo 'path-independent'
```

The two exercised failure modes, both safe to reproduce while the server is running:

```bash
#1. bind conflict: a second instance exits 1 while the first keeps serving
timeout 10 node server.js; echo "exit=$?"      # exit=1, stderr: Unhandled 'error' event / EADDRINUSE
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:3000/   # 200

#2. malformed request head: the parser replies 400, the handler never runs
exec 3<>/dev/tcp/127.0.0.1/3000; printf 'GET / HTTP/9.9\r\nHost: x\r\n\r\n' >&3; timeout 5 cat <&3; exec 3<&-
#HTTP/1.1 400 Bad Request
#Connection: close
```

Tear the process down and confirm the port is free — never signal a process you did not start:

```bash
kill %1; wait %1; echo "exit=$?"     # exit=143, there is no signal handler
node -e 'const s=require("net").createServer();s.once("error",()=>process.exit(1));s.once("listening",()=>s.close(()=>process.exit(0)));s.listen(3000,"127.0.0.1")'   # exit 0, port free again
```

The two commands the manifest and runtime provide, for reference — neither is a regression signal:

```bash
npm test          # exit 1: Error: no test specified   (the npm-init placeholder)
node --test       # exit 0: 1..0, # tests 0, # pass 0, # fail 0   (no tests discovered)
```

## Example usage

A complete check from a cold start, in one pass:

```bash
node server.js & sleep 0.3
curl -sS -D- http://127.0.0.1:3000/ | head -6
kill %1
```

The server answers every method and every path identically — it never reads the request — so there is no route to exercise beyond the greeting itself.

## Troubleshooting

- **`EADDRINUSE` on start, exit 1** — another process holds port 3000. The server has no `'error'` listener, so the conflict surfaces as an unhandled event with a stack trace. Find the owner, or wait, then retry; do not kill a process you did not start.
- **The readiness line never appears** — check stderr first: a bind failure prints there and the process exits `1`. If stdout is empty and the process is alive, the bind has not completed; keep polling rather than assuming failure.
- **`npm test` fails** — expected. The script is the npm-init placeholder and always exits `1`; it asserts nothing.
- **`node --test` reports zero tests but exits 0** — expected. Nothing in the tree matches the runner's discovery patterns.
- **`node .` or `require('.')` throws `MODULE_NOT_FOUND`** — expected. `package.json:5` names `index.js`, which does not exist; start with `node server.js`.
- **Port 3000 stays bound after a run** — the previous instance is still alive. Confirm with the probe above, stop the instance you started, and check `git status` is clean before leaving the checkout.

# 10. Appendices

## Appendix A — Command Reference

| Command | Purpose | Expected result |
|---|---|---|
| `node --version` | Confirm the runtime | `v22.23.5` |
| `npm --version` | Confirm the package manager | `11.21.3` |
| `npm ls --all` | Confirm the dependency tree | `hello_world@1.0.0` with `(empty)`, exit `0` |
| `npm run` | List declared scripts | one script: `test` = `echo "Error: no test specified" && exit 1` |
| `node --check server.js` | Syntax gate | exit `0`, no output |
| `node server.js` | Start the server | prints `Server running at http://127.0.0.1:3000/` |
| `npm start` | Start via npm's implicit default | runs `node server.js`; no `start` script is declared in the manifest |
| `curl -sS -D- http://127.0.0.1:3000/` | Response check | `200` / `text/plain` / `Content-Length: 14` / `Hello, World!` |
| `npm test` | Declared test command | exit `1`, `Error: no test specified` |
| `node --test` | Runtime test discovery | exit `0`, `1..0`, `# tests 0` |
| `node .` | Manifest entry point | exit `1`, `Cannot find module '<root>/index.js'` |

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
| `QA_REPORT.md` | The delivered record: 36 lines, three areas |
| `.blitzyignore.txt`, `test.blitzyignore.txt`, `test1.blitzyignore.txt` | Zero-byte ignore lists; the two `test`-named files are not test artifacts |

## Appendix D — Technology Versions

| Component | Version | Source of the value |
|---|---|---|
| Node.js | `v22.23.5` | `node --version` |
| npm | `11.21.3` | `npm --version` |
| Runtime HTTP module | built-in `http`, no version of its own | `server.js:1` |
| Third-party packages | none declared, none resolved | `package.json`, `package-lock.json`, `npm ls --all` |
| Module format | CommonJS, no build or transpile step | `server.js:1` |

## Appendix E — Environment Variable Reference

None. `server.js` reads no `process.env` value, the manifest declares no `config` block, and no `.env` file exists in the tree. The bind address and port are literals at `server.js:3-4`, so no environment variable can change them. No secret, token or credential participates in any part of the application or of the checks that verify it.

## Appendix F — Developer Tools Guide

| Tool | Present on this host? | Use |
|---|---|---|
| `node`, `npm` | yes | start, syntax check, runner discovery |
| `curl` | yes | response and header capture |
| bash `/dev/tcp` | yes | sending a malformed request head when `nc` is unavailable |
| `od` | yes | byte-level inspection of response bodies |
| `/proc/net/tcp` | yes | confirming the listener is loopback-only |
| Node `net` probe | yes (inline `node -e`) | testing whether port 3000 is free |
| `ss`, `lsof`, `netstat`, `nc`, `xxd` | no | substitute the rows above |
| Markdown renderer | no | verify the report by line and character counts instead |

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
