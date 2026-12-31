# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- A manual page, `camt053-mcp(1)`. `make man` generates it from the
  parser of the command line, with `scripts/gen_cli_docs.py`; what the
  parser does not know (exit status, examples) is in
  `scripts/man_pages.py`. A test compares the page with `--help`, in both
  directions.
- `GNUmakefile`: `make install` and `make uninstall` with `PREFIX` and
  `DESTDIR` for the launcher and its page, as in pain001. `make man-check`,
  run in CI, installs into an empty folder and fails when a program has
  no page or `man` gives a warning.

### Changed

- With GNU make, `make install` is now the Unix install. For the Python
  dependencies, use `make dev` or `poetry install`.
- The parser of the command line moves from `server.py` to
  `camt053_mcp/_args.py`; the options are the same.
- Dependency updates folded from Dependabot (#195, #196, #197): mcp
  2.4.1, starlette 1.11.2, urllib3 2.8.1 and ruff 0.17.8; filelock 4.7.0
  in the build tree; and a new digest for the ClusterFuzzLite base image.
- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- The copy also catches up with the canonical one: the release-workflow
  check accepts a published GitHub release as well as a tag push.
- `tests/test_suite_conformance.py` and
  `tests/test_suite_conformance_tooling.py` take the current canonical
  copies from code-portfolio-compliance (`suite_conformance/`, rolled
  out with `tools/suite_rollout.py`): their docstrings and the
  self-check's failure message now say where to change them. No
  assertion changes. The `pyproject.toml` comment on the black exclusion
  no longer hard-codes a repository count.

### Fixed

- Reworded cross-tool sequencing imperatives in `list_export_journal_targets`,
  `list_classify_entry_categories`, and `filter_entries` into declarative
  scope descriptions so every MCP tool governs only itself and clears
  `passmcp` `catalog.text.shadowing` checks.

## [0.0.26] - 2026-11-09

The camt053 suite's 0.0.26 release, core first. The 24 MCP tools and
their payloads are unchanged. camt053 0.0.26 moves its REST stack into
a `camt053[api]` extra; this server never imports `camt053.api`, so it
keeps depending on plain `camt053`.

### Changed

- Requires `camt053`, `camt053-loader-mt940` and
  `camt053-loader-mt942` 0.0.26 or newer (`pyproject.toml` and every
  `requirements/*.in`); `poetry.lock` and the hash-pinned docker, fuzz,
  lint and test sets move all three to 0.0.26. Those sets no longer
  carry fastapi or uvicorn's `[standard]` extras (uvloop, httptools,
  watchfiles, websockets, python-dotenv, pyyaml), which only camt053
  0.0.25 brought; the server's own imports are declared.
- Declares `uvicorn >= 0.31.1, < 1`, `starlette >= 1.3.1, < 2` and
  `pydantic >= 2.12.0, < 3`, which `camt053_mcp` imports directly but
  received only through the MCP SDK; mirrored in
  `requirements/{docker,test}.in`. Every resolved version stays the
  same. `tests/test_declared_imports.py` fails when an imported
  distribution is not declared.
- `poetry.lock` drops 22 packages nothing depends on (cyclonedx-bom and
  its tree), which the #151 fold had left in it.
