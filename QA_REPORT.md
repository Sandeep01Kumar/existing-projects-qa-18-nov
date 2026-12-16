# QA Report — `hello_world` HTTP server

Scope: commit `8bb4eb6`; the server was run as `node server.js` on Node `v22.24.0` (`node --version`); the run modified no repository file.

## Missing test coverage

- `package.json` declares one script, the npm-init placeholder `echo "Error: no test specified" && exit 1` [package.json:7], and no `dependencies`, `devDependencies` or `engines` field.
- No test file, test directory, runner configuration, assertion-library import or coverage tool: the only tracked names containing `test` are the zero-byte ignore lists `test.blitzyignore.txt` and `test1.blitzyignore.txt`.
- `package-lock.json` holds only the root `""` entry and `npm ls --all` reports an empty tree, so nothing from a registry is resolved; `node:test` and `node:assert` ship with the runtime, and `--experimental-test-coverage` needs no installed tool.
- `npm test` prints `Error: no test specified` and exits `1`, so it cannot distinguish a regression from the placeholder.
- `node --test` discovers zero tests (`1..0`, `# pass 0`, `# fail 0`) and exits `0`, so a green result is indistinguishable from an absent suite.
- Coverage is unmeasured: nothing instrumented `server.js`, so no figure can be stated.

## Response confirmation

The startup line `Server running at http://127.0.0.1:3000/` was awaited before any request as the readiness signal [server.js:12-14], and the handler's three lines set the whole response contract [server.js:7-9]. The script was started directly: no `start` script is declared [package.json:6-8].

`curl.exe -si http://127.0.0.1:3000/` returned:

| Field | Value |
|---|---|
| Status line | `HTTP/1.1 200 OK` |
| `Content-Type` | `text/plain` |
| `Content-Length` | `14` |
| Body | `Hello, World!` followed by a single LF — 14 bytes |

- `GET /does-not-exist` returned the same `HTTP/1.1 200 OK` and `text/plain`, `Content-Length` `14`, with a byte-identical 14-byte body, so the path made no difference.
- Confirmed as asked: the status is `200` and the greeting is present. The bytes differ from the request's "Hello World" in exactly three characters — the comma after `Hello`, the exclamation mark after `World` and the trailing newline — and the capital `W` is unchanged.

## Untested error paths

The code registers no `try`/`catch`/`throw`, no `'error'` listener, no `clientError` listener and no signal handler [server.js:1-14], so every failure it reaches is the runtime's; of the seven paths below, two were exercised, five untested.

- **Exercised** — second instance started while port 3000 was bound: unhandled `'error'` event, `Error: listen EADDRINUSE: address already in use 127.0.0.1:3000`, a stack trace on stderr, exit code `1`.
- **Exercised** — malformed request head: the runtime replied `400 Bad Request` with `Connection: close` and no body; the handler never ran.
- **Untested** — `SIGINT`/`SIGTERM` to the running process: not provoked; the request permits only one or two representative checks.
- **Untested** — bind permission denied (`EACCES`): not provoked; the request's two-check limit excludes it.
- **Untested** — client disconnect mid-request: not provoked; the request allows only a couple of representative checks.
- **Untested** — oversized request headers (`431`): not provoked; the request's limit is one or two checks.
- **Untested** — missing package entry point (`MODULE_NOT_FOUND`; `main` names `index.js` at [package.json:5], and it does not exist): not provoked, since the request permits only a couple of representative checks.
