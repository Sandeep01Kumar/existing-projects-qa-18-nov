# QA Report — `hello_world` HTTP server

Scope: commit `8bb4eb6` on Node `v22.23.5` (`node --version`); the server was run as `node server.js`; no repository file was modified.

## Missing test coverage

- `package.json` declares one script only, the npm-init placeholder `echo "Error: no test specified" && exit 1` [package.json:7]; the checkout contains no test file, test directory, runner configuration, assertion-library import or coverage tool.
- `npm test` prints `Error: no test specified` and exits `1`, so the one wired-up command fails on every invocation and cannot distinguish a regression from the placeholder.
- `node --test` discovers zero tests (`1..0`, `# pass 0`, `# fail 0`) and exits `0`, so a green runner result is indistinguishable from an absent suite.
- Coverage is unmeasured, because nothing was instrumented over `server.js`: no figure can be stated and no current behaviour is protected against regression.

## Response confirmation

`curl -si http://127.0.0.1:3000/` returned:

| Field | Value |
|---|---|
| Status line | `HTTP/1.1 200 OK` |
| `Content-Type` | `text/plain` |
| `Content-Length` | `14` |
| Body | `Hello, World!` followed by a single LF — 14 bytes (`od -c`: `H e l l o ,   W o r l d ! \n`) |

- `GET /does-not-exist` returned the same `HTTP/1.1 200 OK`, `text/plain`, `Content-Length: 14` and an identical 14-byte body, on all four fields, so the response does not depend on the path.
- Confirmed as asked: the status is `200` and the greeting is present. The delivered bytes differ from the prompt's "Hello World" only in punctuation and formatting — a comma after `Hello`, an exclamation mark after `World` and a trailing newline; the capital `W` matches the prompt.

## Untested error paths

The delivered code registers no `try`/`catch`/`throw`, no `'error'` listener, no `clientError` listener and no signal handler [server.js:1-14], so every failure it reaches is the runtime's.

- **Exercised** — second instance started while port 3000 was bound: unhandled `'error'` event, `listen EADDRINUSE: address already in use 127.0.0.1:3000` with a stack trace on stderr, exit code `1`.
- **Exercised** — malformed request head: the runtime replied `400 Bad Request` with `Connection: close` and no body; the handler never ran.
- **Untested** — `SIGINT`/`SIGTERM` to the running process: not provoked, because only one or two representative error checks are permitted.
- **Untested** — bind permission denied (`EACCES`): not provoked, for the same reason.
- **Untested** — client disconnect mid-request: not provoked, for the same reason.
- **Untested** — oversized request headers (`431`): not provoked, for the same reason.
- **Untested** — missing package entry point (`MODULE_NOT_FOUND` for `index.js`, which `main` names at [package.json:5] and which does not exist): reported as a static observation about the manifest, not exercised.