- Release SBOM tooling: cyclonedx-bom 8.0.1 in `requirements/sbom.txt`
  (#154); the release's `cyclonedx-py environment` call is unchanged.
- Development tools: pytest-asyncio 1.4.1.post1 (#156), ruff 0.17.4
  (#157, after 0.17.3 from #151), complexipy 8.3.0 (#151), and build
  floors dulwich 1.2.21, virtualenv 21.15.5 and filelock 4.2.9 (#155,
  after #150).
- CI: github/codeql-action 4.39.3 and sigstore/cosign-installer 4.1.3
  (#153); a stable `<job> (all)` required check after each versioned
  test matrix (#149).

## [0.0.25] - 2026-10-29

The camt053 suite's 0.0.25 release, core first. The suite moves
together because camt053-mcp takes a development-tool update
(Dependabot #147: pytest-asyncio 1.4.1, complexipy); the 24 MCP
tools and their payloads are unchanged.

### Changed

- Requires `camt053 >= 0.0.25, < 1` in `pyproject.toml` and
  `requirements/{docker,fuzz,lint,test}.in`, with both loaders at 0.0.25 too, and the hash-pinned
  requirement files pin the published camt053 0.0.25.
- Development: pytest-asyncio 1.4.1 in `poetry.lock` and complexipy
  in `requirements/complexity.{in,txt}` and `poetry.lock` (#147).

## [0.0.24] - 2026-10-29

### Security

- The container image installs only hash-pinned packages. The
  `Dockerfile` ran `pip install "$CAMT053_PIP_SPEC"` and `pip install .`,
  which resolved camt053, the MCP SDK and every transitive dependency,
  and the poetry-core build backend, from PyPI at build time, unpinned
  and unverified (Scorecard Pinned-Dependencies, code-scanning #95 and
  #96). It now installs `requirements/docker.txt`, compiled with hashes
  from `requirements/docker.in`, with `--require-hashes`, builds this
  checkout's wheel against the pinned backend, installs it with
  `--no-deps` and runs `pip check`. The build-time `CAMT053_PIP_SPEC`
  override and the `git` package it needed are gone;
  `scripts/verify_versions.py` now checks that the image lock pins
  camt053 at the suite version.
- The MCP Inspector job installs camt053-mcp hash-pinned: the runtime
  set from `requirements/test.txt`, then the package as a wheel built
  with the hash-pinned `requirements/build.txt` backend, instead of an
  unpinned `pip install .` (code-scanning #110, Pinned-Dependencies).
- `opentelemetry-api` is floored at 1.45.1 (GHSA-xcq7-p3pf-p88h): the MCP
  SDK requires it, `poetry.lock` held 1.44.0 and the test, lint and fuzz
  trees 1.45.0. The OpenTelemetry packages in the lock move with it, to
  1.45.1.
- The release build tooling (`requirements/build.txt`) floors
  `filelock >= 4.2.1` (GHSA-9vhv-jxww-xfm5, GHSA-567q-5qvw-pf92,
  GHSA-v4x8-3wr5-3wq8; it pinned 4.0.10) and `virtualenv >= 21.14.13`
  (GHSA-cx6f-vjhg-g3cc; it pinned 21.14.11). filelock 4.2.1 needs
  Python 3.11, so the tree is compiled for 3.12, the Python of every job
  that installs it.
- The release SBOMs (CycloneDX and the pip-licenses manifest) describe
  the locked runtime environment. The SBOM tools are installed outside
  Poetry's venv, so `poetry run` pointed them at their own interpreter
  and the SBOM listed the tooling, not the runtime set; both now take
  the venv's interpreter explicitly.
- The MCP Inspector conformance job pins `@modelcontextprotocol/inspector`
  to 2.10.1, so a new npm publish cannot change what CI runs.

### Changed

- Released with the camt053 suite 0.0.24: `camt053`,
  `camt053-loader-mt940` and `camt053-loader-mt942` are floored at
  0.0.24 in `pyproject.toml` and `requirements/*.in`, and the container
  image pins `camt053==0.0.24`.
- Python 3.11 is the minimum supported version; 3.10 is dropped, in
  lockstep with the camt053 suite. Across the suite, the newest
  hypothesis release requires 3.11, so Dependabot could not resolve
  updates against a 3.10 floor. `pyproject.toml` declares
  `python = ">=3.11,<4.0"` (the classifiers Poetry derives follow), the
  ruff, black and mypy targets are 3.11, CI tests 3.11 to 3.14, the
  `tomli` backport and the 3.10 `tomllib` fallback in
  `scripts/check_suite_consistency.py` are gone, and `poetry.lock` and
  `requirements/*.txt` are recompiled for 3.11, which only removes the
  pins that applied below it. Install on 3.11 or newer.
- Dependabot's weekly pip run no longer fails. It resolved the whole
  "/" job on the floor in `pyproject.toml`, then Python 3.10, and
  `requirements/build.in` needs 3.11 (`filelock >= 4.2.1`), so every
  update to a release-tooling package (certifi, dulwich) ended in
  `dependency_file_not_resolvable`. "/" now leaves `build.in` and
  `build.txt` out, and a second pip entry updates them from
  `/requirements`, where Dependabot uses its newest Python. A docker
  entry keeps the server Dockerfile's base-image digest current.
- Release build tooling: certifi 2026.10.23 and dulwich 1.2.19 in
  `requirements/build.txt` (#144), compiled with uv `--universal` so
  the platform markers Dependabot dropped are kept. Development: ruff
  0.17.2 in `poetry.lock` (#145).

## [0.0.23] - 2026-10-20

### Security

- **GHSA-84m7-p3x7-pcfv (CVE-2026-59951)**: the lock resolved `mcp` 2.0.0,
  which is affected. The `mcp` constraint is now
  `>=1.30.0,!=2.0.*,!=2.1.*,<3`, so no affected 1.x or 2.x release can
  resolve, and the lock moves to `mcp` 2.3.0. Both SDK majors stay
  supported; the suite passes on 2.3.0 and on 1.30.0.
- Every GitHub Action is pinned by full commit SHA, and the CI lockfile
  job installs Poetry from the hash-pinned `requirements/build.txt`
  instead of an unpinned `pip install poetry`.
- **GHSA-6q48-6c7w-9gw2**: `certifi` before 2026.10.18 trusts the
  emSign ECC Root CA - G3, whose intermediates have compromised keys.
  The build tooling floors `certifi` at 2026.10.19, and the lock and the
  test, fuzz and lint requirements reach it through `camt053` 0.0.23.

### Changed

- Released with the camt053 suite at 0.0.23, after the core and the
  loaders: `camt053`, `camt053-loader-mt940` and `camt053-loader-mt942`
  are floored at `>=0.0.23` in `pyproject.toml` and `requirements/*.in`
  (they were `>=0.0.17`, `>=0.0.9` and `>=0.0.1`), and the Docker image
  installs `camt053==0.0.23` (it pinned 0.0.14). `verify_versions.py`
  now fails when any of these differs from the release version.
- Dependencies: `black` 26.10.1, `ruff` 0.17.1,
  `mypy` 2.4.0, `tomli` 2.5.0, `packaging` 26.3, `virtualenv` 21.14.11;
  actions `codeql-action` 4.39.0, `setup-node` 7.1.0, `sbom-action`
  0.24.3, `upload-artifact` 7.0.2, `scorecard-action` 2.5.0; the
  ClusterFuzzLite base image to the current digest.
- The README uses the canonical badge row, and `docs/POLICIES.md` states
  the Python toolchain floor the minimum-Python badge links to.
- A **Complexity ceilings** CI job holds every function to cyclomatic 10,
  cognitive 15, Halstead difficulty 30 and 60 lines (500 per file)
  against `complexity-baseline.json`, which can only shrink.

### Fixed

- The scheduled **Suite Consistency** job compared this tree with the
  `camt053` core's PyPI version. It now compares the tree with
  `camt053-mcp`'s own release, and still requires every member of the
  suite to publish the core's version: the suite releases together, core
  first, and a server ahead of the core fails like one left behind.
- `scripts/verify_versions.py` never read `CITATION.cff`, which shipped
  at 0.0.21 in v0.0.22. It is now checked.
- The test suite printed an `InsecureKeyLengthWarning` and, on Python
  3.14, a deprecation warning per example; it runs warning-free.

## [0.0.22] - 2026-10-04

### Documentation

- Standardized license references and documentation formatting.
- Synchronized release version metadata across packaging descriptors.

## [0.0.21] - 2026-10-03

### Added

- Multi-framework agent adapters (`camt053_mcp.adapters`) supporting LangChain, CrewAI, and LlamaIndex.
- Terminal demo animation `.github/demo.gif` generated via VHS (`.github/demo.tape`) with `make demo` target.
- Full dual licensing under Apache-2.0 OR MIT (`LICENSES/Apache-2.0.txt`, `LICENSES/MIT.txt`).
- Standardized `AGENTS.md` developer and agent workflow guidelines.
- `--transport streamable-http` and `--transport sse`, with `--host` and
  `--port`. Streamable HTTP serves both current protocol revisions
  (2026-07-28 stateless with `server/discover`, and 2025-11-25 with the
  `initialize` handshake) on one endpoint and streams responses as
  server-sent events; `sse` serves the older HTTP+SSE transport. stdio
  stays the default and is unchanged, and so is the authenticated
  `--transport http` with `--bind`. `--version` prints the version.
  ADR 0001 records the decision.
- Governance parity with the suite: `ARCHITECTURE.md`, `RELEASING.md`,
  `CITATION.cff`, `DCO.txt` with a Developer Certificate of Origin check
  on every pull request, and `docs/adr/`.

### Fixed

- `classify_entry` sent a sampling request to any client and waited for
  an answer that a client without the sampling capability never gives,
  so the call hung until the caller's timeout. The tool now asks the
  session whether the client declared `sampling` at `initialize` and
  returns the documented `{"error": ...}` envelope at once when it did
  not. Found by scout's execution check over streamable HTTP.
- The Glama and MCP-registry manifests (`glama.json`, `server.json`) named a
  release several versions old, so the directory listings advertised a stale
  install; both are stamped to the shipped version and a CI job now fails
  when they, the package version and the changelog disagree.

## [0.0.20] - 2026-08-29

Documents `search_rulebook_vector`, which was registered and absent from
the README entirely, and aligns the `camt053` suite on one version.

### Added

- A **Rulebook search** section in the README and
  `docs/vector-search.md` covering `search_rulebook_vector`: what it is
  for, that retrieval is a deterministic lexical-vector cosine search
  rather than a neural embedding model, that only the curated clause
  summaries are indexed, and the two install requirements — the
  `[vector]` extra and a CPython built with loadable SQLite extension
  support.
- `tests/test_readme_documents_every_tool.py`, which fails when a
  registered tool is missing from the README, when a documented tool no
  longer exists, or when the stated tool count is wrong. All three
  conditions were live: two tools were undocumented and the count was
  out by two.
- `scripts/check_suite_consistency.py` and a scheduled `Suite
  Consistency` workflow comparing this tree and every published member
  of the suite against PyPI.

### Fixed

- `detect_statement_anomalies` was also registered and undocumented. It
  is now listed.
- The suite table said 22 MCP tools; the server registers 24.

### Changed

- Version aligned to `0.0.20` across all six `camt053` packages, which
  had drifted to 0.0.18, 0.0.18, 0.0.19, 0.0.18, 0.0.16 and 0.0.16.

## [0.0.19] - 2026-08-29

Tests on **Python 3.13 and 3.14**, and stops vector search from crashing
on interpreters that cannot load SQLite extensions.

### Added

- CI now runs the suite on Python 3.13 and 3.14 alongside 3.10-3.12.
  The supported floor is unchanged: `python = ">=3.10,<4.0"`.
- `VectorSearchUnavailable`, a base class for the two environmental
  reasons `search_rulebook_vector` cannot run, so a caller can handle
  both with one `except` clause.
- `VectorExtensionUnsupported`, raised when the interpreter was built
  without `--enable-loadable-sqlite-extensions`.

### Fixed

- `search_rulebook_vector` raised a bare `AttributeError` from inside
  the index build on a CPython compiled without loadable SQLite
  extension support -- the python.org macOS installers and several
  distribution packages ship it disabled, so `sqlite-vec` installs
  cleanly and still cannot be loaded. The tool now returns the same
  kind of actionable error string it already returned for a missing
  `[vector]` extra, naming the build flag to look for.
- The vector tests that need a live index now skip on such an
  interpreter instead of failing, matching the existing
  `importorskip` treatment of a missing `sqlite-vec`.

## [0.0.18] - 2026-08-28

Brings this repository onto the **suite conformance gate**.

### Added

- **`tests/test_suite_conformance.py`** — 33 invariants shared by every
  repository in the suite, vendored from one canonical copy and checksummed
  by its own test. Editing the local copy fails by design, so no repository
  can quietly weaken a shared gate.

- **`benches/bench_tool_dispatch.py`** — what the MCP layer costs on top of
  the library it wraps.

  Two numbers: the **dispatch floor** (`list_message_types`, which touches no
  XML, so whatever it costs is pure shell — currently well under a
  microsecond), and **`us/entry` for `parse_statement` across document
  sizes**. Flat `us/entry` means the shell adds no per-byte cost on top of
  the parser. `camt053_mcp.auditing` truncates argument previews at 256
  characters precisely so a 5 MB statement never reaches the audit log; a
  regression there would show up here as `us/entry` climbing with size while
  every unit test carried on passing.

  It asserts no timing threshold — wall-clock is not comparable between
  machines — but CI runs `--quick`, so a benchmark that stops compiling
  fails the build rather than rotting.

### Changed

- CI lints and formats `benches/` and `tests/` alongside the package, and
  runs the benchmark.
- `tomli` (on 3.10) and `packaging` are declared dev dependencies. The
  conformance gate parses `pyproject.toml`, and both had been relied on
  transitively via pytest. A gate that silently stops running is worse than
  no gate.
- `tests/test_suite_conformance.py` is excluded from black. It is generated,
  and the suite uses three different line lengths.

## [0.0.17] - 2026-08-28

Suite release with `camt053` 0.0.17, which moves to **xmlschema 4**. No
functional change in this package.

### Changed

- **The `camt053` floor moves to `>=0.0.17`.** 0.0.17 is the first
  release built against `xmlschema >=4.3.2`. The floor has to move with
  it, because a resolver left free to pick 0.0.16 would install
  xmlschema 3 alongside packages that now need 4, and the conflict would
  surface at import rather than at install.

- **Supported version line moves to 0.0.17** in `SECURITY.md`.

## [0.0.16] - 2026-08-21

Suite release with `camt053` 0.0.16. No functional change in this
package.

### Changed

- **Version aligned to the suite.** Every package in the `camt053`
  suite now ships the same number, so there is no compatibility table to
  consult. See `camt053.suite`, which a daily job checks against PyPI.

- **The `camt053` floor moves to `>=0.0.16`,** from `>=0.0.6`. That
  floor had not been revisited in nine releases — it still resolved, so
  nothing ever complained about it.

## [0.0.14] - 2026-07-16

The **production-auth and observability** cut: OAuth 2.1
resource-server auth (RFC 9728) on the HTTP transport with the static
bearer demoted to an explicit dev-mode fallback, Prometheus metrics on
the MCP layer, tamper-evident audit unification with the core
library's HMAC hash-chain, and a real-HTTP load benchmark suite.

### Added

- **OAuth 2.1 resource-server auth (RFC 9728).** New
  `camt053_mcp.oauth` module: bearer JWTs are validated against
  `CAMT053_MCP_OAUTH_ISSUER` / `CAMT053_MCP_OAUTH_AUDIENCE` (the
  RFC 8707 canonical resource URI) — signature via a cached JWKS
  (`CAMT053_MCP_OAUTH_JWKS_URL`, default
  `<issuer>/.well-known/jwks.json`), `iss`, `aud`, `exp`/`nbf` (30 s
  leeway), and optional scope gating
  (`CAMT053_MCP_OAUTH_SCOPES`, e.g. `camt053:read`). Failures are
  `401` (`403 insufficient_scope`) with a `WWW-Authenticate`
  challenge carrying `resource_metadata`, and the RFC 9728
  protected-resource metadata document is served unauthenticated on
  `GET /.well-known/oauth-protected-resource` (bare and
  audience-derived paths). Verification algorithms come from the
  JWKS key, never the token header, so `alg`-confusion downgrades
  are structurally impossible. Partial OAuth config refuses to
  start. `pyjwt[crypto]` and `httpx` (both previously transitive)
  are now explicit dependencies.
- **Static bearer is now explicit dev-mode.** `CAMT053_MCP_TOKEN`
  still works exactly as before but logs a DEV-MODE warning at
  startup; when both OAuth and the static token are configured,
  OAuth wins and the ignored token is logged. Starting with neither
  still refuses (unchanged).
- **Prometheus observability** (`camt053_mcp.observability`, new
  `prometheus-client` dependency): `mcp_http_requests_total`
  {path,status} (outermost middleware, auth rejections included,
  path labels folded to a bounded set),
  `mcp_tool_invocations_total`{tool,outcome} and
  `mcp_tool_latency_seconds`{tool} (idempotent wrapper around the
  FastMCP tool dispatcher), and `mcp_auth_failures_total`{reason}.
  `GET /metrics` serves the exposition format. Access policy:
  `/metrics` and `/.well-known/*` are exempt from auth (RFC 9728
  metadata must be anonymous; metrics expose only aggregate
  counters) — block `/metrics` at the reverse proxy if that is too
  much surface.
- **Tamper-evident audit chain.** With `CAMT053_AUDIT_HMAC_KEY` set,
  every audit record is appended to the core library's
  `camt053.audit.HashChain` and the logged line is the chain event
  (sequence, prev_hash, hmac, payload), verifiable end-to-end with
  `camt053.audit.verify_chain`; a tampered line breaks verification
  and key rotation starts a fresh chain. Key unset: plain
  attribution records, byte-identical to before.
- **Session-to-args audit linkage.** Every MCP tool invocation logs
  a `tool.invoked` record carrying the streamable-HTTP session id,
  JSON-RPC request id, tool name, tenant scope, outcome, and the
  call arguments redacted with the core library's
  `camt053.logging` rules (recursively, lists included) and
  truncated to a bounded preview.
- **Load benchmarks.** `bench/load_test.py` (asyncio + httpx against
  the real server subprocess; session-reuse ON/OFF modes; RPS,
  p50/p95/p99, error rate, server RSS) and `bench/k6/mcp_load.js`
  (same scenarios for k6, NFR latency thresholds). Results and an
  honest NFR-tier comparison in `docs/BENCHMARKS.md`: ~299 RPS at
  100 concurrent sessions (reuse), zero errors up to 1 000
  concurrent sessions, ~2.4× throughput win for session reuse.
  `bench/` stays outside the pytest/coverage gates.

### Changed

- **Version** — suite-wide lockstep bump to `0.0.14` across
  `pyproject.toml`, `camt053_mcp/__init__.py`, `server.json`,
  `glama.json`, and the README, keeping the camt053 suite's releases
  in step with the core `camt053` 0.0.14 release.
- **Dependencies** — `camt053` 0.0.13 → 0.0.14 in `poetry.lock`, the
  hash-pinned `requirements/{fuzz,lint,test}.txt` CI pins, and the
  Dockerfile's default `CAMT053_PIP_SPEC` (the mt940/mt942 loaders
  stay at 0.0.13 — no newer releases yet).
- `docs/quickstart.md`'s HTTP-deployment section now covers OAuth
  configuration, the dev-mode warning, `/metrics`, and the audit
  chain.

### Security

- **click bumped 8.1.7 → 8.4.2** (PYSEC-2026-2132 / CVE-2026-7246) by
  updating `camt053` / `camt053-loader-mt940` / `camt053-loader-mt942`
  to 0.0.13 in `poetry.lock` and the hash-pinned
  `requirements/{test,lint,fuzz}.txt` CI pins (markupsafe follows to
  3.0.3).
- **Dependency pinning hardened** (OpenSSF Scorecard
  Pinned-Dependencies): `publish-mcp.yml` and `mcp-inspect.yml` now
  SHA-pin `actions/checkout`, `actions/setup-python`, and
  `actions/setup-node`; the `Dockerfile` pins both `python:3.12-slim`
  stages to the same digest, pins the default `CAMT053_PIP_SPEC`
  (`camt053==0.0.14` after the lockstep bump above), and the unpinned
  `pip install --upgrade pip`
  self-upgrades were dropped from `mcp-inspect.yml` and the
  `Dockerfile`.

### Removed

- `.github/workflows/mcp-registry.yml`: duplicated
  `publish-mcp.yml`, which already publishes `server.json` to the
  official MCP registry on every `v*.*.*` tag push; the duplicate
  dispatch failed with "cannot publish duplicate version".

## [0.0.13] - 2026-07-16

The **multi-tenant transport** cut. Ships D7 (#42, spun off #17): an
opt-in streamable-HTTP transport with mandatory bearer-token auth and
per-request tenant scoping, so one shared server instance can serve
several agents, teams, or tenant accounts — while the stdio default
stays exactly as it was. Also folds the open dependabot bumps, adds a
load/stress suite, and aligns the version across the camt053 suite.

### Added

- **HTTP transport (D7).** New `--transport=stdio|http` CLI flag
  (stdio remains the default; bare `camt053-mcp` is unchanged and
  needs no token) and `--bind HOST:PORT` option (default
  `127.0.0.1:8080`, loopback-only so wider exposure is an explicit
  opt-in). `--transport=http` serves MCP streamable HTTP at
  `http://HOST:PORT/mcp` via FastMCP + uvicorn.
- **Bearer-token middleware.** The new `camt053_mcp.transport` module
  wraps the streamable-HTTP app in a pure-ASGI `BearerTokenMiddleware`:
  every HTTP request must carry `Authorization: Bearer` matching the
  `CAMT053_MCP_TOKEN` environment variable (constant-time compare);
  missing/wrong credentials are rejected `401` with
  `WWW-Authenticate: Bearer` before reaching the MCP session manager,
  and the server refuses to start over HTTP without a token.
- **`Camt053-Account` tenant scoping.** HTTP callers may name their
  tenant/account scope per request; the header is forwarded into
  tool-visible context (`camt053_mcp.transport.current_tenant(ctx)`)
  and echoed by the new **`get_tenant_context` tool** — bringing the
  server to 22 tools.
- **Audit attribution.** Structured JSON audit records on the
  `camt053_mcp.audit` logger, every one carrying the service name
  (`camt053-mcp`) and the tenant scope, for authorized and rejected
  requests alike, so multi-tenant calls stay attributable.
- **Load/stress suite** (`tests/test_stress.py`, marker `stress`,
  excluded from the default coverage-gated run like the core repo's):
  32-worker × 400-call sustained-concurrency scenario over the hot
  tools (zero errors, bounded p95), a 200-iteration tracemalloc soak
  (bounded heap growth), and 8 parallel authenticated HTTP sessions
  with per-session tenant attribution.
- **Docs.** 'Multi-tenant HTTP deployment' section in
  `docs/quickstart.md` and a new `docs/deployment-cookbook.md` (HTTP
  service, systemd + nginx TLS, container recipes).

### Changed

- **Dependabot folds.** All three open dependabot PRs applied: #70
  python-dependencies group (mypy 2.1.0 → 2.3.0, ruff 0.15.20 →
  0.15.21), #69 github-actions group (6 SHA-pinned action bumps:
  codeql v4, checkout v7, setup-python v6, setup-node v6), #68
  clusterfuzzlite `base-builder-python` digest `6768b69` → `8d46cb5`.
- **Version alignment.** `0.0.13` across `pyproject.toml`,
  `camt053_mcp/__init__.py`, `server.json`, `glama.json`, and the
  README, keeping the camt053 suite's releases in step.

## [0.0.12] - 2026-07-12

The **intraday-migration** cut. Extends the Phase-1 wedge for the
November 2028 retirement of the SWIFT MT94x family to the intraday
sibling of MT940, letting agents lift raw MT942 *Interim Transaction
Report* text into the ISO 20022 camt.052 world the rest of the server
already speaks.

### Added

- **`convert_mt942` tool.** Parses raw legacy SWIFT MT942 interim
  transaction report text and returns the equivalent camt.052
  (Bank-to-Customer Account **Report**) structure as JSON-serialisable
  data, in the same shape `parse_statement` produces (group header plus
  statements, each with its account, balances, and entries). Where
  `convert_mt940_to_camt053` maps end-of-day MT940 to camt.053, this
  maps intraday MT942 to camt.052 (`message_type` `camt.052.001.08`). A
  thin wrapper over the `camt053-loader-mt942` library's `parse_mt942`
  — no MT grammar is reimplemented — with the loader's `ParsedDocument`
  serialised via the same `to_dict()` the other parse tools use, so
  downstream tools (`list_entries`, `filter_entries`, `classify_entry`,
  `export_journal`) work on the result unchanged. Documented model
  limitation: the camt.053-oriented typed model has no native
  floor-limit (`<Lmt>`) or transaction-summary (`<TxsSummry>`) field, so
  `:34F:` floor limits surface as `FLIMD` / `FLIMC` balances and `:90D:`
  / `:90C:` entry-count summaries as `SUMD:<count>` / `SUMC:<count>`
  balances (see the loader's README). On a parse failure it returns an
  `{"error": ...}` payload, matching the server's convention. No file
  I/O. This brings the server to 21 tools.

### Changed

- **New runtime dependency** `camt053-loader-mt942 >= 0.0.1`, added to
  `pyproject.toml` and the hash-pinned `requirements/test.txt` /
  `requirements/lint.txt` / `requirements/fuzz.txt` so CI resolves,
  type-checks, and fuzzes it.

## [0.0.11] - 2026-07-12

The **legacy-migration** cut. Adds a Phase-1 wedge for the November 2028
retirement of SWIFT MT940 customer statements, letting agents lift raw
MT940 text into the ISO 20022 camt.053 world the rest of the server
already speaks.

### Added

- **`convert_mt940_to_camt053` tool.** Parses raw legacy SWIFT MT940
  statement text and returns the equivalent camt.053 structure as
  JSON-serialisable data, in the same shape `parse_statement` produces
  (group header plus statements, each with its account, balances, and
  entries). A thin wrapper over the `camt053-loader-mt940` library's
  `parse_mt940` — no MT grammar is reimplemented — with the loader's
  `ParsedDocument` serialised via the same `to_dict()` the other parse
  tools use, so downstream tools (`list_entries`, `filter_entries`,
  `classify_entry`, `export_journal`) work on the result unchanged. On a
  parse failure it returns an `{"error": ...}` payload, matching the
  server's convention. No file I/O. This brings the server to 20 tools.

### Changed

- **New runtime dependency** `camt053-loader-mt940 >= 0.0.9`, added to
  `pyproject.toml` and the hash-pinned `requirements/test.txt` /
  `requirements/lint.txt` so CI resolves and type-checks it.

## [0.0.10] - 2026-07-02

The **discoverability** cut. Registers `camt053-mcp` with the official
Model Context Protocol Registry, adds MCP-spec conformance CI, and
positions the server as part of the ISO 20022 MCP Suite. No functional
or API changes.

### Added

- **Official MCP Registry integration.** `camt053-mcp` is now
  registered with the official Model Context Protocol Registry
  (`registry.modelcontextprotocol.io`) as
  `io.github.sebastienrousseau/camt053-mcp`. A new `server.json` at
  the repo root provides the registry metadata (PyPI package
  identifier, stdio transport), and the README carries an
  `mcp-name: io.github.sebastienrousseau/camt053-mcp` marker that the
  registry uses to verify PyPI package ownership.
- **Auto-publish workflow** (`.github/workflows/publish-mcp.yml`).
  Authenticates to the MCP Registry via GitHub OIDC (no secrets
  required) on every `v*.*.*` tag push, syncs the tag version into
  `server.json`, and runs `mcp-publisher publish`. Registry metadata
  now stays in lockstep with each PyPI release automatically.
- **Protocol conformance CI** (`.github/workflows/mcp-inspect.yml`).
  Runs `@modelcontextprotocol/inspector --cli` against `tools/list`,
  `resources/list`, and `prompts/list` on every push and PR.
  Continuous validation of MCP protocol conformance across all 19
  tools, 3 resources, and 4 prompts.
- **Suite discoverability.** The README now cross-links the sibling
  banking MCP servers under a "Related MCP Servers" section,
  positioning `camt053-mcp` as part of the ISO 20022 MCP Suite
  alongside `pain001-mcp`, `bankstatementparser-mcp`, `acmt001-mcp`,
  and `noyalib-mcp`.

### Changed

- GitHub repository description and topics refreshed: description now
  positions the server as part of the ISO 20022 MCP Suite (with
  CBPR+/HVPS+ readiness noted); topics extended with `mcp-server`,
  `financial-services`, `iso-20022`, `stdio`, `claude-desktop`, and
  `cbpr-plus`.
- **Glama manifest version resynced** — `glama.json` was stale at
  `0.0.6`; now bumped to `0.0.10` to match the release.

### No functional / API changes

- Same 19 MCP tools, 3 resources, and 4 prompts as v0.0.9. This
  release is metadata, CI, and discoverability only.

## [0.0.9] - 2026-06-27

### Changed

- **Version** — suite-wide lockstep bump to `0.0.9`. No functional changes.

## [0.0.8] - 2026-06-26

### Changed

- **Version** — suite-wide lockstep bump to `0.0.8`. No functional changes.

## [0.0.7] - 2026-06-26

### Changed

- **Version** — suite-wide lockstep bump to `0.0.7` to keep all `camt053`
  packages on the same version. No functional changes to the MCP server.

### Fixed

- **Type annotation** — annotated the `ctx` parameter of `classify_entry`
  (mypy `no-untyped-def`).
- **Test coverage** — restored 100% coverage with a test for the
  entry-level error path in `export_journal.export`.

## [0.0.6] - 2026-06-22

### Added

- **`check_cbpr_readiness` MCP tool** that wraps
  `camt053.compliance.check_cbpr_readiness` and reports whether an
  incoming camt.05x statement will pass the coordinated CBPR+ /
  Fedwire / CHAPS / T2 cutover on **14-16 November 2026**. Detects
  unstructured-only postal addresses (`AdrLine` without `TwnNm` +
  `Ctry`, the Nov 2026 reject case) and schema-version drift (.02-.07
  deprecated; .08 / .13 current). Returns a structured report with
  `cbpr_ready: bool`, per-issue XPath-style paths, severities, stable
  codes, and an address-classification summary.
- **`get_cbpr_cutover_date` MCP tool** returning the canonical
  cutover date (`2026-11-16`) so agents can quote it directly without
  having to call a readiness check first.

Total tools: **13** (up from 11). Part of the v0.0.6 batch tracked in
[#17](https://github.com/sebastienrousseau/camt053-mcp/issues/17).

## [0.0.5] - 2026-06-19

### Added

- `validate_statement` MCP tool that validates an incoming camt.05x statement
  against its XSD schema and reports `{"valid", "message_type", "errors"}`,
  delegating to `camt053.services.validate_statement` (#3)

### Fixed

- Repointed the broken `https://camt053.com` links (website link and docs
  badge/URL) and the `pyproject.toml` `homepage` to the GitHub Pages site
  `https://sebastienrousseau.github.io/camt053/` (#4)

## [0.0.4] - 2026-06-19

### Added

- Security policy (`SECURITY.md`) documenting supported versions, private
  vulnerability reporting via GitHub Security Advisories, the response timeline,
  and the scope of the camt053-mcp server
- Dependabot configuration covering the `pip` and `github-actions` ecosystems,
  with weekly grouped updates
- Weekly CodeQL scanning workflow (`security-and-quality` queries) running on
  push, pull request, and a Monday schedule
- Bandit security-scan CI job (`Security Scan`) running `bandit -r camt053_mcp/`
- GitHub issue templates (bug report and feature request) and a pull-request
  template
- A `CODEOWNERS` file assigning default review ownership

## [0.0.3] - 2026-06-19

### Fixed

- `camt053_mcp.__version__` now matches the published package version (it was
  still `0.0.1` while `pyproject.toml` declared `0.0.2`). Both now read `0.0.3`.
- Added a version-consistency test that parses `version` out of `pyproject.toml`
  and asserts it equals `camt053_mcp.__version__`, guarding against future drift.

[0.0.9]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.9
[0.0.8]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.8
[0.0.7]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.7
[0.0.6]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.6
[0.0.5]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.5
[0.0.4]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.3

## [0.0.2] - 2026-06-18

### Added

- `list_entries` MCP tool — list every entry across all of a statement's
  statements (#4)
- Optional `offset` / `limit` pagination on `list_entries` and `filter_entries`:
  when `limit` is given the tools return a `{"total", "offset", "limit",
  "entries"}` envelope; when omitted they return the full list unchanged, so
  existing callers are unaffected. A negative `offset` or `limit` returns an
  `{"error": ...}` payload (#4)
- `reversal_preview` FastMCP prompt — a parameterised (`reason_code`, default
  `AC04`) four-step template guiding an agent to parse the statement, preview
  the matching entries via `filter_entries`, confirm, then call
  `generate_reversal` (#4)
- MCP resources giving agents read-only reference context (#3):
  - `camt053://return-reasons` — the ISO external return-reason catalog
    (`{"code", "name"}` list, from `services.list_return_reasons`)
  - `camt053://message-types` — the supported camt.05x message types
    (`{"message_type", "name"}` list, from `services.list_message_types`)

### Deferred

- `validate_statement` MCP tool (#3) — deferred to a later release because it
  depends on a `camt053.services.validate_statement` core API that ships with
  `camt053` 0.0.2 (not yet released)

[0.0.2]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.2

## [0.0.1] - 2026-06-16

### Added

- Initial release of `camt053-mcp`, a Model Context Protocol (MCP) server that
  exposes the [`camt053`](https://github.com/sebastienrousseau/camt053) ISO
  20022 camt.05x Bank Statement library as tools for AI agents and assistants
- `camt053-mcp` console script that runs the FastMCP server over stdio
- Nine MCP tools, all delegating to the shared `camt053.services` facade so they
  behave identically to the CLI and REST API:
  - `list_message_types` — list the 3 supported camt.05x message types
  - `list_return_reasons` — list the ISO external return reason codes
  - `get_required_fields` — required input fields for a message type
  - `get_input_schema` — full input JSON Schema for a message type
  - `validate_records` — validate flat records against a message type
  - `validate_identifier` — validate an IBAN, BIC, or LEI
  - `parse_statement` — parse an incoming camt.05x statement into data
  - `filter_entries` — return entries carrying a given return reason code
  - `generate_reversal` — generate a validated reversing-entry XML document
- Graceful error handling: tools return an `{"error": ...}` payload on a
  `ValueError` or `Camt053Error` rather than raising
- Python 3.10+ support; depends on `camt053` (>=0.0.1) and `mcp` (>=1.2)
- Runnable example (`examples/mcp_tools.py`) invoking the tools in-process

[Unreleased]: https://github.com/sebastienrousseau/camt053-mcp/compare/v0.0.24...HEAD
[0.0.26]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.26
[0.0.25]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.25
[0.0.24]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.24
[0.0.23]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.23
[0.0.22]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.22
[0.0.21]: https://github.com/sebastienrousseau/camt053-mcp/releases/tag/v0.0.21
