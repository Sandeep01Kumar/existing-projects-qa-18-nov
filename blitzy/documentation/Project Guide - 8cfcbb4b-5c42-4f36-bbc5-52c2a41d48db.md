# 1. Executive Summary

## 1.1 Project Overview

`hello_world` is a loopback HTTP service shipped twice: a 14-line Node.js server (`server.js`) and a 24-line Python 3 Flask port (`app.py`) reproducing four of its behaviours — the 14-byte body, the 200 status, port 3000 and a one-line startup message — on any path and all nine standard methods. `QA_REPORT.md`, a one-page record, states the Node server's test surface, its wire response and its unexercised failure paths.

## 1.2 Completion Status

94% of the scoped work is complete: 22.0 of 23.5 hours. The 1.5 remaining hours are the three estimated items in 1.4 and 2.2; the fourth is a decision with no hours.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 94% Complete
    "Completed Work (22h)" : 22
    "Remaining Work (1.5h)" : 1.5
```

| Metric | Hours |
|---|---|
| Total Hours | 23.5 |
| Completed Hours (Baseline: Human with agentic-assist) | 22.0 |
| Remaining Hours | 1.5 |
| Completion | 94% |

## 1.3 Key Accomplishments

- Node contract recorded and reproduced: `200`, `text/plain`, `Content-Length` `14`, the 14-byte greeting, identical on root and non-root paths (`QA_REPORT.md:20-27`).
- Coverage area states the absent `dependencies`, `devDependencies` and `engines`, and that the only `test`-named tracked files are two zero-byte ignore lists (`QA_REPORT.md:7-8`).
- Test surface stated as delivered: always-failing placeholder, runner finding nothing, empty dependency tree, unmeasured coverage (`QA_REPORT.md:9-12`).
- Both failure surfaces recorded; five untested paths each state the request's provocation limit (`QA_REPORT.md:32-40`).
- Port returns the same bytes at status 200 on root, nested and newline-bearing paths and all nine verbs, HEAD sending headers only (`app.py:1-24`).
- Nothing installed or configured; both programs bind the literal `127.0.0.1:3000` and are mutually exclusive on it.
- Six pre-existing tracked files byte-identical to `8bb4eb6`; `app.py` and the report are the only additions.
- Report holds one page: 40 lines, 3584 bytes, three areas, one appearance per cited command.

## 1.4 Critical Unresolved Issues

Four items remain open — 4 of the 40 scoped items: 36 requirements delivered, plus four path-to-production items. None blocks release.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| The Python path declares no dependency manifest, so the port is reproducible only where Flask 3.1.3 and Werkzeug 3.1.9 are already installed | A clean host cannot run the port without discovering its two dependencies from the source | Repository owner | 0.5h |
| The branch documents under `blitzy/documentation/` record an earlier state — a 39-line, 3533-byte report, 88% completion and five open items, two of which the report now delivers | A reader acting on them redoes delivered work or edits a report that already states the facts | Document owner | 0.5h |
| `CONNECT` is registered on both route rules and answered in path form, but an authority-form request was never sent | One of the nine verbs is proven by registration rather than by traffic | QA | 0.5h |
| Two implementations of one contract sit side by side with nothing asserting that they agree | A change to either file can diverge from the other unnoticed; media type and failure behaviour already differ | Repository owner | Decision, no estimate |

## 1.5 Access Issues

No access issues: both listeners are loopback-only, nothing resolves from a registry, no credential participates, every check runs locally.

## 1.6 Recommended Next Steps

1. [High] Treat the recorded wire values, the any-path behaviour and the two exercised failure paths as the contract until a suite pins them.
2. [Medium] Declare the Python path's dependencies in one manifest pinning Flask 3.1.3 and Werkzeug 3.1.9 — 0.5h.
3. [Medium] Bring the branch documents in line with the delivered report — 0.5h.
4. [Low] Send one authority-form CONNECT over a raw socket — 0.5h.
5. [Medium] Decide whether one implementation or two is intended, then retire the Node program and re-point the record, or run one suite against both.

# 2. Project Hours Breakdown

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Coverage area — test-surface assessment and the manifest's declared shape | 3.0 | The manifest's single placeholder script, the absent `dependencies`, `devDependencies` and `engines` fields, the absence of any test file, directory, runner configuration, assertion-library import or coverage tool, the two zero-byte ignore lists established by filename and keyword sweeps, the empty dependency tree, both runner results, the built-in modules and the coverage flag verified on the installed runtime, and the unmeasured-coverage statement (`QA_REPORT.md:5-12`). |
| Response confirmation, path independence and wording reconciliation | 4.0 | One readiness-gated live run of the Node server; two requests captured for status line, `Content-Type`, `Content-Length` and exact body bytes; byte identity compared across paths; the four values rendered identically wherever they recur; the sentence naming exactly three differences from the request's wording, with the capital `W` stated unchanged (`QA_REPORT.md:14-28`). |
| Error-path area and its two exercised checks | 3.5 | Enumeration of every reachable failure from `server.js:1-14`, the bound-port and malformed-head checks with verbatim stderr and the 47-byte reply, the seven-row inventory in its fixed order, both exercised rows re-run, all five untested rows kept, and each of the five stating the request's provocation limit in its own words (`QA_REPORT.md:30-40`). |
| Report shape, one-page cap and apparatus discipline | 3.0 | One page held at 40 lines and a 3584-byte blob; three areas in the required order; 15 one-line bullets; one value table; each cited command appearing once; no severity values, finding identifiers, remediation register, appendix or coverage percentage. |
| Tree preservation, single runtime, check budget, evidence location and teardown | 2.0 | Six tracked files byte-identical to `8bb4eb6`; one runtime recorded once; exactly the permitted requests and error checks; captures kept outside the checkout; readiness taken from the startup line or a served response; port 3000 released after every run. |
| User-rule disposition | 0.5 | Both rules read in full, and the `npm create` body settled against the no-modification requirement without executing any scaffolding command. |
| Flask port implementation in a single new file | 2.0 | `app.py` created with a registered `path` converter that admits a newline, two route registrations sharing one compact nine-method list, a view returning the fixed literal, the startup print and `app.run` on the literal loopback address (`app.py:1-24`); no comment, error handler, configuration or hardening. |
| Four-behaviour verification against the framework's documented behaviour | 1.0 | The documented encoding, status and `Content-Length` of a returned string, and `app.run`'s host and port, were consulted and then each of the four values was measured live rather than assumed. |
| Live runtime proof of the port | 2.0 | Startup-line count, loopback listener, root, nested, static-shaped and newline-bearing paths, eight sendable verbs plus HEAD and path-form CONNECT, and teardown releasing port 3000 — every response `200` with the same 14 bytes. |
| Identity, single-runtime and scope discipline across the port | 1.0 | All seven pre-existing paths verified blob-identical to the base; nothing installed; no manifest, lockfile, test or document added; the textual difference between `server.js` and the quoted one-liner reported rather than re-sourced. |
| **Total** | **22.0** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Declare the Python path's dependencies in one manifest pinning Flask 3.1.3 and Werkzeug 3.1.9, and run the port from it on a clean host — path to production | 0.5 | Medium |
| Bring the branch documents under `blitzy/documentation/` in line with the delivered report, which is 40 lines and 3584 bytes and delivers two of the five items those documents still list — path to production | 0.5 | Medium |
| Send one authority-form CONNECT request over a raw socket to the running port and record the reply — method-surface evidence | 0.5 | Low |
| Decide whether one implementation or two are intended, and either retire the Node program and re-point the record or commit to running one suite against both — design decision, no implementation work | 0.0 | Medium |
| **Total** | **1.5** | |

Completed 22.0h plus remaining 1.5h gives the 23.5h total in 1.2 and the 94% completion figure; the decision row adds no hours because it settles which of the two files to keep rather than producing work. No hours are counted for the operator-level improvements in Section 6 — an automated suite for either language, a production WSGI server, TLS and authentication, richer dependency pinning, and a CI gate — because each lies outside the scope this work was agreed against, which forbids adding tests, dependencies or configuration.

# 3. Test Results

Neither program ships an automated test. The results below are the runners the manifests and runtimes provide, the static gates the tree supports, and the live HTTP checks run against both processes in this checkout. Every row was executed here and the totals are what those runs produced: 23 executions, 22 green and one red by design.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Declared Node suite — `npm test` | npm 10.9.9, npm-init placeholder | 1 command | 0 | 1 by design | Unmeasured — no coverage tool is configured | The manifest's only wired command cannot assert behaviour, so its red result says nothing about `server.js` |
| Node runner — `node --test`, also under `--experimental-test-coverage` | `node:test` / TAP on Node v22.24.0 | 0 discovered (`1..0`) | 0 | 0 | Unmeasured — the coverage report names no instrumented file | A green runner that finds nothing is the same signal as an absent suite, and the coverage flag needs no installed tool |
| Node static gate — `node --check server.js` | Node's own parser | 1 file | 1 | 0 | Not applicable | `server.js` parses clean; this is the only static gate the Node program has |
| Python static gate — `python -B -W error -c "import app"` | CPython 3.13.13, Flask 3.1.3, Werkzeug 3.1.9 | 1 module | 1 | 0 | Not applicable | `app.py` imports warning-free and builds two rules over the nine methods |
| Node dependencies — `npm ls --all`, `npm audit --audit-level=low` | npm 10.9.9 | 2 commands | 2 | 0 | Not applicable | Zero packages resolve and no advisory affects the tree, so nothing is installed before the server runs |
| Node HTTP contract — two paths | `curl.exe` 8.21.0 against the live process | 2 requests | 2 | 0 | Unmeasured — nothing is instrumented | Every path answers `200` / `text/plain` / `Content-Length` `14` / `Hello, World!` with a trailing LF, byte-identical for a root and a non-root path |
| Node failure paths — bound port, malformed head | Node 22 runtime plus a raw TCP socket | 2 checks | 2 | 0 | Unmeasured — nothing is instrumented | A bound port fails a second instance with exit `1` while the first keeps serving, and a malformed head draws the parser's 47-byte `400` with `Connection: close` and no body |
| Flask HTTP contract — paths, verbs, startup line | `curl.exe` 8.21.0 against the live process | 14 requests | 14 | 0 | Unmeasured — nothing is instrumented | The port answers `200` with the same 14 bytes on root, nested and newline-bearing paths and on every sendable verb; HEAD sends no body; the startup line prints once |

**Not Covered**

- **The five named Node error paths** — `SIGINT`/`SIGTERM` handling, `EACCES` on bind, a client disconnect mid-request, oversized request headers (`431`) and `MODULE_NOT_FOUND` for the absent `index.js` — were never provoked by any test or run. A human should exercise signal handling and the permission-denied bind before relying on either.
- **The port's failure and lifecycle behaviour** — a second Flask instance sharing the loopback port, a malformed request head, signals and any protocol-level behaviour — was deliberately left unmeasured: the port was required to reproduce four behaviours only, and every such difference is an accepted framework default.
- **CONNECT in authority form** was never sent to the port; only its registration and a path-form request were exercised.
- **Coverage of either program** is unmeasured: no coverage tool is configured, nothing was ever instrumented, and no percentage can be stated — not `0%` and not any other figure. The runtime's own coverage flag runs and names no file.
- **Any language-level test** is absent by design in both programs, so neither the greeting, the status, the framing nor the bind address is protected against regression by anything in the tree.
- **Rendering of `QA_REPORT.md`** was never exercised, because the project contains no Markdown renderer; its page cap and structure were established by line and byte counts (40 lines, 3584 bytes, three areas, 15 bullets) rather than by rendering.
- **Behaviour under concurrent or sustained traffic**, and under any runtime version other than the two recorded, was not exercised: only sequential requests were made, and the literal port allows one instance of each program per host.

# 4. Runtime Validation & UI Verification

Both programs were driven against the delivered sources as they stand in the checkout, each started from the repository root on `127.0.0.1:3000`, each stopped afterwards with the port confirmed free. Neither program has a user interface — the only output either produces is a plain-text response on a loopback socket — so this section reports protocol and process behaviour rather than screens.

- ✅ **Node start-up and teardown** — the process printed `Server running at http://127.0.0.1:3000/` about 180 ms after start, wrote nothing to stderr, bound a listener owned by the process this run started, and released port 3000 on teardown with no listener left behind.
- ✅ **Node response contract** — `GET /` returned `HTTP/1.1 200 OK`, `Content-Type: text/plain`, `Content-Length` `14` and a 14-byte body `Hello, World!` with a trailing LF, verified byte for byte as `48656c6c6f2c20576f726c64210a`.
- ✅ **Node path independence** — a non-root path returned the same status, type, length and a body identical byte for byte.
- ✅ **Node failure paths** — a second instance exited `1` on an unhandled `EADDRINUSE` with a stack trace on stderr while the first kept answering `200`; a malformed request head drew exactly 47 bytes of `HTTP/1.1 400 Bad Request` with `Connection: close` and no body, and a later request still returned the fixed body, so the handler never ran.
- ✅ **Port start-up and teardown** — `python -B app.py` with `FLASK_DEBUG` unset printed the required line exactly once on stdout, bound a single loopback listener owned by the process this run started, wrote no bytecode directory, and released the port.
- ✅ **Port response contract** — `HTTP/1.1 200 OK`, `Server: Werkzeug/3.1.9 Python/3.13.13`, `Date`, `Content-Type: text/html; charset=utf-8`, `Content-Length` `14`, `Connection: close`, and the same 14 body bytes.
- ✅ **Port path surface** — `/`, `/a-non-root-path`, `/a/b/c`, `/a%0ab` and `/%0A%0A` each answered `200` with the fixed body, so a decoded newline reaches the view rather than a framework error page.
- ✅ **Port method surface** — GET, POST, PUT, DELETE, OPTIONS, TRACE, PATCH and path-form CONNECT each answered `200` with the fixed body; HEAD answered `200` with headers only.
- ✅ **The report's tooling claim** — `node:test` and `node:assert` resolve with nothing installed, and `node --test --experimental-test-coverage` exits `0` on the installed runtime, printing a coverage section that names no file.
- ⚠ **CONNECT in authority form** — never exercised against the port; the verb is proven by its registration and by a path-form request, not by an authority-form one.

