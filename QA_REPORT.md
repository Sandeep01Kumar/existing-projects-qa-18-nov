# QA Report — `hello_world` HTTP server

Scope: commit `8bb4eb6` on Node `v22.24.0` (`node --version`); the server was run as `node server.js`; no repository file was modified.

## Missing test coverage

- `package.json` declares one script only, the npm-init placeholder `echo "Error: no test specified" && exit 1` [package.json:7], and no `dependencies`, `devDependencies` or `engines` field — so the runtime the scope note names is simply the one installed on the host, with nothing in the manifest constraining it.
- The checkout holds no test file, test directory, runner configuration, assertion-library import or coverage tool: the only tracked names containing `test` are `test.blitzyignore.txt` and `test1.blitzyignore.txt`, both zero-byte ignore lists, so the absent suite is established by the tree rather than assumed from the script.
- `package-lock.json` holds only the root `""` entry and `npm ls --all` reports an empty tree, so no third-party runner, assertion library or coverage tool is resolved here; the runtime's built-in `node:test`, `node:assert` and `--experimental-test-coverage` need no install.
- `npm test` prints `Error: no test specified` and exits `1`, so the one wired-up command fails on every invocation and cannot distinguish a regression from the placeholder.
- `node --test` discovers zero tests (`1..0`, `# pass 0`, `# fail 0`) and exits `0`, so a green runner result is indistinguishable from an absent suite.
- Coverage is unmeasured, because nothing was instrumented over `server.js`: no figure can be stated and no current behaviour is protected against regression.

## Response confirmation

The startup line `Server running at http://127.0.0.1:3000/` was awaited as the readiness signal before any request [server.js:12-14], and the handler's three lines set the whole response contract [server.js:7-9]; the entry-point script is started directly because the manifest declares no `start` script [package.json:6-8] and its `main` names an `index.js` that does not exist [package.json:5].

`curl.exe -si http://127.0.0.1:3000/` returned:

| Field | Value |
|---|---|
| Status line | `HTTP/1.1 200 OK` |
| `Content-Type` | `text/plain` |
| `Content-Length` | `14` |
| Body | `Hello, World!` followed by a single LF — 14 bytes |

- `GET /does-not-exist` returned the same `HTTP/1.1 200 OK`, `text/plain` and `Content-Length: 14`, with a byte-identical 14-byte body, so the path cannot change the response.
- Confirmed as asked: the status is `200` and the greeting is present. The delivered bytes differ from the prompt's "Hello World" by exactly three characters — the comma after `Hello`, the exclamation mark after `World` and the trailing newline — and the capital `W` matches the prompt.

## Untested error paths

The delivered code registers no `try`/`catch`/`throw`, no `'error'` listener, no `clientError` listener and no signal handler [server.js:1-14], so every failure it reaches is the runtime's; only the first two of these paths were exercised, because the request permits a couple of representative checks rather than every path.

- **Exercised** — second instance started while port 3000 was bound: unhandled `'error'` event, `Error: listen EADDRINUSE: address already in use 127.0.0.1:3000` with a stack trace on stderr, exit code `1`.
- **Exercised** — malformed request head: the runtime replied `400 Bad Request` with `Connection: close` and no body; the handler never ran.
- **Untested** — `SIGINT`/`SIGTERM` to the running process: not provoked.
- **Untested** — bind permission denied (`EACCES`): named as reachable in principle from the kernel's permission check on `listen`, and not provoked.
- **Untested** — client disconnect mid-request: named as reachable in principle from a peer that closes before the request completes, and not provoked.
- **Untested** — oversized request headers (`431`): not provoked.
- **Untested** — missing package entry point (`MODULE_NOT_FOUND` for `index.js`, which `main` names at [package.json:5] and which does not exist): reported as a static observation about the manifest, not exercised.