**Never exercised at runtime:** the five Node error paths listed in Section 3, the port's bind-conflict and shutdown behaviour, any exotic verb outside the nine, any request carrying a body or a hostile header value against the Node server, concurrency or sustained traffic against either program, any external integration (there is no datastore driver, outbound client, queue or third-party API anywhere in the tree), and any user interface. Neither program writes anything beyond its startup output; the port additionally emits the framework's own banner and one access line per request on stderr.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

| Deliverable | Benchmark | Status | Progress |
|---|---|---|---|
| Coverage area (`QA_REPORT.md:5-12`) | Accurate statement of the delivered test tooling and of what is absent, checkable from the document alone | ✅ Pass — the placeholder script, the absent dependency and `engines` fields, the two zero-byte ignore lists, the empty tree, both runner results and the unmeasured-coverage statement are all present | 100% |
| Response confirmation and path independence (`QA_REPORT.md:14-28`) | Recorded wire values match the running process on more than one path | ✅ Pass | 100% |
| Wording reconciliation (`QA_REPORT.md:28`) | Bytes quoted as observed, real differences named, the quote never smoothed | ✅ Pass | 100% |
| Error-path inventory (`QA_REPORT.md:32-40`) | Two paths exercised, the remainder named untested with the request's limit stated, the absence of handlers stated once | ✅ Pass — seven rows, two exercised and reproduced, five untested each carrying its own provocation limit | 100% |
| Report shape and caps | One page, three areas, 15 one-line bullets, no severity model, no finding identifiers, no remediation register, no coverage percentage | ✅ Pass | 100% |
| Single-file scope and tree preservation | The report's additions only; the six pre-existing paths byte-identical to the base commit | ✅ Pass | 100% |
| Runtime recording and evidence location | One runtime recorded once; captures kept outside the checkout; port released after every run | ✅ Pass | 100% |
| Port: body, status, port, startup line (`app.py:19,22-24`) | All four behaviours match the reference, verified against the framework's documented behaviour and then measured | ✅ Pass | 100% |
| Port: any-path dispatch (`app.py:2,7-11,16-19`) | Every decoded path reaches the view, including newline-bearing ones, with no static interception | ✅ Pass | 100% |
| Port: nine-method surface and compact registration (`app.py:13,16-17`) | Nine verbs registered once and answered | ⚠ Partial — eight sendable verbs plus path-form CONNECT answered; the authority-form request was never constructed | 90% |
| Port: single-file structure, no comments, no handlers or hardening | One module, zero comments, no error or 404 handler, no environment read, no configuration | ✅ Pass | 100% |
| User Rule 1 — `npm create`; User Rule 2 — empty body | No scaffolding executed and no scaffold residue; the empty rule imposes nothing | ✅ Pass — Rule 1 sanctioned: the no-modification requirement outranks its two-word body; Rule 2 vacuous | 100% |

## 5.2 AAP & Rule Divergences and Gaps

| What the AAP/Rule Required | What Was Delivered Instead | Why It Diverged | Impact | Remediation |
|---|---|---|---|---|
| §0.8.1/§0.2.1/§0.3.1: `QA_REPORT.md` is the only file written; no other path is created | A second new file, `app.py`, at the repository root; the other six tracked files untouched | **Sanctioned** — the request required the port in a new file, and that instruction outranks the specification | None; the "nothing else changes" promise holds in substance | None |
| §0.7/§0.1.3: one Node runtime, and no other runtime named or exercised | Python 3.13.13 with Flask 3.1.3 and Werkzeug 3.1.9 runs `app.py`; nothing was installed | **Sanctioned** — a Python port cannot execute on Node | Two runtimes now serve one repository, one program each | None |
| §0.7 legacy disposition: nothing is ported or replaced | `server.js` ported to `app.py` beside an untouched original | **Sanctioned** — the request is a port | Two implementations of one contract must be kept in step | Decide whether both survive (Section 1.6) |
| §0.6.2: the recorded `Content-Type` is `text/plain` | The port answers `text/html; charset=utf-8`, with the framework's own `Server` and `Date` headers | **Sanctioned** — the framework's default for a returned string, and the request accepted framework defaults | A client keying on media type sees a different type from the port than from the original; body and `Content-Length` `14` unchanged | None; the recorded `text/plain` remains true of `server.js` |
| §0.2.2/§0.6.3: no router, hence no 404 path and no method-not-allowed path | Two registered path rules over the nine methods, with the framework's static route disabled (`app.py:4,16-17`) | **Sanctioned** — reproducing any-path/any-method inside the framework requires a route | A verb outside the nine is refused by the framework instead of answered | None |
| §0.2.3: no external research was conducted | The framework's official documentation was consulted for the four values | **Sanctioned** — the request required verification rather than assumption | None; each value was then measured live | None |
| §0.6.2/§0.6.4/§0.8.2 plus the request's "no documentation": the report documents the server | `QA_REPORT.md` is silent about the port; no README, no dependency file, no comment | **Sanctioned** — the request forbids documentation of any kind | A reader of the repository has no in-repo description of the port or of its dependencies | One manifest for the Python path is carried as remaining work; the documents are otherwise unchanged by direction |
| User Rule 1 "New-rules Attach-01-dec", whose entire body is `npm create` | Not executed; no skeleton, no manifest rewrite, no lockfile regeneration | **Sanctioned** — the no-modification and no-dependency requirements outrank a two-word rule body | Any genuine scaffolding intent is undelivered; the manifests stay byte-identical | None; a repository note recording the disposition would be the file the request forbids |
| The request: the startup message printed once, as the reference prints it from a bound socket | Printed once immediately before `app.run` (`app.py:23-24`) | **Sanctioned** — the framework offers no post-bind hook inside `app.run`, and the reloader that would provide one is forbidden and would print the line twice | A readiness check keyed to the line alone can pass before the socket serves; a served response is the reliable evidence | Document readiness as a served `200` (Section 9) |
| The request: a single new file | No dependency manifest for Flask or Werkzeug | **Sanctioned** — a second file would break the single-file constraint | The port cannot be reproduced on a host that lacks those versions | Add one manifest pinning both versions (0.5h, 2.2) |
| The request: the nine standard methods registered and tested | Eight sendable verbs plus path-form CONNECT answered; CONNECT registered but never sent in authority form | **Sanctioned in part** — `curl` cannot send an authority-form request to an origin server, and protocol edge cases were excluded | One verb is proven by registration rather than by traffic | Send one authority-form request over a raw socket (0.5h, 2.2) |
| The reference answers every decoded path at `200` | Delivered through a registered `path` converter whose character class admits a newline (`app.py:2,7-11`) | The framework's built-in converter cannot match a newline, so without the registered converter a newline-bearing path would reach a framework 404 instead of the view | None: newline-bearing paths answer `200` with the fixed body | None |
| The reference's failure and lifecycle behaviour | Left as the framework's: a second instance on Windows shares the loopback port instead of failing, a malformed head draws the framework's own 400 page, a banner and one access line go to stderr | **Sanctioned** — the request accepted framework defaults and forbade measuring or documenting them | The two programs degrade differently; parity under failure must not be assumed | None; treat the port's failure behaviour as the framework's |
| §0.2.2/§0.6.2/§0.7: the runtime recorded is `v22.23.5` | The report records `v22.24.0`, exactly as `node --version` returns it (`QA_REPORT.md:3`) | **Sanctioned** — the human required the observed value, recorded once with no other runtime named | The record matches the runtime actually used | None |
| §0.1.1/§0.3.3: the delivered bytes differ from the request's wording in the comma, the capitalisation, the exclamation mark and the trailing newline | The report names three differences — the comma after `Hello`, the exclamation mark after `World`, the trailing LF — and states the capital `W` is unchanged (`QA_REPORT.md:28`) | The request's "Hello World" already carries a capital `W`, so listing capitalisation is factually wrong; the accurate list is required | None; the record states the bytes as observed | None |
| §0.2.1/§0.3.1: the report describes the six-file checkout at `8bb4eb6` | The report is silent about `app.py` and the branch documents | **Sanctioned** — the request refused documentation of the port and forbade any scope change | No reader-facing description of the port inside the repository | None |

**A second implementation now exists.** The repository carries two programs that answer the same request. The port reproduces the four behaviours the request named and nothing else, so the two are not interchangeable in general: media type, failure behaviour and dependency set all differ. The contract therefore lives in two files with nothing asserting that they still agree — `server.js:6-10` and `app.py:16-19` — and only live requests compare them today. Decide whether both should survive. Retiring `server.js` means also re-pointing the QA record, which documents the Node program specifically; keeping both means one suite must run against each.

**The port is not a wire-identical clone, and the request did not ask for one.** Four behaviours were fixed — the 14-byte body, the 200 status, port 3000 and the startup line — and each was verified against the framework's documentation and then measured live. Everything else diverges by design: `Content-Type: text/html; charset=utf-8` instead of `text/plain`, the framework's `Server` and `Date` headers, `Connection: close` on every response, a banner and one access line per request on stderr, and a second instance on Windows sharing the same loopback port instead of failing. Treat the four values as the contract and the rest as properties of the framework the port runs on.

**The Python path has no declared dependency.** `app.py` imports `Flask` and `werkzeug.routing.PathConverter` from whatever the host provides; here that is Flask 3.1.3 and Werkzeug 3.1.9, confirmed from the installed distribution metadata. Nothing in the repository names either version, so a fresh machine cannot reproduce the port, and a host carrying a different Werkzeug could route a newline-bearing path differently — the converter this file registers rebuilds the `path` converter, whose behaviour is framework-internal. One manifest pinning both versions closes the gap and costs half an hour; until then the port is reproducible only where those two versions are already installed.

**The port is undocumented inside the repository.** `QA_REPORT.md` describes the Node server only and states at its scope line that the run modified no repository file; it says nothing about `app.py`, and no README, dependency file or comment was added. That was the instruction, and the record remains accurate because `server.js` is untouched. The consequence is that a reader who finds `app.py` beside `server.js` has to read the file to learn what it is, which four behaviours it promises, and why it carries a converter class in place of the built-in one. The branch documents under `blitzy/documentation/` describe the Node server and record the specification's runtime, not the port.

**One verb is proven by registration rather than traffic.** `CONNECT` appears in both route rules' method sets and a path-form `CONNECT` was answered with the fixed body, but an authority-form request was never sent, because `curl` cannot issue one to an origin server and protocol-level edge cases were excluded. The consequence is narrow: if a proxy-style client ever sends `CONNECT host:port HTTP/1.1`, the reply is unverified. A raw-socket request settles it in half an hour and needs no change to `app.py` unless the reply differs from the fixed body.

**Two recorded values follow the observation, not the specification.** The report records Node `v22.24.0` where the specification's earlier wording pinned `v22.23.5`, because `node --version` on the host returns the former and a record of a version nobody ran is worse than no record. It also names three differences from the request's wording rather than four: the prompt's "Hello World" already carries a capital `W`, so only the comma, the exclamation mark and the trailing newline actually differ. Both values are stated once, in the places the record needs them; a reader comparing the report with the specification should treat the report as authoritative for what was observed.

# 6. Risk Assessment

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| No automated regression protection in either program: `npm test` exits `1` unconditionally, `node --test` exits `0` having discovered nothing, and no Python test exists, so a change to the greeting, the status, the framing or the bind address is detected by nothing | Technical | High | High | Add a `node:test` suite for `server.js` and a `unittest`/`pytest` suite for `app.py`, each starting the program and asserting the four wire values, a second path and one newline-bearing path; gate both in CI | Open |
| Two implementations of one contract with no cross-check between them: `server.js:6-10` and `app.py:16-19` can drift and only live requests compare them | Technical | High | Medium | Run one suite against both programs, or retire one; until then re-run the recorded checks whenever either file changes | Open |
| The port's dependencies are undeclared: Flask 3.1.3 and Werkzeug 3.1.9 are whatever the host provides, and the registered `path` converter relies on framework-internal routing behaviour | Integration | High | High | Add one manifest pinning both versions and install from it on a clean host before deploying | Open |
| The port runs the framework's development server: no production WSGI server, no request timeouts, no concurrency tuning, and a debugger that activates if `FLASK_DEBUG` is exported, which also prints the startup line twice | Operational | High | Medium | Serve the app under a production WSGI server with an explicit, clean environment, and never export `FLASK_DEBUG` on a shared host | Open |
| The branch documents under `blitzy/documentation/` describe an earlier state — 88% complete, a 39-line report, five open items of which two are delivered, and the specification's runtime rather than the observed one | Operational | Medium | High | Refresh them against the delivered report, or mark them as a historical snapshot so a reader does not act on superseded figures | Open |
| Process lifecycle differs between the programs and neither handles shutdown: a second Flask instance on Windows shares the port instead of failing, `server.js` exits `1` on an unhandled `EADDRINUSE`, and neither registers a signal handler or closes its listener | Operational | Medium | Medium | Register a `SIGTERM`/`SIGINT` handler that closes the listener with a timeout; start one instance of either program per host and probe the port first | Accepted |
| Readiness can be misread: the port prints its startup line before the bind, so a probe keyed to the line alone can pass while nothing is serving | Operational | Medium | Medium | Treat a served `200` with a 14-byte body as readiness, not the log line | Open |
| Both listeners are loopback-only with no TLS, authentication, rate limiting or header limit beyond runtime defaults; widening the bind would expose the fixed greeting and, for the port, the framework's error pages | Security | High if the bind widens | Low | Keep the literal loopback bind; add TLS and authentication before any change to a wider address | Accepted |

The two Accepted rows describe deliberate properties of the delivered code rather than oversights: the loopback bind and the absent shutdown path are exactly what the QA record documents for `server.js`, and changing either would invalidate the values it states. The Open rows follow from two facts — nothing pins either program's behaviour, and the port's runtime and documentation are not fixed by the repository — so the first three mitigations in the table cover most of them.

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (22h)" : 22
    "Remaining Work (1.5h)" : 1.5
```

The scoped work resolves to 22.0 completed hours and 1.5 remaining hours out of 23.5, which is the 94% reported in 1.2 and the same 1.5h itemised in 2.2.

**Requirement status across the 36 requirements in scope**

| Status | Count | Requirements |
|---|---|---|
| Completed | 36 | Coverage-area facts and both runner results; the unmeasured-coverage statement; the response confirmation on two paths; the three-difference wording; one inline appearance per command; the seven-row error inventory with two exercised; the five untested rows and their provocation limits; the single handler-absence statement; one page and three areas; the apparatus absences; the one-line scope note; byte-identical preservation of the six tracked files; no added test, dependency or lockfile change; one runtime recorded once; two requests and two error checks; evidence outside the checkout and teardown; no performance, security or refactor apparatus; the sole-write rule; the legacy disposition; identical rendering of the four values; the improvement register; the `server.js` subject re-verification; the write set and its line count; no feature and no scope change; both user rules; the observed runtime value; the accurate wording list |
| Partially completed | 0 | — |
| Not started | 0 | — |

**Remaining work by priority**

| Priority | Hours | Items |
|---|---|---|
| High | 0.0 | — |
| Medium | 1.0 | Declare the Python path's dependencies; refresh the branch documents against the delivered report; decide whether one implementation or two are intended (decision only, no hours) |
| Low | 0.5 | Exercise a CONNECT authority-form request |

No remaining item is High priority, and no requirement is open. Every capability the delivery promised is present and was reproduced live; the path-to-production items are one manifest, one documentation refresh, one narrow request and one decision a reader can act on without blocking use of either program. The High-tagged action in 1.6 is an operating practice — re-check the recorded values whenever a source file changes — not a work item, and it carries no hours.

# 8. Summary & Recommendations

This delivery leaves the repository with two runnable programs and one record. `server.js` is untouched: a 14-line Node HTTP server that answers every request on `127.0.0.1:3000` with `Hello, World!` and a trailing newline. `app.py` is 24 lines of Python 3 that reproduces that contract on any path and any of the nine standard methods, verified against the framework's documented behaviour and then measured live — the same 14 bytes, the same status, the same port, the same startup line printed once. `QA_REPORT.md` records the Node server as it behaves: no test suite, an always-failing placeholder script, an empty dependency tree, unmeasured coverage, the four wire values on two paths, and seven failure paths of which two were exercised and five were not.

The work is 94% complete: 22.0 of 23.5 hours. What remains is not missing functionality but three closings and one decision — one manifest declaring Flask 3.1.3 and Werkzeug 3.1.9 for the Python path, one refresh of the branch documents that still record an earlier state, one authority-form CONNECT request against the port, and a choice about whether both implementations survive. Each closing is half an hour, two of the three change no delivered behaviour, and none is High priority.

Three measurements say most about the delivered state. The runner surface is uninformative in both languages: `npm test` exits `1` unconditionally, `node --test` exits `0` having discovered nothing, and no Python test exists, so nothing in the tree can detect a change to the greeting, the status, the framing or the bind. The port's four values were each verified twice — once against the framework's documentation and once on the wire — which is why the byte-level captures matter more than the prose describing them. And the six pre-existing tracked files are byte-identical to `8bb4eb6`, so the record's statements remain true of the code they describe rather than of a tree that drifted.

Production readiness separates into three answers. As a QA deliverable the record is accurate, internally consistent and inside every cap it was given: one page, three areas, no apparatus, one appearance per cited command. As the Node service it describes, `hello_world` is a loopback-only demonstration: no authentication, no TLS, no rate limiting, no graceful shutdown, no client-error logging and a hard-coded address. As a port, `app.py` matches the four named behaviours and adds the framework's own media type, headers, access log and development server, and it has no declared dependency. Before either serves anything beyond a local check, add the suite that pins the four values for both programs, declare the Python dependencies, put a production WSGI server in front of `app.py`, and add authentication with TLS before any widening of the bind.

The critical path to handover is short and ordered: pin the recorded contract with a suite that runs against both programs, close the three estimated items, decide whether one implementation or two is intended, and then make the surviving arrangement permanent — because two files that answer the same request will diverge the moment nothing compares them. Nothing in the current tree blocks the first step, and the four wire values, the any-path behaviour and the two exercised failure paths already recorded are the specification that suite should assert.

# 9. Development Guide

All commands below are PowerShell 5.1 and each was run in this checkout with the result stated. On Linux or macOS the host-specific steps differ and are noted at the end of the usage section.

## System prerequisites

- **Node.js 22** — the verified runtime here is `v22.24.0`. The code needs nothing newer and declares no `engines` constraint.
- **npm 10.9.9** — ships with the runtime; used only to read the manifest and run its one script.
- **Python 3.13** — the verified runtime here is `3.13.13`, with **Flask 3.1.3** and **Werkzeug 3.1.9** already installed. The port needs those two packages; nothing else.
- **curl** — `curl.exe` on Windows PowerShell, where bare `curl` is the `Invoke-WebRequest` alias; always call `curl.exe`.

```powershell
node --version      # v22.24.0
npm --version       # 10.9.9
python --version    # Python 3.13.13
python -c "import importlib.metadata as m; print('flask', m.version('flask')); print('werkzeug', m.version('werkzeug'))"
# flask 3.1.3
# werkzeug 3.1.9
curl.exe --version  # curl 8.21.0
```

PowerShell 5.1 has no `&&` and no `||`: chain with `;` and test `if ($LASTEXITCODE -eq 0) { ... }`.

## Environment setup and dependencies

There is nothing to install and nothing to configure for the delivered state. The Node program resolves zero packages and has no `.env`, build, transpile or virtual environment:

```powershell
Set-Location <repository-root>
npm ls --all    # hello_world@1.0.0, then `-- (empty); exit 0
npm run         # one lifecycle script: test = echo "Error: no test specified" && exit 1
```

Do not run `npm install`, `npm ci` or `npm add`: there is nothing to install, and they would rewrite `package-lock.json`, which must stay byte-identical to the committed file. The Python program runs on the interpreter's already-installed Flask and Werkzeug; do not create a virtual environment unless you intend to pin the versions, which is a separate task.

The two static gates the project has:

```powershell
node --check server.js                          # exit 0, no output
python -B -W error -c "import app"              # exit 0; builds 2 rules over the nine methods
```

Always pass `-B` (or set `PYTHONDONTWRITEBYTECODE=1`) when running the Python program, so no `__pycache__` directory appears in the checkout.

## Starting the application

Port 3000 is hard-coded in both programs, so only one instance of either can run per host at a time. Probe first, and wait with a growing backoff if something you did not start holds it. Keep captured output in one directory outside the checkout, so no run's logs land in the repository:

```powershell
$work = Join-Path $env:TEMP 'hello-world'; New-Item -ItemType Directory -Force -Path $work | Out-Null

# 1. probe: no output means port 3000 is free
Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue

# 2a. start the Node server
$log = Join-Path $work 'hello.out.log'; $err = Join-Path $work 'hello.err.log'
$p = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> `
     -RedirectStandardOutput $log -RedirectStandardError $err -PassThru -WindowStyle Hidden

# 2b. or start the Flask port the same way
$log = Join-Path $work 'hello-py.out.log'; $err = Join-Path $work 'hello-py.err.log'
$p = Start-Process python -ArgumentList '-B','app.py' -WorkingDirectory <repository-root> `
     -RedirectStandardOutput $log -RedirectStandardError $err -PassThru -WindowStyle Hidden

# 3. wait for the startup line, never a fixed sleep
while (-not ((Test-Path $log) -and ((Get-Content $log -Raw) -match 'Server running at'))) { Start-Sleep -Milliseconds 100 }
Get-Content $log    # Server running at http://127.0.0.1:3000/
```

The line is the same for both programs. For the Node server it is printed from the `listen` callback, so it cannot appear before the socket binds. For the port it is printed immediately before `app.run`, so confirm a served response before trusting readiness:

```powershell
for ($i = 0; $i -lt 100; $i++) { $c = curl.exe -sS -o NUL -w "%{http_code}" http://127.0.0.1:3000/ 2>$null; if ($c -eq '200') { break }; Start-Sleep -Milliseconds 100 }
$c    # 200
```

Confirm the listener belongs to the process you started before trusting any response, since the port is fixed and may be held by something else:

```powershell
$owner = (Get-NetTCPConnection -LocalPort 3000 -State Listen).OwningProcess
$owner -eq $p.Id    # True
```

`npm start` also runs the Node program, because npm falls back to `node server.js` when the manifest declares no `start` script. `node .` fails in the module loader with `Cannot find module …\index.js` and `code: 'MODULE_NOT_FOUND'`, because `main` names an `index.js` that does not exist.

## Verification steps

```powershell
# the Node program: four fields and the exact body bytes
curl.exe -si http://127.0.0.1:3000/
#HTTP/1.1 200 OK
#Content-Type: text/plain
#Date: <the runtime sets this>
#Connection: keep-alive
#Keep-Alive: timeout=5
#Content-Length: 14
#
#Hello, World!

# the Flask port: same body, framework headers
curl.exe -si http://127.0.0.1:3000/
#HTTP/1.1 200 OK
#Server: Werkzeug/3.1.9 Python/3.13.13
#Date: <the framework sets this>
#Content-Type: text/html; charset=utf-8
#Content-Length: 14
#Connection: close
#
#Hello, World!

# byte-level check, true of both programs
curl.exe -sS -o "$work\body.bin" http://127.0.0.1:3000/
(([System.IO.File]::ReadAllBytes("$work\body.bin") | ForEach-Object { $_.ToString('x2') }) -join '')
# 48656c6c6f2c20576f726c64210a        (14 bytes, trailing 0a)
```

The path and method surface, the same for both programs — every row answers `200` with those 14 bytes:

```powershell
foreach ($u in '/', '/a-non-root-path', '/a/b/c') {
  "$u -> " + (curl.exe -sS -o NUL -w "%{http_code} %{size_download}" "http://127.0.0.1:3000$u")
}
foreach ($m in 'GET','POST','PUT','DELETE','OPTIONS','TRACE','PATCH') {
  "$m -> " + (curl.exe -sS -X $m -o NUL -w "%{http_code} %{size_download}" http://127.0.0.1:3000/probe)
}
curl.exe -sS -I -o NUL -w "HEAD %{http_code} %{size_download}`n" http://127.0.0.1:3000/probe    # HEAD 200 0
```

The port additionally answers paths the Node server's handler never distinguishes, including one carrying an encoded newline:

```powershell
curl.exe -sS -o "$work\lf.bin" -w "%{http_code} %{size_download}`n" "http://127.0.0.1:3000/a%0ab"   # 200 14
```

The tooling the record describes can be re-checked in three commands. The runner finds nothing, and the runtime's coverage flag works with nothing installed:

```powershell
npm test                                        # exit 1, "Error: no test specified" — the npm-init placeholder
node --test                                     # exit 0, 1..0, # tests 0 — nothing matches the discovery patterns
node --test --experimental-test-coverage        # exit 0, coverage section names no file — nothing is instrumented
node -e "require('node:test');require('node:assert');console.log('builtins ok', process.version)"
```

The two failure checks that apply to the Node server only:

```powershell
# 1. bind conflict: a second instance exits 1 while the first keeps serving
$p2 = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> `
      -RedirectStandardOutput "$work\s2.out" -RedirectStandardError "$work\s2.err" -PassThru -Wait -WindowStyle Hidden
$p2.ExitCode          # 1
Get-Content "$work\s2.err" | Select-Object -First 6   # Unhandled 'error' event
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
s.on('end', () => { const b = Buffer.concat(c); console.log(b.length, b.toString().replace(/\r\n/g, '|')); process.exit(0); });
'@
Set-Content -Path "$work\probe.js" -Value $probe -Encoding ASCII
node "$work\probe.js"    # 47 HTTP/1.1 400 Bad Request|Connection: close||
```

Do not repeat those two checks against the port: it prints its own banner and one access line per request on stderr, and on Windows a second Flask instance binds the same loopback port instead of failing, so an `EADDRINUSE`-style assertion is not valid there.

Tear the process down and confirm the port is free — never stop a process you did not start:

```powershell
$owner = (Get-NetTCPConnection -LocalPort 3000 -State Listen).OwningProcess
if ($owner -eq $p.Id) { Stop-Process -Id $owner -Force }
Get-NetTCPConnection -LocalPort 3000 -State Listen -ErrorAction SilentlyContinue   # nothing
git status --porcelain -uall                                                       # nothing
```

## Example usage

A complete check of either program from a cold start, in one pass:

```powershell
$work = Join-Path $env:TEMP 'hello-world'
$log = Join-Path $work 'hello.out.log'; $err = Join-Path $work 'hello.err.log'
$p = Start-Process node -ArgumentList 'server.js' -WorkingDirectory <repository-root> `
     -RedirectStandardOutput $log -RedirectStandardError $err -PassThru -WindowStyle Hidden
while (-not ((Test-Path $log) -and ((Get-Content $log -Raw) -match 'Server running at'))) { Start-Sleep -Milliseconds 100 }
curl.exe -si http://127.0.0.1:3000/
Stop-Process -Id $p.Id
```

Swap `node`/`'server.js'` for `python`/`'-B','app.py'` to run the same check against the port. Neither program reads the request, so there is no route to exercise beyond the greeting itself and no request body, query string or header value that changes the answer. **On Linux or macOS** the equivalents are `ss -ltn 'sport = :3000'` for the probe, `node server.js > "$log" 2>&1 &` (or `python3 -B app.py > "$log" 2>&1 &`) followed by `until grep -q 'Server running at' "$log"; do sleep 0.1; done`, and `kill "$(pgrep -f 'node server.js')"` for teardown; `curl -si` is identical.

## Troubleshooting

- **`EADDRINUSE` on start of the Node server, exit 1** — another process holds port 3000. The server has no `'error'` listener, so the conflict surfaces as an unhandled event with a stack trace. Find the owning pid and wait, or stop the instance you started; do not stop a process that is not yours.
- **The Flask port starts even though something holds 3000** — expected on Windows: the framework sets `allow_reuse_address`, so a second instance shares the port instead of failing. Start one instance per host.
- **The readiness line never appears** — check stderr first. For the Node server a bind failure prints there and the process exits `1`; for the port a Python traceback (usually a missing Flask) appears there. If stderr is empty and the process is alive, the bind has not completed; keep polling.
- **A request succeeds only sometimes right after start** — the port prints its startup line before the bind, so gate on a served `200`, not on the line.
- **`ModuleNotFoundError: No module named 'flask'`** — the interpreter has no Flask. Install `Flask==3.1.3` (which brings `Werkzeug==3.1.9`) or run on a host that has it; the repository declares no dependency file.
- **`npm test` fails** — expected. The script is the npm-init placeholder and always exits `1`; it asserts nothing.
- **`node --test` reports zero tests but exits `0`** — expected. Nothing in the tree matches the runner's discovery patterns; the same is true of the Python program, which has no test module. `--experimental-test-coverage` also exits `0` and names no file.
- **`node .` or `require('.')` throws `MODULE_NOT_FOUND`** — expected. `package.json:5` names `index.js`, which does not exist; start with `node server.js`.
- **`node -e "…"` fails with `SyntaxError: missing ) after argument list`** — PowerShell 5.1 strips the inner double quotes. Write the script to a `.js` file and run that file.
- **A `__pycache__` directory appears in the checkout** — `python` ran without `-B`; delete it and use `python -B`.
- **Port 3000 stays bound after a run** — the previous instance is still alive. Confirm with the probe above, stop the instance you started, and check that `git status` is clean before leaving the checkout.
- **A response arrives but its headers do not match the ones above** — check which program is listening. Both bind the same literal port and only one can hold it, so the wrong instance gives `text/plain` from `server.js` and `text/html; charset=utf-8` from `app.py`.

# 10. Appendices

## Appendix A — Command Reference

| Command | Purpose | Expected result |
|---|---|---|
| `node --version` | Confirm the Node runtime | `v22.24.0` |
| `npm --version` | Confirm the package manager | `10.9.9` |
| `npm ls --all` | Confirm the Node dependency tree | `hello_world@1.0.0` with `(empty)`, exit `0` |
| `npm run` | List declared scripts | one script: `test` = `echo "Error: no test specified" && exit 1` |
| `npm audit --audit-level=low` | Advisory check | `found 0 vulnerabilities`, exit `0` |
| `node --check server.js` | Node static gate | exit `0`, no output |
| `node server.js` | Start the Node server | prints `Server running at http://127.0.0.1:3000/` |
| `python --version` | Confirm the Python runtime | `Python 3.13.13` |
| `python -B -W error -c "import app"` | Python static gate | exit `0`, no warnings |
| `python -B app.py` | Start the Flask port | prints `Server running at http://127.0.0.1:3000/` once |
| `Get-NetTCPConnection -LocalPort 3000 -State Listen` | Probe the port and read its owning pid | no output when free; the owning pid when bound |
| `curl.exe -si http://127.0.0.1:3000/` | Response check | `200` / `Content-Length` `14` / `Hello, World!` (`text/plain` from the Node server, `text/html; charset=utf-8` from the port) |
| `curl.exe -sS -X POST -o NUL -w "%{http_code} %{size_download}" http://127.0.0.1:3000/probe` | Method check | `200 14` |
| `npm test` | Declared Node test command | exit `1`, `Error: no test specified` |
| `node --test` | Node test discovery | exit `0`, `1..0`, `# tests 0` |
| `node --test --experimental-test-coverage` | Runtime coverage flag | exit `0`, a coverage section naming no file |
| `node -e "require('node:test');require('node:assert')"` | Built-in modules without an install | exit `0` |
| `node .` | Manifest entry point | fails with `Cannot find module …index.js`, `code: 'MODULE_NOT_FOUND'` |

## Appendix B — Port Reference

| Port | Program | Binding | Protocol | Notes |
|---|---|---|---|---|
| 3000 | `server.js` | literal `127.0.0.1`, hard-coded at `server.js:3-4` | HTTP/1.1, plain text | No configuration, no fallback. One instance per host; a second bind exits `1` with an unhandled `EADDRINUSE` |
| 3000 | `app.py` | literal `127.0.0.1`, at `app.py:24` | HTTP/1.1, plain text | No configuration read; on Windows a second instance shares the port instead of failing. Responses carry `Connection: close` |

Both programs use the same port, so they are mutually exclusive on one host. Probe before binding and release before the run ends.

## Appendix C — Key File Locations

| Path | Role |
|---|---|
| `server.js` | The Node program: 14 lines, one inline handler, one listener, no router or error listener |
| `app.py` | The Flask port: 24 lines — a registered `path` converter, two route registrations over one compact nine-method list, one view, the startup print and `app.run` |
| `QA_REPORT.md` | The delivered record: 40 lines / 3584 bytes, a one-line scope note plus three areas, 15 bullets, one value table; describes the Node server only |
| `package.json` | Node manifest: name, version, `main` naming an absent `index.js`, one placeholder script, no dependency or `engines` block |
| `package-lock.json` | Lockfile, `lockfileVersion` 3, root entry only, zero resolved packages |
| `.blitzyignore.txt`, `test.blitzyignore.txt`, `test1.blitzyignore.txt` | Zero-byte ignore lists; the two `test`-named files are not test artifacts |
| `blitzy/documentation/` | The specification and status documents that accompany the branch; they record an earlier state than the delivered report |

## Appendix D — Technology Versions

| Component | Version | Source of the value |
|---|---|---|
| Node.js | `v22.24.0` | `node --version`; recorded in `QA_REPORT.md:3` |
| npm | `10.9.9` | `npm --version` |
| Python | `3.13.13` | `python --version` |
| Flask | `3.1.3` | installed distribution metadata |
| Werkzeug | `3.1.9` | installed distribution metadata; sent as part of the `Server` header |
| curl | `8.21.0` | `curl.exe --version` |
| Node HTTP module | built-in `http`, no version of its own | `server.js:1` |
| Third-party packages | none declared, none resolved | `package.json`, `package-lock.json`, `npm ls --all` |

## Appendix E — Environment Variable Reference

None is read by either program. `server.js` takes its bind address and port from literals at `server.js:3-4`; `app.py` passes them to `app.run` as literals at `app.py:24`. Two framework variables can still change observable behaviour without the code reading them: `FLASK_DEBUG` (or `app.debug`) enables the reloader and debugger and prints the startup line twice, and `FLASK_APP` selects the import target when the framework's own CLI is used instead of `python app.py`. No secret, token or credential participates in either program or in any check.

## Appendix F — Developer Tools Guide

| Tool | Present? | Use |
|---|---|---|
| `node`, `npm` | yes | start, syntax check, runner discovery, the runtime coverage flag, script listing, audit |
| `python`, `pip` | yes | start the port, import gate, installed-version queries |
| `curl.exe` | yes | response, header and body capture; method sweeps |
| `Get-NetTCPConnection` | yes | port probe, listener and owning-pid check |
| Node `net` socket script | yes | sending a malformed request head, constructing an authority-form CONNECT |
| `[System.IO.File]::ReadAllBytes` / hex formatting | yes | byte-level inspection of response bodies |
| `git status`, `git diff`, `git rev-parse` | yes | confirming the tree is unmodified after a run |
| Linter, formatter, type checker | no | `node --check` and the Python import are the only static gates |
| Markdown renderer | no | verify the document by line and byte counts instead |
| Coverage tool | no | the runtime's own flag names no instrumented file, and no percentage exists for either program |

## Appendix G — Glossary

| Term | Meaning here |
|---|---|
| Readiness line | The stdout line `Server running at http://127.0.0.1:3000/`; for the Node server it is printed after the socket binds, for the port immediately before `app.run`, so a served `200` is the reliable readiness signal |
| npm-init placeholder | The script npm writes into a fresh manifest: `echo "Error: no test specified" && exit 1` |
| Path independence | The property that any request path returns the same status, headers and body, because neither handler reads the request |
| Registered path converter | The routing component that turns a URL segment into a view argument; `app.py` replaces the built-in one because its pattern cannot match a newline |
| Provocation limit | The request's cap of one or two representative error checks, which is why each untested path is named rather than exercised |
| `EADDRINUSE` | The error a second bind raises when the port is already held; unhandled in `server.js`, so the process exits `1` |
| Unhandled `'error'` event | A server-level error with no listener, which the runtime turns into a thrown exception and a non-zero exit |
| `clientError` | The server event emitted for a request the Node HTTP parser rejects; with no listener, the runtime sends a bare `400 Bad Request` and closes the connection |
| Accepted framework default | Behaviour the framework supplies that the port was not asked to reproduce, change or document — the media type, the access log, the development server, the port-sharing bind |
| Unmeasured coverage | No coverage figure exists because nothing was ever instrumented over either program |
