# Technical Specification

# 1. Introduction

## 1.1 Executive Summary

`quote-app` is a small Python web application, version `0.1.0`, built on FastAPI. It serves one server-rendered landing page that displays a single quotation attributed to Viktor Frankl, plus a health endpoint for liveness checks. The complete product is three source files and two manifests: `app/main.py` (23 lines, the only executable module), `app/templates/index.html` (18 lines of static HTML), `app/static/style.css` (47 lines of hand-written CSS, dark "quote card" theme), `pyproject.toml` and `requirements.txt`. The application holds no database, no user accounts, no session state, no configuration files, no background jobs and no external service calls; every response is either a fixed template render, a fixed JSON literal, or a file read from disk.

**Product identity at a glance** (`pyproject.toml`, `app/main.py`)

| Attribute | Value | Source |
|---|---|---|
| Distribution name / version | `quote-app` / `0.1.0` | `pyproject.toml` lines 2-3 |
| Runtime requirement | Python `>=3.10` | `pyproject.toml` line 5 |
| Framework / server | `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0` | `pyproject.toml` lines 6-10 |
| Published surface | `GET /` (HTML), `GET /health` (JSON), `/static/*` (CSS) | `app/main.py` lines 13-23 |
| Durable state | None — no database, ORM, cache or filesystem writes | `app/main.py` (whole module) |

**Core business problem.** The repository states no business driver, market segment, customer or financial objective anywhere — not in `README.md`, not in `pyproject.toml`, and not in the code. What the artifacts do establish is a narrower, engineering-level problem: expose a single, fully styled quotation page over HTTP, with no runtime dependency on a datastore, an API, or a template-time data source, while remaining trivially startable and probe-able. `README.md` line 3 states the intent in one sentence ("FastAPI app — landing page shows Viktor Frankl quote"), and `app/templates/index.html` contains no Jinja2 expression, loop, conditional or include, so the page is invariant across requests. The quotation itself is hard-coded markup at `app/templates/index.html` lines 13-15. In practical terms the artifact functions as a minimal reference implementation of a FastAPI + Jinja2 + static-asset landing page, not as a transactional business system.

**Key stakeholders and users** (`README.md`, `app/main.py`, `app/static/style.css`)

| Stakeholder | Relationship to the system | Evidence |
|---|---|---|
| Anonymous web visitors | The only direct end users; receive the rendered page and its stylesheet. No authentication, identity or personalisation exists. | `app/main.py` lines 16-18; `index.html` line 7 |
| Application maintainers | Install dependencies and run `uvicorn app.main:app`; own the two-route surface and the single template. | `README.md` lines 5-11 |
| Operators / deployment owners | Rely on `GET /health` returning `{"status": "ok"}` for liveness probes and uptime monitors; the endpoint performs no I/O. | `app/main.py` lines 21-23 |
| Design / content reviewers | Change the quotation or the theme; the palette is centralised in five `:root` tokens, so re-theming does not require touching markup. | `style.css` lines 1-7 |

A fourth group interacts with the repository but not with the web application: readers of the three namespace-less C# files at the repository root (`TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs`), which demonstrate and remediate a second-order SQL injection. Section 1.3 records that these files are outside the application's scope.

**Expected business impact and value proposition.** No target metric, SLA, revenue expectation or adoption goal is recorded in the repository, so impact can only be described as the concrete properties the code guarantees:

- **Near-zero deployment surface.** Three declared dependencies, no migration step, no secret or environment variable, no writable volume. Startup reaches "Application startup complete" with no initialisation work beyond building the ASGI app and mounting `/static`.
- **Path-independent asset loading.** `BASE_DIR = Path(__file__).resolve().parent` (`app/main.py` line 10) anchors the template and static directories to the package location, so the service behaves identically regardless of the process working directory.
- **Probe-friendly operation.** `GET /health` answers a constant payload without touching a dependency, which keeps liveness signal separate from CSS or template integrity.
- **Cheap re-theming and re-content.** Visual change is confined to five custom properties (`--bg`, `--card`, `--text`, `--muted`, `--accent`); content change is a single `<blockquote>` block.
- **Auditable behaviour.** The whole request path fits in one 23-line module, and a local run confirms exactly four observable responses: `/` → 200 `text/html`, `/health` → 200 `application/json`, `/static/style.css` → 200 `text/css`, and any other path → 404.

The value proposition is therefore fitness for use as a demonstrator, template or smoke-test target for the FastAPI stack, delivered with a surface small enough to be reviewed end to end.

## 1.2 System Overview

### 1.2.1 Project Context

**Business context and market positioning.** The checkout records no market segment, competitor, customer segment or commercial model. What it does record is an engineering demonstrator: `README.md` line 3 describes the product as a "FastAPI app — landing page shows Viktor Frankl quote", `pyproject.toml` line 4 repeats it ("FastAPI app with inspiring quote landing page"), and the newest commit on `main` (subject `New Web project`) introduces the entire Python application at once, together with a 22-line README that covers only installation, run command and file layout. Against that, the checkout also carries a deliberately vulnerable C# SQL-injection sample and its xUnit test file at the repository root, added by an earlier commit (`Add C# nested dynamic SQL injection test case`), and two further remote branches that exist only as test fixtures (`python-cve`, holding `tenant_store.py`, `tenant_store_fixed.py` and `test_second_order_injection.py`; and `test-blitzyignore`, holding a 654-file generated Python tree under `services/` and `zz_generated/`). The repository therefore behaves as a small multi-purpose sample workspace whose shipped application is the FastAPI quote page; it occupies no market position that the artifacts state or imply.

**Current system limitations (replacement analysis).** Nothing in the checkout indicates that `quote-app` replaces or upgrades an earlier system: there is no migration code, no compatibility layer, no deprecated module, no changelog and no version history beyond `0.1.0`. The limitations that do exist are intrinsic to the current design and are stated here as facts of the implementation, not as deficiencies:

| Limitation | Consequence | Evidence |
|---|---|---|
| No persistence layer or configuration module | Content cannot change without editing and redeploying the template | `app/main.py` (whole file); no config file in checkout |
| No authentication, session or identity mechanism | Every visitor sees the same page; no per-user behaviour is possible | `app/main.py` lines 16-23 |
| No application logging, metrics or tracing | Observability is limited to uvicorn's access log and the binary `/health` signal | `app/main.py`; no logging setup or telemetry dependency |
| Template contains no Jinja2 syntax | FastAPI's dependency on `jinja2` is exercised only as a renderer of static markup | `app/templates/index.html` lines 1-18 |
| Dependency constraints are lower bounds only | Installed versions float; a local install resolved fastapi 0.168.2 / starlette 1.10.0 / uvicorn 0.58.0 / jinja2 3.1.6 | `pyproject.toml` lines 6-10; `requirements.txt` lines 1-3 |

**Integration with the existing enterprise landscape.** The application has no outbound integrations. The only import statements in the entire Python codebase are `pathlib.Path` and four FastAPI modules (`app/main.py` lines 1-6); there is no HTTP client, database driver, message broker, cache client, identity provider or secret manager anywhere in the checkout. Integration is inbound-only, over plain HTTP, on the three published surfaces documented in section 1.2.2.

### 1.2.2 High-Level Description

**Primary system capabilities.**

| Capability | Behaviour | Evidence |
|---|---|---|
| Landing page rendering | `GET /` returns the Jinja2-rendered `index.html` as `text/html`; verified local response: 200, 518 bytes | `app/main.py` lines 16-18; `app/templates/index.html` |
| Static asset delivery | `/static` is mounted with Starlette `StaticFiles`; `GET /static/style.css` verified 200 `text/css`, 1046 bytes | `app/main.py` line 13 |
| Liveness reporting | `GET /health` returns the constant `{"status": "ok"}` as `application/json`, performing no I/O | `app/main.py` lines 21-23 |
| Schema publication | FastAPI generates an OpenAPI 3.1.0 document listing exactly `/` and `/health`, titled "Quote App" version "0.1.0" | Observed at `/openapi.json` on a local run |
| Themed presentation | Dark card layout driven by five CSS custom properties, fluid typography via `clamp(22px, 4vw, 30px)`, script-free centring via CSS Grid | `app/static/style.css` lines 1-47 |

**Major system components.** The runtime decomposes into one ASGI application object and three collaborators, all instantiated at import time in `app/main.py`.

```mermaid
flowchart LR
  Client["Browser or uptime probe"]
  subgraph ASGI["uvicorn process hosting app.main"]
    AppObj["FastAPI app<br/>title Quote App, version 0.1.0"]
    IndexHandler["index handler<br/>GET /"]
    HealthHandler["health handler<br/>GET /health"]
    StaticMount["StaticFiles mount<br/>/static"]
    JinjaEnv["Jinja2Templates<br/>directory = BASE_DIR/templates"]
    Assets[("index.html<br/>style.css")]
  end
  Client -->|GET /| AppObj
  Client -->|GET /health| AppObj
  Client -->|GET /static/style.css| AppObj
  AppObj --> IndexHandler
  AppObj --> HealthHandler
  AppObj --> StaticMount
  IndexHandler --> JinjaEnv
  JinjaEnv --> Assets
  StaticMount --> Assets
  HealthHandler -->|JSON status ok| Client
  IndexHandler -->|rendered HTML| Client
```

| Component | Definition site | Responsibility |
|---|---|---|
| `app` (FastAPI instance) | `app/main.py` line 8 | Single ASGI object; owns routing, the static mount and the generated schema |
| `BASE_DIR` | `app/main.py` line 10 | Resolves the package directory from `__file__` so asset paths ignore the working directory |
| `templates` (`Jinja2Templates`) | `app/main.py` line 11 | Loads and renders `index.html` on each request to `/` |
| `StaticFiles` mount | `app/main.py` line 13 | Serves `app/static` under the `/static` prefix |
| `index`, `health` handlers | `app/main.py` lines 16-23 | The two async route handlers; the only application logic |
| `index.html`, `style.css` | `app/templates/`, `app/static/` | All user-visible content and styling |

**Core technical approach.** A single-module, import-time-wired ASGI service: `uvicorn` resolves `app.main:app`, executing the module top to bottom, which constructs the FastAPI object, builds the Jinja2 environment from the `__file__`-anchored `BASE_DIR`, and mounts the static directory. Handlers are `async def` coroutines; `index` relies on FastAPI's injection of `Request` and returns `templates.TemplateResponse(request, "index.html")`, the request-first signature of modern Starlette, so the rendered document is produced per request from a template containing no dynamic expressions. Data flow is one-directional and has no state: request in, template render or constant literal out. There is no dependency-injection graph, no middleware, no startup or shutdown hook, no error handler and no serialisation model — the `{"status": "ok"}` literal is returned as a plain dictionary and encoded by FastAPI's default JSON response. On the client side the approach is equally minimal: static HTML5 with a responsive viewport meta tag, one stylesheet link, no JavaScript, no web fonts and no images, so the page requires no build step and no second network round trip beyond the CSS file.

### 1.2.3 Success Criteria

**Measurable objectives.** The repository defines no formal objectives. There is no test suite for the Python application (no `tests/` directory, no pytest configuration, no test dependency in `pyproject.toml`), no CI configuration, no SLA, SLO, error-budget target or performance benchmark, and no acceptance criteria document. The only executable checks in the checkout belong to the unrelated C# sample (`TenantSchemaRepositoryTests.cs`, which documents `dotnet test` but has no `.csproj` in the repository). The objectives below are therefore derived from the code's observable contract and were each confirmed by starting the application locally, rather than taken from a stated requirement.

| ID | Verifiable objective | Observed verification |
|---|---|---|
| SC-1 | Startup succeeds with no datastore, secret or configuration file present | `Application startup complete` logged immediately after import |
| SC-2 | `GET /` returns 200 with `text/html` and the rendered quotation card | 200, `text/html; charset=utf-8`, 518 bytes |
| SC-3 | `GET /health` returns 200 with `application/json` and body `{"status":"ok"}` | 200, `application/json`, body matched |
| SC-4 | `GET /static/style.css` returns 200 with `text/css` | 200, `text/css; charset=utf-8`, 1046 bytes |
| SC-5 | Unrouted paths return 404 without application error | `GET /nope` → 404 |
| SC-6 | OpenAPI document exposes exactly the two application paths | `/openapi.json` lists `/` and `/health` only |
| SC-7 | Behaviour is independent of the process working directory | Paths built from `Path(__file__).resolve().parent` (`app/main.py` line 10) |

**Critical success factors.** Four conditions carry the whole system: (1) Python `>=3.10` as declared in `pyproject.toml` line 5; (2) resolvable `fastapi`, `uvicorn[standard]` and `jinja2` installations, since the constraints carry lower bounds but no pins; (3) the `templates/` and `static/` directories remaining siblings of `main.py`, because both are addressed relative to `BASE_DIR` and neither path has a fallback; and (4) the request-first `TemplateResponse(request, name)` calling convention matching the installed Starlette version. Loss of any one makes the landing page fail while `/health` would still answer 200 — a distinction operators should keep in mind, because the health endpoint does not assert template or asset availability.

**Key performance indicators.** No KPI is defined or instrumented: the application emits no metrics, timings or custom log lines, and the only operational signal it produces is uvicorn's access log plus the constant health payload. In the absence of defined indicators, the only measurements available from the running system are response status, content type and payload size for the three routes, as recorded in the SC table above.


## 1.3 Scope

### 1.3.1 In-Scope

**Must-have capabilities.** The application's scope is exactly what `app/main.py` wires and what the two asset files contain; nothing else executes.

| Capability | Scope statement | Implementation site |
|---|---|---|
| Importable `app` package | The package must remain importable so `app.main:app` resolves for uvicorn | `app/__init__.py` (empty marker) |
| Single landing page | One route renders one template containing one quotation and its attribution | `app/main.py` lines 16-18; `app/templates/index.html` lines 10-16 |
| Themed static asset | One hand-written stylesheet served under `/static`, referenced by the template | `app/main.py` line 13; `app/static/style.css` |
| Liveness endpoint | Constant JSON health payload, no dependency checks | `app/main.py` lines 21-23 |
| Runtime manifests | Declared Python floor and the three dependencies; uvicorn host/port defaults | `pyproject.toml`; `requirements.txt` |

**Primary user workflows.** Two workflows exist, and both are single-request paths:

1. **Visitor loads the landing page.** The browser issues `GET /`; the `index` handler renders `index.html` through Jinja2 and returns HTML; the browser then issues `GET /static/style.css` for the linked stylesheet and paints the centred dark card with the "Welcome" kicker, the quotation and the right-aligned attribution. There is no form, no link other than the stylesheet, no client-side script and therefore no second step the visitor can take.
2. **Operator or monitor probes liveness.** A probe issues `GET /health` and reads `{"status": "ok"}` with status 200. Because the handler performs no I/O, a 200 asserts only that the ASGI process is serving traffic — not that templates or static files are intact.

**Essential integrations.** None outward. The application makes no outbound network calls, opens no sockets to other services, reads no environment variables and no configuration files; its sole external contract is inbound HTTP. The only integration-relevant declarations are the deployment defaults in `pyproject.toml` lines 12-14 (`host = "0.0.0.0"`, `port = 8000`), which the README's run instructions override in practice by invoking `uvicorn app.main:app --reload`, binding `127.0.0.1:8000` and opening `http://localhost:8000`.

**Key technical requirements.**

| Requirement | Statement | Evidence |
|---|---|---|
| Interpreter | CPython `>=3.10`; verified running on 3.12.3 | `pyproject.toml` line 5 |
| Dependencies | `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`; no pins, no upper bounds, no lock file | `pyproject.toml` lines 6-10; `requirements.txt` |
| ASGI entry point | Import string `app.main:app` must resolve to the module-level `app` object | `app/main.py` line 8; `README.md` line 9 |
| Directory layout | `templates/` and `static/` must remain siblings of `main.py`, because both are resolved from `BASE_DIR` with no fallback | `app/main.py` lines 10-13 |
| Handler convention | `TemplateResponse(request, "index.html")` request-first signature must match the installed Starlette | `app/main.py` line 18 |

**System boundaries.** The boundary encloses one Python process and its three HTTP surfaces: `GET /`, `GET /health` and the `/static` mount (in practice the single file `style.css`). Inside the boundary: `app/main.py`, `app/__init__.py`, `app/templates/index.html`, `app/static/style.css`, `pyproject.toml` and `requirements.txt` — ten files in the checkout, six of them the product. Outside the boundary: the interpreter, the three third-party libraries, the ASGI server, the browser, and the HTTP network between them. No process, container, volume, datastore or queue is part of the system.

**User groups covered.** Anonymous, unauthenticated web visitors; application maintainers who install dependencies and start the process; operators and uptime monitors consuming `/health`; design or content reviewers editing the stylesheet tokens or the quotation. No other group is modelled — there are no accounts, roles, permissions or administrative personas in the code.

**Geographic and market coverage.** None is declared. The document is marked `lang="en"` (`index.html` line 2), contains a single English quotation, declares no locale handling, no translation resources, no currency, tax, regulatory or regional logic, and no time-zone handling. Coverage is therefore a single English-language presentation with no market segmentation.

**Data domains included.** Presentation content only: the fixed quotation text and its attribution, the fixed "Welcome" kicker, and the five colour tokens plus typographic rules that style them. The sole runtime data exchanged is the constant health payload `{"status": "ok"}`. There is no stored, personal, financial, telemetry or behavioural data of any kind — no filesystem write path exists in the application.

### 1.3.2 Out-of-Scope

**Explicitly excluded capabilities.** The following are absent and are outside the scope of the application as it stands; several are capabilities a reader might reasonably assume from the technology stack, so each is stated with the evidence of its absence.

| Excluded capability | Why it is out of scope | Evidence of absence |
|---|---|---|
| Authentication, accounts, sessions | No identity mechanism exists; every request is anonymous | `app/main.py` lines 16-23; no auth dependency |
| Persistence, ORM, database, cache | No driver, model, migration or connection anywhere in the product | Imports limited to `pathlib` and FastAPI modules (`app/main.py` lines 1-6) |
| Dynamic or managed content | Template contains no Jinja2 expressions, loops or conditionals and receives no context | `app/templates/index.html` lines 1-18 |
| JavaScript interactivity, forms, navigation | Page has no `<script>`, no form and no link except the stylesheet | `app/templates/index.html` line 7 |
| Multi-page structure or additional endpoints | Exactly two application routes exist | `/openapi.json` lists only `/` and `/health` |
| Internationalisation and localisation | Single English document, no translation resources | `app/templates/index.html` line 2 |
| Application logging, metrics, tracing | No logging configuration, no telemetry library, no custom log lines | `app/main.py`; `pyproject.toml` lines 6-10 |
| Test suite for the Python app | No `tests/` directory, no pytest configuration or dependency | Checkout holds ten files; none is a Python test |
| Build, packaging, CI/CD, containerisation | No `[build-system]`, no Dockerfile, no workflow files, no lock file | `pyproject.toml`; checkout inventory |
| Licence, authorship, support terms | No licence, authors or maintainer contact declared | `pyproject.toml`; `README.md` |
| Custom error pages or error middleware | Only Starlette's default 404 was observed for unrouted paths | `app/main.py`; verified `GET /nope` → 404 |

**Future phase considerations.** The repository records no roadmap, backlog or phase plan, so no future capability is committed. What can be said is where the code leaves seams: `app/__init__.py` is empty and is the place app-wide initialisation would go; `index.html` carries no placeholders, so serving a rotating or per-request quote would require the template to take a context object and the handler to pass one; and the absence of any configuration module means an externally supplied quote source would first require introducing configuration loading. Each of these is a change to be designed, not pending work already described in the repository.

**Integration points not covered.** No integration exists and none is stubbed: no relational database, no identity provider or SSO, no content management or CMS API, no CDN or asset pipeline, no message broker or job queue, no metrics or APM backend, and no outbound HTTP client. The root-level C# sample's SQL Server constructs (`SqlConnection` against a `Tenants` table and `[schema].Orders` tables in `TenantSchemaRepository.cs`) describe a tenant-schema data model, but that model is not present in the application: there is no `.csproj` or solution in the checkout, and no Python file references it, so it constitutes documentation of a vulnerability pattern rather than an integration point of this system.

**Unsupported use cases.** Stated plainly, the system does not support: authenticated or personalised visitor experiences; content editing without a code change and redeploy; multiple pages or a browsable site; non-English content; any workflow requiring durable state or history; tenant-scoped data access; server-side search or filtering; multi-worker or horizontally scaled operation as a documented, tested configuration (no shared state exists, but no scaling setup, health-check orchestration or graceful-shutdown configuration is defined either); and consumption of the surface as a data API, since `/health` is the only JSON route and returns a constant. Repository-level material that is likewise outside this product's scope includes the three C# files and the `python-cve` and `test-blitzyignore` remote branches, none of which the application loads, imports, builds or serves.


## 1.4 References

- `README.md` — stated purpose ("landing page shows Viktor Frankl quote"), install/run instructions, project structure tree; established that no prerequisites, configuration, licence or business context are documented.
- `pyproject.toml` — distribution name `quote-app` version `0.1.0`, `requires-python = ">=3.10"`, the three lower-bound-only dependencies, and `[tool.uvicorn]` host `0.0.0.0` / port `8000`.
- `requirements.txt` — the same three dependencies as PEP 508 lower-bound lines; confirmed no pins, hashes or lock file exists.
- `app/main.py` — the entire executable surface: FastAPI instance wiring, `BASE_DIR` resolution, Jinja2 and `StaticFiles` setup, and the `index` (`GET /`) and `health` (`GET /health`) handlers.
- `app/__init__.py` — empty package marker; confirmed it contains no imports, exports or initialisation logic.
- `app/templates/index.html` — the single landing page, title "Quote — Viktor Frankl", the quotation and attribution markup, and the only outbound link to `/static/style.css`; confirmed no Jinja2 syntax.
- `app/static/style.css` — the dark card theme, five `:root` colour tokens, grid centring and fluid `clamp()` typography; confirmed no imports, `url()` references, fonts or images.
- `app/` — the complete Python package; confirmed it holds no configuration, database, authentication, logging or middleware code.
- `app/templates/` — leaf template folder containing only `index.html`.
- `app/static/` — leaf asset folder containing only `style.css`, served under the `/static` mount.
- `TenantSchemaRepository.cs` — deliberately vulnerable second-order SQL injection sample (parameterized insert, `string.Format` into nested `EXEC()`), documenting a SQL Server `Tenants` schema that the application does not use.
- `TenantSchemaRepository_Fixed.cs` — remediated counterpart using identifier regex validation, re-validation on read and `sp_executesql` with `QUOTENAME`.
- `TenantSchemaRepositoryTests.cs` — xUnit tests for both variants with the payload `dbo'].Orders; DROP TABLE Audit; --`; established that the only test material in the checkout belongs to the C# sample, not the Python app.
- Repository Git history and branches (`main`, `python-cve`, `test-blitzyignore`) — established the commit sequence that introduced the FastAPI application and the C# sample, and that the two other branches hold non-product fixtures.
- Local runtime verification of `app.main:app` (uvicorn on `127.0.0.1:8123`, scratch virtualenv) — established actual responses: `/` 200 `text/html` 518 bytes, `/health` 200 `application/json` `{"status":"ok"}`, `/static/style.css` 200 `text/css` 1046 bytes, unrouted path 404, and an OpenAPI 3.1.0 document listing only the two application paths; resolved dependency versions fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6 on Python 3.12.3.

# 2. Product Requirements

## 2.1 Introduction and Requirement Conventions

### 2.1.1 Purpose and Evidence Basis

This section decomposes `quote-app` into discrete features and states, for each feature, testable requirements with acceptance criteria, technical specifications, validation rules, dependencies and implementation considerations. It is the requirement baseline for the product as it exists in the checkout: distribution `quote-app` version `0.1.0` (`pyproject.toml` lines 2-3), a single FastAPI ASGI service whose entire runtime surface is `GET /`, `GET /health` and the `/static` mount (`app/main.py` lines 13-23).

The repository holds no requirement document, backlog, issue export, test suite or acceptance-criteria file for the Python application, so no requirement below is quoted from a pre-existing statement. Each requirement records the contract the code actually implements, and each acceptance criterion is phrased so a reviewer can execute it against a running process. Where the implementation provides no basis for a requirement, none is stated; section 2.1.3 names the repository artifacts that carry no requirement.

| Evidence class | Sources | Use in this section |
|---|---|---|
| Implementation | `app/main.py`, `app/templates/index.html`, `app/static/style.css` | Behaviour, identifiers, constants, class contract |
| Declared intent | `pyproject.toml`, `requirements.txt`, `README.md` | Identity, dependencies, interpreter floor, run procedure |
| Executed behaviour | Local `uvicorn app.main:app` run on Python 3.12.3 with fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6 | Status codes, content types, payload sizes, redirects, JSON bodies |
| Absence | Ten tracked files in the checkout | Negative statements, exclusions, constraints |

Cross-references in this section point to the same specification: 1.1 Executive Summary for product identity, 1.2 System Overview for components and the existing component flowchart, 1.3 Scope for the in-scope/out-of-scope boundary, and 1.4 References for the source inventory.

### 2.1.2 Identification and Attribute Conventions

Features are numbered `F-001` to `F-006` in the order they appear in the request path and the deployment chain. Requirement identifiers extend the feature identifier with a per-feature sequence, `F-XXX-RQ-YYY`, assigned in flow order and never reused or renumbered: a withdrawn requirement keeps its identifier and is marked accordingly.

| Priority level | Definition as applied here | Features assigned |
|---|---|---|
| Critical | The product does not function or has no purpose without it | F-001, F-005 |
| High | A published, externally relied-on contract; the product still renders without it | F-002, F-003 |
| Medium | Shapes the delivered user experience but not the contract | F-004 |
| Low | Further observable surface, entirely framework-supplied | F-006 |

| MoSCoW priority | Meaning in this section | Effect of omission |
|---|---|---|
| Must-Have | Required for the feature to be considered present at all | Feature fails its own definition; a published contract breaks |
| Should-Have | Part of the delivered behaviour and verified, but not load-bearing for the route | Degraded experience or contract gap; no route failure |
| Could-Have | Observable framework behaviour that no repository code configures | None for the page; changes the edge-case response only |

| Status | Meaning | Application to this product |
|---|---|---|
| Completed | Implemented in the checkout and observed working | All six features: each was exercised on a running process at the current commit |
| In Development / Approved / Proposed | Not implemented, or decided but unimplemented | No feature of this product carries these statuses; the repository records no pending work |

| Complexity | Meaning (change surface) | Typical instance here |
|---|---|---|
| Low | One declaration, literal or CSS rule block; no branching logic | A route decorator, a constant payload, a colour token |
| Medium | Coupled change across two files or a framework-version-sensitive call signature | Template and stylesheet class contract; `TemplateResponse` signature |
| High | Multi-module state, persistence, concurrency or external integration | None in this product |

### 2.1.3 Product Boundary and Excluded Artifacts

Ten files are tracked in the checkout. Six constitute the product, one is its documented run procedure, and three define no behaviour of this system. The requirement set covers the product files and, through F-005, the documented run procedure.

| Artifact | Role in the product | Feature coverage |
|---|---|---|
| `app/main.py` | Sole executable module: app object, `BASE_DIR`, Jinja2 environment, static mount, both handlers | F-001, F-002, F-003, F-005, F-006 |
| `app/__init__.py` | Empty package marker (0 bytes) making `app.main` importable | F-005 |
| `app/templates/index.html` | The landing document: head metadata, card markup, quotation | F-001, F-004 |
| `app/static/style.css` | The complete visual design, served as an asset | F-003, F-004 |
| `pyproject.toml`, `requirements.txt` | Distribution identity, dependency floors, interpreter floor | F-005 |
| `README.md` | Install and run instructions; project structure tree | F-005 (RQ-007) |
| `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` | None — a deliberately vulnerable SQL-injection sample, its remediated counterpart and its xUnit tests | Excluded; no F-XXX assigned |

The three C# files are excluded from the feature catalog for four observed reasons: no `.csproj`, `.sln`, `global.json` or NuGet configuration exists anywhere in the checkout, so they belong to no build; no Python file references them (`app/main.py` imports only `pathlib` and four FastAPI modules); `dotnet` is not installed in the project environment, so they cannot be compiled or tested as they stand; and the Git history dates them to 2026-10-01, before the Python application arrived in commit `bb9e679` (2026-12-15). `TenantSchemaRepositoryTests.cs` documents `dotnet test` in its header but has no project to run under. They describe a SQL Server `Tenants` schema — a data model this application never touches — so they generate no product requirement, and section 1.3.2 already places them outside the system boundary. Consequently the product has no persistence, tenancy or SQL-surface requirements at all.

### 2.1.4 Requirement Baselines and Version Tracking

Requirement versions are tracked at baseline granularity. Version 1.0 is the initial baseline, reverse-documented from the implementation at commit `bb9e679`; no earlier requirement version exists because the repository never carried one.

| Baseline | Scope | Established from | State |
|---|---|---|---|
| 1.0 | Six features, 32 requirements (F-001…F-006) | Commit `bb9e679`, verified by a local run | Active |
| 1.1 (reserved) | Change-driven increments only | — | Not started; no change request exists |

A future change updates the affected requirement in place, preserves its identifier, and records the previous acceptance criterion in a change note, so that a test that referenced `F-003-RQ-003` continues to reference the same contract. Acceptance criteria in baseline 1.0 are written against the observed dependency resolution (fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6) on Python 3.12.3; because the manifests declare lower bounds only, framework-behaviour criteria carry a version sensitivity noted in section 2.5.

## 2.2 Feature Catalog

This catalog lists the six features the product actually implements. Each entry records the feature's metadata, its business and technical rationale, and its dependencies. Requirements for each feature follow in section 2.3.

### 2.2.1 F-001 Landing Page Rendering

| Attribute | Value |
|---|---|
| Feature ID / name | F-001 — Landing Page Rendering |
| Category | User-Facing Web Page |
| Priority / status | Critical / Completed |
| Primary evidence | `app/main.py` lines 16-18; `app/templates/index.html` lines 1-18 |
| Requirements | F-001-RQ-001 to F-001-RQ-006 |

**Overview.** The async `index` handler, declared as `@app.get("/", response_class=HTMLResponse)`, renders `index.html` through the module-level `Jinja2Templates` instance and returns the document. The template is 18 lines of static HTML5 — head metadata, one `<main class="card">` holding a kicker, a `<blockquote>` with the Viktor Frankl quotation and the attribution — and carries no Jinja2 expression, loop or conditional, so every request yields the same bytes.

**Business Value.** The page is the product's only user-visible artifact and the whole reason the service exists (`README.md` line 3: "landing page shows Viktor Frankl quote"). Because it depends on no datastore, API or per-request data, it cannot fail for data reasons; it demonstrates the FastAPI-plus-Jinja2 rendering path end to end in a single route.

**User Benefits.** An anonymous visitor receives a complete, self-contained page in one 518-byte HTML response plus one 1046-byte stylesheet: no client-side script, no cookie banner, no secondary data fetch, no authentication step.

**Technical Context.** The handler takes a framework-injected `Request` and calls `templates.TemplateResponse(request, "index.html")` — the request-first signature of modern Starlette, which makes the feature sensitive to the installed Starlette version. The route is registered for GET only; the response class is pinned to `HTMLResponse`; and the template directory is resolved from `BASE_DIR` (`Path(__file__).resolve().parent`), so rendering does not depend on the process working directory.

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | F-005 Application Packaging and Runtime Bootstrap | No importable `app.main` and no running ASGI process, so the route is unreachable |
| System dependency | `app/templates/index.html` sibling of `main.py`; installed `jinja2` | Template resolution fails; no fallback path exists in `main.py` |
| External dependency | `fastapi>=0.110.0`, `jinja2>=3.1.0` | Import of the module fails; the process does not start |
| Integration requirement | Inbound HTTP only; the response references `/static/style.css` | HTML still returns 200 but renders unstyled unless F-003 serves the asset |

### 2.2.2 F-002 Liveness Health Endpoint

| Attribute | Value |
|---|---|
| Feature ID / name | F-002 — Liveness Health Endpoint |
| Category | Operations and Monitoring |
| Priority / status | High / Completed |
| Primary evidence | `app/main.py` lines 21-23 |
| Requirements | F-002-RQ-001 to F-002-RQ-005 |

**Overview.** `GET /health` returns the dictionary literal `{"status": "ok"}`, which FastAPI encodes with its default JSON response as `application/json` in a 15-byte body. The handler takes no parameters, performs no I/O and touches no other feature's resources.

**Business Value.** Provides the deployment contract for liveness probes and uptime monitors without introducing a dependency on any component the product does not have. It keeps "the process is serving traffic" separate from "templates and assets are intact".

**User Benefits.** Operators and monitoring systems get a single, stable, cheap signal that requires no credentials, no request body and no interpretation of HTML.

**Technical Context.** The payload is a Python dictionary literal returned directly from an `async def` handler; FastAPI serialises it, so the endpoint needs neither a response model nor a custom `JSONResponse`. Because the handler body contains no dependency, the constant response cannot vary with database, cache or filesystem state — the endpoint answers 200 even if `templates/` or `static/` were absent, which is exactly the limitation an operator must understand (see F-001 and F-003).

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | F-005 Application Packaging and Runtime Bootstrap | No running process to probe |
| System dependency | Python `>=3.10` and the FastAPI default JSON response | Serialisation of the literal must work; no other system resource is used |
| External dependency | `fastapi>=0.110.0` | Route registration and JSON encoding unavailable |
| Integration requirement | None needed at runtime; consumers are external probes over HTTP | Probe sees connection failure rather than a status code if the process is down |

### 2.2.3 F-003 Static Asset Delivery

| Attribute | Value |
|---|---|
| Feature ID / name | F-003 — Static Asset Delivery |
| Category | Asset Serving |
| Priority / status | High / Completed |
| Primary evidence | `app/main.py` line 13; `app/static/style.css` |
| Requirements | F-003-RQ-001 to F-003-RQ-006 |

**Overview.** A single module-level statement mounts Starlette's `StaticFiles` at the `/static` prefix, pointing at `BASE_DIR / "static"`: `app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")`. The mounted directory contains exactly one file, `style.css`.

**Business Value.** Separates presentation assets from route code, so a visual change is a stylesheet edit with no Python change and no re-import of application logic. It is also the mechanism that makes the landing page look like a designed artifact rather than unformatted HTML.

**User Benefits.** The browser receives the stylesheet as a cacheable asset (`etag` and `last-modified` headers were observed) and the page renders in the intended dark card design.

**Technical Context.** The mount is created at import time, before any request. Paths are anchored to `BASE_DIR`, so the service serves identical bytes regardless of the working directory. Starlette's mount adds no directory listing and no SPA fallback: `/static/` returns 404 and an unknown file returns 404. `HEAD` is allowed with a 200 and an empty body, while other methods return 405.

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | F-005 Application Packaging and Runtime Bootstrap | No ASGI application to host the mount |
| System dependency | `app/static/` directory present beside `main.py` | `StaticFiles` is constructed at import from that path; a missing directory breaks startup |
| External dependency | Starlette `StaticFiles` shipped with `fastapi>=0.110.0` | Mount cannot be created |
| Integration requirement | Consumed by the browser through the `<link href="/static/style.css">` in `index.html` | Page loads unstyled; F-001 still returns 200 |

### 2.2.4 F-004 Themed Presentation and Responsive Layout

| Attribute | Value |
|---|---|
| Feature ID / name | F-004 — Themed Presentation and Responsive Layout |
| Category | Presentation and Theming |
| Priority / status | Medium / Completed |
| Primary evidence | `app/static/style.css` lines 1-46; `app/templates/index.html` lines 10-16 |
| Requirements | F-004-RQ-001 to F-004-RQ-005 |

**Overview.** The stylesheet is 46 hand-written lines in seven rule blocks: a `:root` token set, a universal reset, `body`, `.card`, `.kicker`, `blockquote` and `.author`. It produces a centred, elevated dark card with a violet eyebrow label, a large quotation and a right-aligned attribution.

**Business Value.** Centralises the visual identity so that re-theming is a five-line edit to the `:root` tokens and content never has to be touched. Because the design is pure CSS with no images, fonts or build step, it adds no operational cost.

**User Benefits.** A readable, deliberate presentation from roughly 22px to 30px of quotation text, centred without any script, on any viewport, with no third-party font or asset requests.

**Technical Context.** Colours are declared once as custom properties — `--bg #0f1115`, `--card #181b22`, `--text #e8eaf0`, `--muted #9aa0b2`, `--accent #7c5cff` — and consumed through `var()` in five places. Layout uses CSS Grid (`display: grid; place-items: center` on a `min-height: 100vh` body) with a `.card` bounded at `max-width: 720px; width: 100%`. Responsiveness comes from one construct, `font-size: clamp(22px, 4vw, 30px)`; the file has no `@media` query, no `@import`, no `url()` reference and no JavaScript. The rule set matches the markup exactly: the template's three classes (`card`, `kicker`, `author`) each have a rule, and the quotation is styled by element selector on `blockquote`.

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | F-001 Landing Page Rendering, for the DOM and class contract | No markup to style; the class selectors would match nothing |
| System dependency | Browser support for CSS custom properties, CSS Grid and `clamp()` | Layout degrades to a plain document with default typography |
| External dependency | None: no fonts, images, preprocessor or framework | Nothing to install or fetch; zero external requests |
| Integration requirement | F-003 must serve `/static/style.css` | Stylesheet download fails and the page renders unstyled |

### 2.2.5 F-005 Application Packaging and Runtime Bootstrap

| Attribute | Value |
|---|---|
| Feature ID / name | F-005 — Application Packaging and Runtime Bootstrap |
| Category | Platform and Distribution |
| Priority / status | Critical / Completed |
| Primary evidence | `pyproject.toml` lines 1-14; `requirements.txt` lines 1-3; `app/__init__.py`; `README.md` lines 5-11; `app/main.py` lines 8-13 |
| Requirements | F-005-RQ-001 to F-005-RQ-007 |

**Overview.** The distribution is declared twice: `pyproject.toml` (PEP 621 metadata, `requires-python = ">=3.10"`, three dependency specifiers) and `requirements.txt` (the same three specifiers as PEP 508 lines). `app/__init__.py` is an empty marker that makes `app` a regular package; the module-level `app = FastAPI(title="Quote App", version="0.1.0")` is the object uvicorn resolves from the import string `app.main:app`.

**Business Value.** Turns four source files into a startable service in two commands (`pip install -r requirements.txt`, then `uvicorn app.main:app`), with no configuration file, secret or datastore to provision — the property section 1.1 identifies as the product's practical value.

**User Benefits.** A maintainer can clone, install and run without reading the code; an operator can start the process with a single command and supply host and port on the command line.

**Technical Context.** `pyproject.toml` has no `[build-system]` table, so it declares metadata but no build backend: the declared identity and dependencies are consumed by tooling that reads PEP 621 directly, while installation follows `requirements.txt`. All constraints are lower bounds with no pins, upper bounds or lock file, so the installed graph floats — the verified resolution was fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6. The `[tool.uvicorn]` table declares `host = "0.0.0.0"` and `port = 8000`, but uvicorn reads no `pyproject.toml`; a run with no arguments bound `127.0.0.1:8000`, so those two values are inert documentation and bind parameters must come from the command line.

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | None — this is the base feature every other feature depends on | Nothing starts |
| System dependency | CPython `>=3.10`; package directory importable with `app/__init__.py` present; `templates/` and `static/` beside `main.py` | Import or startup fails, or the mount and template environment cannot be built |
| External dependency | `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0` from PyPI | `pip install` fails and `app.main` cannot be imported |
| Integration requirement | uvicorn invoked with the import string `app.main:app`; host and port passed as arguments | Defaults bind `127.0.0.1:8000`, not the `0.0.0.0` declared in `pyproject.toml` |

### 2.2.6 F-006 Framework-Generated API Schema and Documentation

| Attribute | Value |
|---|---|
| Feature ID / name | F-006 — Framework-Generated API Schema and Documentation |
| Category | API Documentation |
| Priority / status | Low / Completed |
| Primary evidence | `app/main.py` lines 8, 16-23; verified responses for `/openapi.json`, `/docs`, `/redoc` |
| Requirements | F-006-RQ-001 to F-006-RQ-003 |

**Overview.** FastAPI publishes an OpenAPI 3.1.0 document at `/openapi.json`, a Swagger UI page at `/docs` and a ReDoc page at `/redoc`. The document lists exactly the two application paths, `/` and `/health`, under `info.title` "Quote App" and `info.version` "0.1.0".

**Business Value.** Discoverability and manual testing of the published surface at zero implementation cost: no hand-written schema, no additional dependency, no build step.

**User Benefits.** A developer integrating with the service, or reviewing it, can read or try both routes in a browser without access to the source.

**Technical Context.** The schema is derived at import from the app object and its two decorators; the root route declares a `200` response of `text/html`, and the health route carries `summary` "Health" and operationId `health_health_get`. No repository file configures, customises or disables this surface, and no `openapi.json` or docs template exists on disk — the behaviour is entirely a framework default, which is why the feature is rated Low.

| Dependency | Item | Effect if unavailable |
|---|---|---|
| Prerequisite feature | F-001 and F-002, whose route declarations are the schema's only content | An empty or near-empty schema |
| System dependency | FastAPI default `docs_url`, `redoc_url` and `openapi_url` values | Documentation paths absent if defaults are changed |
| External dependency | Swagger UI and ReDoc asset bundles referenced by the served HTML | `/docs` and `/redoc` return 200 but render nothing useful without network access to those assets |
| Integration requirement | Anonymous HTTP GET on `/openapi.json`, `/docs`, `/redoc`; no authentication in front of them | Docs unreachable, or reachable to unaudited consumers (see section 2.5.6) |

### 2.2.7 Feature Inventory Summary

| Feature ID | Feature | Category | Priority |
|---|---|---|---|
| F-001 | Landing Page Rendering | User-Facing Web Page | Critical |
| F-002 | Liveness Health Endpoint | Operations and Monitoring | High |
| F-003 | Static Asset Delivery | Asset Serving | High |
| F-004 | Themed Presentation and Responsive Layout | Presentation and Theming | Medium |
| F-005 | Application Packaging and Runtime Bootstrap | Platform and Distribution | Critical |
| F-006 | Framework-Generated API Schema and Documentation | API Documentation | Low |

All six features carry status Completed: each was exercised against a running process at the current commit, and their requirement counts total 32 across section 2.3. No feature is Proposed, Approved or In Development, because the repository records no unimplemented requirement for this product.

## 2.3 Functional Requirements

Each requirement below has an identifier in the form `F-XXX-RQ-YYY`, a description of the implemented contract, an acceptance criterion a reviewer can execute against a running process, a MoSCoW priority and a complexity rating. Technical specifications and validation rules follow in separate tables keyed by the same identifiers. Observed values come from a local run of `app.main:app` on Python 3.12.3 with fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0 and jinja2 3.1.6.

### 2.3.1 F-001 Landing Page Rendering Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-001-RQ-001 | `GET /` is served by the `index` coroutine and returns HTTP 200 with an HTML body | `curl -i http://127.0.0.1:8000/` returns `200`, header `content-type: text/html; charset=utf-8`, body starting `<!doctype html>`; observed `content-length: 518` | Must-Have |
| F-001-RQ-002 | The handler renders `index.html` through `Jinja2Templates(directory=str(BASE_DIR / "templates"))`, with `BASE_DIR = Path(__file__).resolve().parent` | Response body equals `app/templates/index.html` (trailing newline omitted); starting the process from `/tmp` with `PYTHONPATH` at the repository root returns a byte-identical body | Must-Have |
| F-001-RQ-003 | The document presents the fixed quotation, the `Welcome` kicker and the attribution | Body contains "When we are no longer able to change a situation, we are challenged to change ourselves." wrapped in `&ldquo;`/`&rdquo;`, `Welcome` inside `.kicker`, and `— Viktor Frankl` inside `.author` | Must-Have |
| F-001-RQ-004 | The document declares title, language, UTF-8 charset, responsive viewport and the stylesheet link | Body contains `<title>Quote — Viktor Frankl</title>`, `<html lang="en">`, `<meta charset="utf-8" />`, `<meta name="viewport" content="width=device-width, initial-scale=1" />` and `<link rel="stylesheet" href="/static/style.css" />` | Should-Have |
| F-001-RQ-005 | The rendered document is invariant: no request-scoped context, no template control syntax | `index.html` contains no `{{`, `{%` or `{#`; `TemplateResponse` is called with only the request and the template name; two consecutive requests return byte-identical bodies | Should-Have |
| F-001-RQ-006 | `/` accepts GET only; unknown paths are not rewritten to the landing page | `POST /` and `HEAD /` return `405` with header `allow: GET`; `GET /index.html`, `GET //` and `GET /favicon.ico` return `404` | Must-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-001-RQ-001 | Low | No path, query, header or body input required; an unrelated query string is tolerated (`GET /?x=1` → 200); data source is one template file on disk, no datastore | One HTML document per request; 518 bytes observed; response produced synchronously in the request cycle |
| F-001-RQ-002 | Low | Reads `index.html` from `BASE_DIR/templates` on every request; no environment variables or configuration values are read | Render completes within the request; no template caching or precompilation is configured in the repository |
| F-001-RQ-003 | Low | Content is literal text at `app/templates/index.html` lines 11-15; changing it requires editing and redeploying the template | Rendered segments appear in the order kicker, quotation, attribution inside `<main class="card">` |
| F-001-RQ-004 | Low | Static head block at lines 3-8; the only outbound reference is the same-origin stylesheet URL | Correct UTF-8 decoding and mobile viewport scaling; exactly one linked sub-resource |
| F-001-RQ-005 | Low | No context object is built and no value is interpolated; the template is the sole content source | Successive responses are byte-identical, so the body can be asserted with a checksum |
| F-001-RQ-006 | Low | Method is the only varying input; no route accepts a body or path parameter | 405 responses carry `allow: GET` and a 31-byte JSON detail body; 404 responses are Starlette's default JSON |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-001-RQ-001 | Every anonymous visitor receives the same document; there is no personalisation, A/B variant or session influence | None required: no request-supplied value is read or echoed, so there is no input to validate | No request data reaches the renderer, so no reflected-XSS vector; no cookies set, no PII processed, no analytics |
| F-001-RQ-002 | `templates/` must remain a sibling of `main.py`; `main.py` defines no fallback directory | Template name is the literal `"index.html"` and is never derived from request data, so no path traversal surface exists | Jinja2 autoescaping is enabled by Starlette (`select_autoescape()` in `starlette/templating.py`), which would escape any future dynamic value in an `.html` template |
| F-001-RQ-003 | Quotation, kicker and attribution change only through a code change and redeploy | Not applicable: fixed content with no validation path | No licence, authorship or content-use notice exists in the repository, so redistribution terms for the quotation are undocumented (see constraint C-05) |
| F-001-RQ-004 | Single-language document (`lang="en"`); no locale negotiation, translation resource or `hreflang` | Not applicable: static metadata | Stylesheet is same-origin and absolute-path; no third-party origin, font or tracking request is referenced |
| F-001-RQ-005 | Invariance is intentional, not incidental: the handler builds no context and the template consumes none | Not applicable | Because no dynamic value is rendered, the autoescape path is exercised only potentially — a future change introducing interpolation inherits escaping but must still be reviewed |
| F-001-RQ-006 | Unrouted paths must not be served by the landing page, so link rot surfaces as 404 | Method validated by the router against the registered verb set; all other verbs rejected before the handler runs | Method restriction narrows the surface: no write verb is routable, so the page has no state-changing path |

### 2.3.2 F-002 Liveness Health Endpoint Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-002-RQ-001 | `GET /health` returns HTTP 200 with `application/json` and the exact body `{"status":"ok"}` | `curl -i /health` returns `200`, `content-type: application/json`, `content-length: 15`, body decoding to `{"status": "ok"}` with no whitespace | Must-Have |
| F-002-RQ-002 | The response is a constant that performs no dependency check and no I/O | Handler body is exactly `return {"status": "ok"}` (`app/main.py` line 23); `GET /health?verbose=1` returns the same payload; the route answers even when the process holds no database, cache or file handle | Must-Have |
| F-002-RQ-003 | The endpoint is anonymously accessible with no headers or credentials | A request carrying no cookies, authorization header or custom header returns 200 | Must-Have |
| F-002-RQ-004 | Only GET is accepted on the endpoint | `POST /health`, `PUT /health`, `OPTIONS /health` and `HEAD /health` all return `405` with `allow: GET` | Should-Have |
| F-002-RQ-005 | A trailing slash is normalised to the canonical path | `GET /health/` returns `307` with `location: http://<host>/health` instead of serving the payload | Could-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-002-RQ-001 | Low | No parameters, no request model, no dependency injection; the payload is a dictionary literal in code | 200 with a 15-byte JSON body per request; no serialisation model to build |
| F-002-RQ-002 | Low | Requires no data source at all: no template, no asset, no datastore, no network call | Latency is that of JSON encoding of one key; availability is bounded only by the process being alive |
| F-002-RQ-003 | Low | No identity, session or client certificate is read | Identical payload for every caller; no cookie or token is issued |
| F-002-RQ-004 | Low | Method is the only varying input | 405 with `allow: GET` and a 31-byte JSON detail; no handler execution |
| F-002-RQ-005 | Low | Path form (with or without trailing slash) is the only varying input | 307 redirect with an empty body and a `location` header; the probe must follow the redirect |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-002-RQ-001 | The payload contract is fixed: consumers may assert equality on `{"status":"ok"}` | None required: the response is a literal, not derived from input | Reveals only liveness; exposes no version, hostname, dependency state or configuration value |
| F-002-RQ-002 | A 200 asserts process liveness only, never template, asset or data integrity — an operator must not read it as readiness for the page | Not applicable | Prevents the health endpoint from becoming an information-disclosure channel about failing dependencies |
| F-002-RQ-003 | Probes must not require credentials, so no auth dependency may be attached to this route | Not applicable: no credential is accepted or evaluated | Anonymous access is deliberate; the endpoint must stay free of any secret so that it can be exposed to monitors on the internal network |
| F-002-RQ-004 | Probe configuration must use GET; a HEAD-based probe would report the service as failing | Method validated by the router before the handler | Read-only surface; no state-changing verb exists |
| F-002-RQ-005 | Canonical path is without a trailing slash; clients must follow the 307 | Not applicable | Redirect target is derived from the request URL by framework routing, not from user-supplied data |

### 2.3.3 F-003 Static Asset Delivery Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-003-RQ-001 | `app/static` is published under the `/static` prefix by a mount created at import time | `GET /static/style.css` returns `200`, `content-type: text/css; charset=utf-8`, `content-length: 1046`, and the body equals the file bytes | Must-Have |
| F-003-RQ-002 | The mount directory is resolved from `BASE_DIR`, independent of the process working directory | Serving from a process started in `/tmp` with `PYTHONPATH` at the repository root returns the same 200 and 1046-byte body | Must-Have |
| F-003-RQ-003 | A request for a non-existent asset returns 404, with no fallback to the landing page | `GET /static/missing.css` returns `404` | Must-Have |
| F-003-RQ-004 | The mount exposes no directory listing and no index document | `GET /static/` returns `404` with `application/json` rather than a listing or an index page | Should-Have |
| F-003-RQ-005 | The mount serves GET and HEAD and rejects other methods | `HEAD /static/style.css` returns `200` with the `text/css` content type and no body; `POST /static/style.css` returns `405` | Should-Have |
| F-003-RQ-006 | Responses carry cache validators, and the bare mount path redirects to its canonical form | `GET /static/style.css` includes `etag` and `last-modified`; `GET /static` returns `307` to `/static/` | Could-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-003-RQ-001 | Low | One directory (`app/static`) containing one file; the request path segment after `/static/` selects the file | File bytes streamed with the type guessed from the extension; 1046 bytes observed; `accept-ranges: bytes` advertised |
| F-003-RQ-002 | Low | Directory resolved once at import from `Path(__file__).resolve().parent`; no environment variable influences it | Same bytes and headers regardless of working directory |
| F-003-RQ-003 | Low | Any path that does not resolve to a file inside the mount | 404 JSON from the mount; no template render and no redirect |
| F-003-RQ-004 | Low | Mount created without `html=True`, so a directory request has no index to serve | 404 JSON; the directory tree cannot be enumerated |
| F-003-RQ-005 | Low | Method plus path; no request body is read | HEAD returns headers only; conditional requests can be answered from the validators |
| F-003-RQ-006 | Low | Path form is the input; the asset's modification time supplies `last-modified` and its content supplies `etag` | 307 redirect with empty body for the bare prefix; conditional revalidation avoids re-sending an unchanged 1046-byte asset |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-003-RQ-001 | Only files under `app/static` are reachable; no other directory may be mounted under this prefix | Requested path is resolved inside the configured directory by Starlette; the file is read only if it exists | No user-supplied filesystem path is composed by application code; no upload, write or delete path exists |
| F-003-RQ-002 | Assets must be served wherever the process starts, so the mount must never be built from a relative path | Not applicable: no input controls the directory | Prevents accidental serving of the process's current directory in place of the package's assets |
| F-003-RQ-003 | Missing assets must fail loudly as 404, so a broken template link is visible in monitoring | Not applicable | No SPA-style catch-all, therefore no path can be coerced into returning HTML from the asset prefix |
| F-003-RQ-004 | The asset prefix must not reveal the directory inventory | Directory requests are refused by configuration rather than filtered afterwards | Removes a content-enumeration path that a listing would create |
| F-003-RQ-005 | Only read verbs are contractually supported | Method checked before file resolution | No write verb exists on the asset surface |
| F-003-RQ-006 | Assets are immutable per deploy and may be cached; a change must alter the `etag` | Not applicable | Caching headers improve availability under load and reduce bandwidth; no `cache-control` is set, so the framework defaults apply |

### 2.3.4 F-004 Themed Presentation and Responsive Layout Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-004-RQ-001 | The palette is declared once as five `:root` custom properties and consumed through `var()` | `style.css` declares `--bg #0f1115`, `--card #181b22`, `--text #e8eaf0`, `--muted #9aa0b2`, `--accent #7c5cff` in `:root`; five `var(--…)` references exist; no other hex literal appears except inside the two background gradients | Must-Have |
| F-004-RQ-002 | The card is centred on both axes without JavaScript and bounded in width | `body` declares `min-height: 100vh`, `display: grid`, `place-items: center`, `padding: 24px`; `.card` declares `max-width: 720px`, `width: 100%`, `border-radius: 20px`, `padding: 48px 40px` | Must-Have |
| F-004-RQ-003 | Quotation typography is fluid and hierarchical | `blockquote` declares `font-size: clamp(22px, 4vw, 30px)`, `line-height: 1.45`, `font-weight: 600`; `.kicker` is 12px, uppercase, `letter-spacing: 0.2em`, `--accent`; `.author` is 15px, `--muted`, right-aligned | Should-Have |
| F-004-RQ-004 | The stylesheet is self-contained: no external request originates from it | The file contains no `@import`, no `url()`, no font, image or script reference; loading the page issues exactly two requests (`/` and `/static/style.css`) | Must-Have |
| F-004-RQ-005 | The class contract is exact between stylesheet and template | Every class used in `index.html` (`card`, `kicker`, `author`) has a matching rule; `blockquote` is styled by element selector; no rule targets a class the template does not use | Should-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-004-RQ-001 | Low | Five token values at lines 2-6; re-theming edits only those lines | Tokens inherit to all consumers; no runtime cost and no build step |
| F-004-RQ-002 | Low | Requires only the `.card` element in the markup and a viewport-height body | Centring is computed by the browser; no layout script, no font-metric dependency |
| F-004-RQ-003 | Low | Requires `.kicker`, `blockquote` and `.author` in the markup | Quotation scales between 22px and 30px with viewport width; single CSS rule, no media queries |
| F-004-RQ-004 | Low | No data inputs; the file is the complete design source | One 1046-byte asset request per page load; no third-party DNS, TLS or font fetch |
| F-004-RQ-005 | Medium | Depends on the class names emitted by `index.html` lines 10-16, so a markup change is a coupled change | Styling applies on first paint; an unknown class would silently render unstyled |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-004-RQ-001 | Colour may not be hard-coded in rules; all colour comes from tokens so a theme change stays one edit | Not applicable: static declarations | No inline styles or user-influenced CSS, so no CSS-injection surface; no `@import` means no third-party stylesheet can be pulled in |
| F-004-RQ-002 | Layout must work without JavaScript, because the page ships none | Not applicable | Script-free rendering removes an execution surface entirely |
| F-004-RQ-003 | Text must remain legible at both bounds of the fluid range | Not applicable | Uppercase kicker plus token contrast supports readability; no colour-contrast target is stated in the repository |
| F-004-RQ-004 | The design may not introduce a second origin or an asset that must be fetched elsewhere | Not applicable | Eliminates third-party tracking, font licensing and availability dependencies from the rendering path |
| F-004-RQ-005 | Markup and stylesheet must change together; the class names are the contract between F-001 and F-004 | Not applicable: no validation of class names at runtime | No CSS custom property is set from request data, so no style-injection path exists |

### 2.3.5 F-005 Application Packaging and Runtime Bootstrap Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-005-RQ-001 | The three declared dependencies install successfully from the manifests | `pip install -r requirements.txt` succeeds; the resolved set was fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6 | Must-Have |
| F-005-RQ-002 | The declared interpreter floor is enforced | `pyproject.toml` line 5 declares `requires-python = ">=3.10"`; the application starts and serves both routes on CPython 3.12.3 | Must-Have |
| F-005-RQ-003 | uvicorn resolves the import string `app.main:app` to the module-level ASGI object | `python -m uvicorn app.main:app` logs "Application startup complete" and `/openapi.json` reports title "Quote App" and version "0.1.0" | Must-Have |
| F-005-RQ-004 | `app` is a regular, importable package | `app/__init__.py` exists (0 bytes) and `import app.main` succeeds without side effects beyond module wiring | Must-Have |
| F-005-RQ-005 | Startup requires no configuration file, secret, environment variable or datastore | The process starts with an empty environment; module imports are limited to `pathlib` and four FastAPI modules; no `.env`, config module or settings object exists | Must-Have |
| F-005-RQ-006 | Identity metadata is consistent across manifests and the app object | `pyproject.toml` declares name `quote-app`, version `0.1.0`; `app/main.py` line 8 declares `FastAPI(title="Quote App", version="0.1.0")`; both manifest files declare the same three dependency specifiers | Should-Have |
| F-005-RQ-007 | The run procedure is documented and reproducible | `README.md` lines 5-11 give `pip install -r requirements.txt`, `uvicorn app.main:app --reload` and `http://localhost:8000`, and the structure tree matches the product files | Should-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-005-RQ-001 | Low | Three specifiers, lower bounds only, in `pyproject.toml` lines 6-10 and `requirements.txt` lines 1-3; no lock file, hash or index URL | Installation reproduces a working import set but not a fixed version set; resolution is delegated to the installer |
| F-005-RQ-002 | Low | Interpreter version is the only input constraint | Declared floor is enforced by installers that read PEP 621 or `Requires-Python`; runtime behaviour verified on 3.12.3 |
| F-005-RQ-003 | Medium | Import path `app.main:app` plus optional CLI flags for host, port and reload | Process binds the address given on the command line and reaches readiness in under a second with no initialisation work |
| F-005-RQ-004 | Low | Requires the package directory to be on `sys.path` (repository root or installed path) | Import produces the app object, the template environment and the static mount with no external side effect |
| F-005-RQ-005 | Low | No configuration input exists; nothing is read from `os.environ` | Startup emits uvicorn's own log lines only; there is no startup hook, migration or connection attempt |
| F-005-RQ-006 | Low | Version literal `0.1.0` appears in two files and must be edited together; dependency lists also duplicated | Consistent metadata across `pyproject.toml`, `requirements.txt` and the served OpenAPI document |
| F-005-RQ-007 | Low | Documentation only; the README is the sole procedural source | A maintainer can install and start the service using the README alone; no prerequisites section exists |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-005-RQ-001 | Only these three top-level dependencies may be added without a requirement change; transitive versions are not controlled | Installer validates PEP 508 specifiers; the manifests carry no pins, so no version is asserted at runtime | No private index, credential or token appears in the manifests; no dependency is sourced from a non-default index |
| F-005-RQ-002 | The interpreter floor must not be lowered without a requirement change, because the code targets modern `pathlib` usage only and is otherwise version-agnostic | `requires-python` is enforced by installers that read it | No use of removed or deprecated interpreter APIs was observed in the three product modules |
| F-005-RQ-003 | The ASGI entry point string is a public contract: deployment tooling depends on `app.main:app` | uvicorn fails fast with an import error if the module or attribute is missing | Binding address and port are supplied externally, so no environment assumption is baked into code; the declared `[tool.uvicorn]` values are not read by uvicorn and must not be relied on |
| F-005-RQ-004 | The package marker must stay present; removing it breaks the dotted import from the repository root | Not applicable | No import-time side effect (no file write, no network call, no environment mutation) exists in `app/__init__.py` |
| F-005-RQ-005 | Configuration-free startup is a product property: no secret may be introduced without a requirement change | Not applicable: no configuration value is read or validated | The absence of secrets and datastores removes credential-management and secret-rotation obligations |
| F-005-RQ-006 | Version strings must stay synchronised, since two sources are served to different consumers | Manual consistency between files; nothing enforces it at runtime | Public version disclosure is limited to the OpenAPI document and the package metadata |
| F-005-RQ-007 | The README run command is authoritative for local use and must match the actual entry point | Not applicable | The README exposes no secret and no host-specific configuration; it omits `app/__init__.py` and the three C# files from its structure tree |

### 2.3.6 F-006 Framework-Generated API Schema and Documentation Requirements

**Requirement details and acceptance criteria**

| Requirement ID | Requirement | Acceptance criteria (executable) | Priority |
|---|---|---|---|
| F-006-RQ-001 | `/openapi.json` publishes an OpenAPI 3.1.0 document listing exactly the two application paths | Response is 200 JSON with `openapi: "3.1.0"`, `paths` keys exactly `["/", "/health"]`, `info.title` "Quote App", `info.version` "0.1.0"; the `/` GET declares a 200 `text/html` response and `/health` carries summary "Health" | Should-Have |
| F-006-RQ-002 | Interactive documentation is served at `/docs` and `/redoc` | Both return `200` with `text/html`; `/docs` references `swagger-ui-dist@5` assets; `GET /docs/` returns `307` to `/docs` | Could-Have |
| F-006-RQ-003 | The schema is derived solely from route declarations, with no hand-written schema or docs configuration | No `openapi.json`, docs template or FastAPI constructor argument beyond `title` and `version` exists in the repository | Should-Have |

**Technical specifications**

| Requirement ID | Complexity | Input parameters and data requirements | Output and performance criteria |
|---|---|---|---|
| F-006-RQ-001 | Low | No input parameters; the document is generated at import from the app object and its two decorators | Served per request from the cached schema; contains two paths and no components or security schemes |
| F-006-RQ-002 | Low | No input parameters; asset URLs point at a public CDN by framework default | 200 HTML shells; usability of the pages depends on the browser reaching the external asset host |
| F-006-RQ-003 | Low | Requires only that routes be declared with FastAPI decorators | Schema changes automatically when a route or response class is added; nothing to maintain by hand |

**Validation rules**

| Requirement ID | Business rules | Data validation | Security and compliance |
|---|---|---|---|
| F-006-RQ-001 | The published path set must equal the implemented path set; a new route changes the document without code edits | Request validation schemas are generated from handler signatures; both handlers take no validated body or query model | Discloses route names, response types and the application title and version; no secret, host or internal endpoint appears |
| F-006-RQ-002 | Docs are development aids, not a supported integration contract for end users | Not applicable | `/docs` and `/redoc` are enabled by framework default, unauthenticated and not configurable from the repository; production exposure should be decided at the deployment layer (see section 2.5.6) |
| F-006-RQ-003 | No custom OpenAPI metadata may be assumed: descriptions, tags and contact fields are framework defaults | Not applicable | The generated document is a side channel for version disclosure; it must stay free of internal identifiers |

## 2.4 Feature Relationships

The six features are coupled through exactly one application object and one path anchor. No feature communicates with another through a shared state store, queue or service; every relationship below is visible in `app/main.py`, `app/templates/index.html` or `app/static/style.css`.

### 2.4.1 Feature Dependency Map

```mermaid
flowchart TD
  F005["F-005 Packaging and Runtime Bootstrap<br/>pyproject.toml, requirements.txt, app/__init__.py"]
  F001["F-001 Landing Page Rendering<br/>GET / renders index.html"]
  F002["F-002 Liveness Health Endpoint<br/>GET /health returns constant JSON"]
  F003["F-003 Static Asset Delivery<br/>/static mount over app/static"]
  F004["F-004 Themed Presentation<br/>style.css tokens and layout"]
  F006["F-006 API Schema and Documentation<br/>/openapi.json, /docs, /redoc"]

  subgraph BootstrapLayer["Bootstrap layer"]
    F005
  end
  subgraph RequestLayer["Request handling layer"]
    F001
    F002
    F003
  end
  subgraph PresentationLayer["Presentation layer"]
    F004
  end
  subgraph DocumentationLayer["Documentation layer"]
    F006
  end

  F005 -->|"process and package"| F001
  F005 -->|"process and package"| F002
  F005 -->|"process, package, static directory"| F003
  F001 -->|"href /static/style.css"| F003
  F003 -->|"serves style.css bytes"| F004
  F001 -->|"class contract and DOM order"| F004
  F001 -->|"route declaration"| F006
  F002 -->|"route declaration"| F006
```

| Feature | Depends on | Nature of the dependency | Failure mode if broken |
|---|---|---|---|
| F-001 | F-005 | The route exists only inside the imported ASGI object, so an unstartable process means no page | Connection refused; no response of any kind |
| F-001 | F-003 | Declared by the `<link rel="stylesheet" href="/static/style.css" />` in `index.html` line 7 | HTML still returns 200, but the page renders unstyled |
| F-001 | F-004 | The markup supplies the classes (`card`, `kicker`, `author`) and element order the stylesheet targets | Rules match nothing; presentation collapses to browser defaults |
| F-002 | F-005 | The handler is registered on the same app object | No liveness signal; probes report the service down |
| F-003 | F-005 | The mount is created at import time and fails startup if `app/static` is absent | Process fails to start rather than degrading |
| F-004 | F-003 | The stylesheet reaches the browser only through the `/static` mount | Design never loads; the DOM still arrives |
| F-004 | F-001 | Class names and structure are the contract; there is no CSS module or scoping mechanism | Orphaned selectors and unstyled content |
| F-006 | F-001, F-002 | The published schema is generated from those two route declarations only | Empty or single-path document |

No dependency runs in the reverse direction: F-002 shares nothing with F-001, F-003 or F-004 beyond the `app` object, which is why the health endpoint answers 200 while the page is unstyled or a template is missing.

### 2.4.2 Integration Points

| Integration point | Direction | Feature(s) | Contract |
|---|---|---|---|
| `GET /` | Inbound HTTP | F-001 | `text/html` document; the sole user-facing entry point |
| `GET /health` | Inbound HTTP | F-002 | Constant `application/json` `{"status":"ok"}` for probes and monitors |
| `GET /static/style.css` | Inbound HTTP, browser sub-request | F-003, F-004 | `text/css` asset with `etag` and `last-modified` validators |
| `GET /openapi.json`, `/docs`, `/redoc` | Inbound HTTP | F-006 | Generated schema and interactive documentation; no authentication |
| `uvicorn` process start | Inbound, process-level | F-005 → all | Import string `app.main:app` with host and port supplied by the caller |
| Outbound network, datastore, broker, identity provider | None | — | No import, client or configuration exists for any of them; the only imports are `pathlib` and four FastAPI modules (`app/main.py` lines 1-6) |

### 2.4.3 Shared Components

| Component | Defined at | Features served |
|---|---|---|
| `app` — FastAPI instance, `title="Quote App"`, `version="0.1.0"` | `app/main.py` line 8 | All six: route registry for F-001/F-002, mount owner for F-003, schema source for F-006 |
| `BASE_DIR` — `Path(__file__).resolve().parent` | `app/main.py` line 10 | F-001 (template directory) and F-003 (static directory); the only shared path anchor |
| `templates` — `Jinja2Templates` instance | `app/main.py` line 11 | F-001 only |
| `StaticFiles` mount named `static` | `app/main.py` line 13 | F-003, and through it F-004 |
| `index.html` markup | `app/templates/index.html` | F-001 (content) and F-004 (class contract) |
| `style.css` | `app/static/style.css` | F-003 (delivery) and F-004 (design definition) |
| uvicorn ASGI server (external) | Invoked per `README.md` line 9 and `[tool.uvicorn]` defaults | All features: hosts the single `app` object |

### 2.4.4 Common Services

The product has no common service layer. There is no shared authentication, session store, configuration loader, logger, error handler, rate limiter, cache, queue or database access module for features to reuse, and no middleware or dependency-injection graph exists on the app object.

| Cross-cutting service | Status in this product | Evidence |
|---|---|---|
| Authentication / authorisation | Absent | No auth dependency, middleware or identity library in `app/main.py` or the manifests |
| Configuration management | Absent | No config module, `.env` file or environment read anywhere in the checkout |
| Logging / metrics / tracing | Absent at application level | No logging configuration or telemetry dependency; only uvicorn's own access log is produced |
| Error handling | Framework defaults only | No exception handler or middleware registered; unrouted paths return Starlette's default 404 |
| Persistence / caching | Absent | No driver, ORM, connection string or cache client |
| Background processing | Absent | No scheduler, worker or task queue |

The consequence for requirements is that every cross-cutting concern must be evaluated per feature rather than once for the system, and that any future introduction of such a service becomes a new feature with its own requirements rather than an extension of an existing one.

## 2.5 Implementation Considerations

The considerations below are drawn from the implementation, not from stated non-functional requirements. Where the repository sets no target, the qualitative consideration is stated with the code fact that constrains it, and no invented metric is introduced.

### 2.5.1 F-001 Landing Page Rendering

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | The renderer call uses the request-first `TemplateResponse(request, name)` signature, which requires a Starlette version that accepts it; the template directory has no fallback, so it must stay a sibling of `main.py` | `app/main.py` lines 11, 18 |
| Performance requirements | One template read and render per request, no caching configured; a 518-byte body is the entire response — no benchmark, SLO or timing target is defined | Observed response; `app/main.py` line 18 |
| Scalability considerations | Stateless: any number of process replicas can serve the same bytes; scaling limits come from the ASGI server, not from this feature | No session, cache or file write in the module |
| Security implications | No request data is rendered and Jinja2 autoescaping is active for `.html`, so no reflected-XSS path exists; the route is read-only and unauthenticated by design | `app/main.py` lines 16-18; `starlette/templating.py` autoescape configuration |
| Maintenance requirements | Content lives in markup, so text changes are code changes; the template carries no test coverage in the repository, so a broken variable or link would surface only in manual inspection | `app/templates/index.html`; absence of a Python test suite |

### 2.5.2 F-002 Liveness Health Endpoint

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | The endpoint is intentionally shallow: adding a dependency check would change the meaning of a 200 for every existing probe | `app/main.py` lines 21-23 |
| Performance requirements | Cost is one dictionary literal plus JSON encoding; the handler performs no I/O, so latency is effectively that of the framework's response path | Handler body |
| Scalability considerations | Read-only, allocation-light and dependency-free, so probe frequency has negligible effect on capacity | No I/O in the handler |
| Security implications | Discloses liveness only — no version, hostname, dependency status or configuration; anonymous by design and therefore must never carry sensitive detail | Constant payload |
| Maintenance requirements | Any change to the payload is a breaking contract change for probes; the endpoint must keep GET semantics because HEAD and OPTIONS return 405 | Verified 405 responses with `allow: GET` |

### 2.5.3 F-003 Static Asset Delivery

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | The mount is built at import and fails startup if `app/static` is absent; `html=True` is not set, so no index document or listing exists | `app/main.py` line 13; verified `/static/` → 404 |
| Performance requirements | File bytes are served directly with `etag`, `last-modified` and `accept-ranges`; a 1046-byte stylesheet is the only asset | Verified headers on `/static/style.css` |
| Scalability considerations | No application-level caching or compression is configured; caching is delegated to client validators and any reverse proxy in front of the process | No middleware or response headers set by application code |
| Security implications | Path resolution is confined to `app/static`; the mount is read-only, rejects directory enumeration and has no write verb; no user-supplied filesystem path is composed by application code | Starlette `StaticFiles` behaviour, verified 404s and 405 |
| Maintenance requirements | New assets require no code change but do appear under the same unversioned prefix, so cache invalidation depends on `etag`/`last-modified` rather than on filename hashing | Mount configuration; observed validators |

### 2.5.4 F-004 Themed Presentation and Responsive Layout

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | Hand-written CSS with no preprocessor, build step, autoprefixing or minification; responsiveness relies on one `clamp()` expression and no media queries | `app/static/style.css` lines 37-40; no `@media` |
| Performance requirements | A single 1046-byte stylesheet, no fonts, images or scripts; the page therefore needs two HTTP requests in total | `app/static/style.css`; `index.html` line 7 |
| Scalability considerations | Static bytes, identical for every visitor, so the design adds no per-request work beyond one file read | No server-side styling logic |
| Security implications | No `@import`, no `url()`, no inline style and no third-party origin, so there is no external asset or CSS-injection surface | Full selector audit of `style.css` |
| Maintenance requirements | Re-theming edits five tokens; the class contract with `index.html` is unchecked by tooling, so a markup rename silently drops styling; no colour-contrast or accessibility target is stated | `style.css` lines 1-7; `index.html` classes `card`, `kicker`, `author` |

### 2.5.5 F-005 Application Packaging and Runtime Bootstrap

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | No `[build-system]` table, so the project is not installable as a distribution and must be run from the source tree with `requirements.txt` installed; `[tool.uvicorn]` is not read by uvicorn, so the declared `0.0.0.0:8000` never takes effect | `pyproject.toml` lines 1-14; observed bind at `127.0.0.1:8000` |
| Performance requirements | Startup completes with no initialisation work beyond building the app, the template environment and the mount; no warm-up or migration step exists | "Application startup complete" logged immediately |
| Scalability considerations | Because the service is stateless and configuration-free, replicas can be started independently; no shared state, session or volume constrains horizontal scaling, and no scaling configuration is provided either | Whole-module inspection |
| Security implications | No secret, credential, token or environment variable is read; the manifest declares no private index URL; by default the process binds loopback, and exposing `0.0.0.0` is a deliberate command-line decision | `pyproject.toml`; `requirements.txt`; observed default bind |
| Maintenance requirements | Dependency constraints are lower bounds with no pins, hashes or lock file, so the installed graph drifts (`fastapi>=0.110.0` resolved to 0.168.2); no dependency-update automation, linter, formatter or CI exists | Manifests; absence of tooling configuration in the checkout |

### 2.5.6 F-006 Framework-Generated API Schema and Documentation

| Aspect | Consideration | Evidence |
|---|---|---|
| Technical constraints | The schema is regenerated at import from the two decorators; anything that changes a route or response class changes the document with no code edit | `app/main.py` lines 8, 16-23 |
| Performance requirements | Served from the schema cached at import; both handlers declare no request models, so generation is trivial | Observed `/openapi.json` |
| Scalability considerations | Read-only and cached; no per-request generation cost observed | Schema served identically on repeated requests |
| Security implications | `/docs`, `/redoc` and `/openapi.json` are enabled by framework default, unauthenticated and not configurable from the repository, so exposure must be decided at the deployment layer; the document discloses the application title and version | Verified 200 responses; no configuration in code |
| Maintenance requirements | Nothing to maintain by hand, but also nothing to customise without adding constructor arguments; descriptions, tags and contact metadata are framework defaults | `FastAPI(title=..., version=...)` call |

### 2.5.7 Cross-Cutting Implementation Constraints

| Constraint | Effect on implementation work | Evidence |
|---|---|---|
| Single-module application | Any new capability is added to `app/main.py` or is a new module; there is no router package, service layer or dependency-injection container to extend | `app/main.py` is the only executable module |
| Working-directory independence | Filesystem paths must continue to derive from `BASE_DIR`; a relative path would reintroduce a working-directory dependency that the current code does not have | `app/main.py` line 10 |
| Unpinned dependency graph | Behaviour tied to framework defaults (docs paths, redirect status codes, `TemplateResponse` signature, static-file validators) can shift on a fresh install because no version is pinned | `pyproject.toml` lines 6-10; `requirements.txt` |
| No automated verification | The repository contains no Python test suite, no CI workflow and no lint configuration, so every acceptance criterion in section 2.3 must be executed manually until such tooling is added | Checkout inventory; only `TenantSchemaRepositoryTests.cs` carries test code, for an unbuilt C# sample |
| No observability hooks | There is no application log line, metric or trace to instrument, so performance criteria can only be observed externally, at the HTTP boundary | No logging or telemetry dependency |
| Deployment-declared bind parameters | Host and port must be passed on the uvicorn command line or by the deployment platform; the manifest values are descriptive only | Verified default bind `127.0.0.1:8000` against `[tool.uvicorn]` `0.0.0.0:8000` |

## 2.6 Traceability, Assumptions and Constraints

This register ties every requirement to the code that implements it, the check that verifies it and the specification section that documents it, and it records the assumptions, constraints and diagrams the requirement set depends on.

### 2.6.1 Traceability Matrix

| Requirement ID | Source evidence | Verification method | Specification cross-reference |
|---|---|---|---|
| F-001-RQ-001 | `app/main.py` lines 16-18 | `GET /` → 200, `text/html`, 518 bytes | 2.2.1, 1.2.2 (capability table) |
| F-001-RQ-002 | `app/main.py` lines 10-11, 18 | Body diff against `index.html`; run from `/tmp` with `PYTHONPATH` | 2.2.5, 1.2.3 (SC-7) |
| F-001-RQ-003 | `app/templates/index.html` lines 11-15 | Body content assertions on quotation, kicker, attribution | 2.2.1, 1.1 |
| F-001-RQ-004 | `app/templates/index.html` lines 2-7 | Head-tag assertions; one linked sub-resource | 2.2.4, 1.3.1 |
| F-001-RQ-005 | `app/main.py` line 18; `index.html` whole file | Grep for `{{`, `{%`, `{#`; two requests byte-compared | 2.2.1 |
| F-001-RQ-006 | Framework routing over `@app.get` | `POST /`, `HEAD /` → 405 `allow: GET`; `/index.html`, `//`, `/favicon.ico` → 404 | 2.2.1, 1.2.3 (SC-5) |
| F-002-RQ-001 | `app/main.py` lines 21-23 | `GET /health` → 200, `application/json`, 15 bytes | 2.2.2, 1.2.2 |
| F-002-RQ-002 | `app/main.py` line 23 | Handler inspection; `GET /health?verbose=1` identical | 2.2.2, 1.3.1 |
| F-002-RQ-003 | `app/main.py` lines 21-23 | Request without credentials → 200 | 2.2.2, 1.3.1 (user groups) |
| F-002-RQ-004 | Framework routing | `POST`, `PUT`, `OPTIONS`, `HEAD` on `/health` → 405 | 2.3.2 |
| F-002-RQ-005 | Framework routing | `GET /health/` → 307 with `location` | 2.3.2 |
| F-003-RQ-001 | `app/main.py` line 13; `app/static/style.css` | `GET /static/style.css` → 200, `text/css`, 1046 bytes | 2.2.3, 1.2.2 |
| F-003-RQ-002 | `app/main.py` lines 10, 13 | Static fetch from a process started in `/tmp` | 2.2.5, 1.2.3 (SC-7) |
| F-003-RQ-003 | `StaticFiles` mount | `GET /static/missing.css` → 404 | 2.2.3 |
| F-003-RQ-004 | Mount created without `html=True` | `GET /static/` → 404 JSON | 2.2.3 |
| F-003-RQ-005 | `StaticFiles` method handling | `HEAD` → 200 headers only; `POST` → 405 | 2.3.3 |
| F-003-RQ-006 | `StaticFiles` response headers | `etag`, `last-modified`, `accept-ranges` observed; `/static` → 307 | 2.3.3 |
| F-004-RQ-001 | `app/static/style.css` lines 1-7, 15-16, 23, 33, 43 | Selector and token audit | 2.2.4 |
| F-004-RQ-002 | `app/static/style.css` lines 9-28 | Rule inspection; render at narrow and wide viewport | 2.2.4 |
| F-004-RQ-003 | `app/static/style.css` lines 29-46 | Rule inspection; `clamp()` bound check | 2.2.4 |
| F-004-RQ-004 | `app/static/style.css` whole file | Grep for `@import`, `url(`; network panel shows two requests | 2.2.4, 1.3.1 |
| F-004-RQ-005 | `style.css` selectors vs `index.html` lines 10-16 | Class-set comparison | 2.4.3 |
| F-005-RQ-001 | `pyproject.toml` lines 6-10; `requirements.txt` | Fresh `pip install -r requirements.txt` in a virtualenv | 2.2.5, 1.3.1 |
| F-005-RQ-002 | `pyproject.toml` line 5 | Run on CPython 3.12.3 | 2.2.5, 1.3.1 |
| F-005-RQ-003 | `app/main.py` line 8 | `python -m uvicorn app.main:app`; schema identity check | 2.2.5, 1.2.2 |
| F-005-RQ-004 | `app/__init__.py` | `import app.main` succeeds | 2.2.5 |
| F-005-RQ-005 | `app/main.py` lines 1-6 | Start with an empty environment; grep for `os.environ` | 2.2.5, 1.2.3 (SC-1) |
| F-005-RQ-006 | `pyproject.toml` lines 2-10; `app/main.py` line 8 | Metadata comparison across three locations | 2.2.5 |
| F-005-RQ-007 | `README.md` lines 5-11 | Follow the README on a clean checkout | 2.2.5, 1.3.1 |
| F-006-RQ-001 | `app/main.py` lines 8, 16-23 | `GET /openapi.json` parsed: `openapi 3.1.0`, two paths | 2.2.6, 1.2.2 |
| F-006-RQ-002 | FastAPI defaults on the app object | `GET /docs`, `/redoc` → 200 `text/html`; `/docs/` → 307 | 2.2.6 |
| F-006-RQ-003 | `FastAPI(title=..., version=...)` only | Checkout search for schema or docs configuration files | 2.2.6 |

### 2.6.2 Assumptions

| ID | Assumption | Basis | Impact if wrong |
|---|---|---|---|
| A-01 | The FastAPI application is the product, and the three root-level C# files are not part of it | No `.csproj`/`.sln`, nothing imports them, `dotnet` absent, and they predate the app by ten weeks | A hidden C# deliverable would need its own feature catalog; sections 2.2-2.5 would not cover it |
| A-02 | Requirements describe implemented behaviour at commit `bb9e679`, not intent | No backlog or specification exists in the repository | If an external product specification exists, its requirements would need mapping onto these identifiers |
| A-03 | The content is fixed English text with no personalisation | Template has no Jinja2 syntax and the handler builds no context | A rotating-quote requirement would change F-001 to a data-driven feature |
| A-04 | Operators supply host and port at launch | uvicorn ignores `[tool.uvicorn]`; the observed default is `127.0.0.1:8000` | Deployment expecting `0.0.0.0:8000` from the manifest would be unreachable |
| A-05 | `/health` is consumed by probes, not by an application client | Constant payload, no versioning and no dependency assertions | A readiness contract would require new requirements for checks the endpoint deliberately omits |
| A-06 | Dependency resolution floats to the newest satisfying versions | Lower-bound-only constraints and no lock file | Acceptance criteria tied to framework defaults may differ on another resolved set |
| A-07 | The page is served over plain HTTP in its current form | No TLS, redirect, HSTS or proxy configuration exists in the repository | Terminating TLS or adding a security-header requirement would add new constraints to every route |
| A-08 | Two features degrade independently: the page can fail while `/health` still answers 200 | `/health` performs no I/O and reads no shared resource | Treating `/health` as a page-readiness signal would misreport page failures as healthy |

### 2.6.3 Constraints

| ID | Constraint | Evidence | Consequence for requirements |
|---|---|---|---|
| C-01 | Interpreter floor is CPython `>=3.10` | `pyproject.toml` line 5 | Applies to every requirement; lower versions are unsupported |
| C-02 | Dependencies are lower bounds only, with no lock file, hash or upper bound | `pyproject.toml` lines 6-10; `requirements.txt` | Framework-default criteria in F-003 and F-006 are version-sensitive |
| C-03 | No `[build-system]` table exists, so the project is not installable as a distribution | `pyproject.toml` (whole file) | F-005 covers source-tree execution only; packaged installation is out of scope |
| C-04 | No Python test suite, CI workflow, linter or formatter configuration exists | Checkout inventory of ten tracked files | Every acceptance criterion is manually executable; no requirement is currently automated |
| C-05 | No licence, authors, maintainers or support terms are declared | `pyproject.toml`; no `LICENSE` file; `README.md` | Ownership and redistribution terms are undefined (referenced by F-001-RQ-003) |
| C-06 | Content and class names are the unversioned contract between template and stylesheet | `index.html`, `style.css` | F-004-RQ-005 requires a coupled change; nothing enforces parity at runtime |
| C-07 | `[tool.uvicorn]` values are not read by uvicorn | Uvicorn source contains no `pyproject` reader; observed bind `127.0.0.1:8000` | Bind parameters must come from the command line or the platform (F-005-RQ-003) |
| C-08 | No custom error handling, logging configuration or observability is registered | `app/main.py`; manifests | Error and telemetry behaviour remains framework default; performance criteria are observable only at the HTTP boundary |
| C-09 | `templates/` and `static/` must remain siblings of `main.py` | `app/main.py` lines 10-13 | Filesystem layout is a functional constraint, not a convention (F-001-RQ-002, F-003-RQ-002) |
| C-10 | Documentation endpoints are enabled by framework default and unauthenticated | Verified `/docs`, `/redoc`, `/openapi.json` → 200 | Exposure control must be decided outside the application (F-006-RQ-002) |

### 2.6.4 Process Flowcharts and Diagram References

| Diagram | Location in this specification | Features depicted |
|---|---|---|
| Component and collaborator flowchart | Section 1.2.2 | All six, with `app`, `BASE_DIR`, `Jinja2Templates` and the `StaticFiles` mount |
| Feature dependency map | Section 2.4.1 | F-001 to F-006 and the bootstrap, request, presentation and documentation layers |
| Landing-page request sequence | Below, first diagram | F-001 → F-003 → F-004 request path |
| Liveness probe sequence | Below, second diagram | F-002 in isolation from the render path |

```mermaid
sequenceDiagram
    participant V as Visitor browser
    participant U as uvicorn hosting app.main:app
    participant J as Jinja2Templates
    participant S as StaticFiles mount
    V->>U: GET /
    U->>J: TemplateResponse(request, index.html)
    J-->>U: rendered HTML, 518 bytes
    U-->>V: 200 text/html#59; charset=utf-8
    V->>U: GET /static/style.css
    U->>S: resolve app/static/style.css
    S-->>U: 1046 bytes with etag and last-modified
    U-->>V: 200 text/css#59; charset=utf-8
```

```mermaid
sequenceDiagram
    participant P as Uptime probe or monitor
    participant U as uvicorn hosting app.main:app
    P->>U: GET /health
    U-->>P: 200 application/json {"status":"ok"}
    Note over U: No template, asset, datastore or network call is touched
```


## 2.7 References

- `app/main.py` — the entire executable surface: app object with title and version, `BASE_DIR`, `Jinja2Templates` construction, the `/static` mount, and the `index` (`GET /`) and `health` (`GET /health`) handlers; established every route, response class and path anchor cited in sections 2.2 to 2.5.
- `app/__init__.py` — empty package marker (0 bytes); established the importability requirement F-005-RQ-004 and confirmed no import-time initialisation exists.
- `app/templates/index.html` — the landing document: head metadata, `main.card` markup, kicker, quotation and attribution; established the content requirements F-001-RQ-003/004, the absence of Jinja2 syntax (F-001-RQ-005) and the class contract for F-004-RQ-005.
- `app/static/style.css` — the complete stylesheet: five `:root` tokens, seven rule blocks, grid centring and `clamp()` typography; established F-004-RQ-001 to F-004-RQ-004 and the asset-size and self-containment facts used throughout.
- `app/` — the complete Python package; established that it holds no configuration, database, auth, logging or middleware code, which fixed the common-services findings in section 2.4.4.
- `app/templates/` — leaf template folder containing only `index.html`; established the single-template scope of F-001.
- `app/static/` — leaf asset folder containing only `style.css`; established the single-asset scope of F-003.
- `pyproject.toml` — distribution name `quote-app`, version `0.1.0`, `requires-python = ">=3.10"`, the three lower-bound dependencies and the `[tool.uvicorn]` host/port table; established F-005-RQ-001/002/006 and constraints C-01, C-02, C-03 and C-07.
- `requirements.txt` — the same three dependencies as PEP 508 lower-bound lines; established the absence of pins, hashes and any lock file (C-02).
- `README.md` — stated purpose, install and run instructions, and the structure tree; established F-005-RQ-007 and the product description quoted in section 2.2.1.
- `TenantSchemaRepository.cs` — deliberately vulnerable second-order SQL injection sample against a SQL Server `Tenants` schema; established that vendor-side SQL-surface behaviour exists in the repository but belongs to no product feature.
- `TenantSchemaRepository_Fixed.cs` — remediated counterpart using identifier regex validation, output re-validation and `sp_executesql` with `QUOTENAME`; corroborated the exclusion rationale in section 2.1.3.
- `TenantSchemaRepositoryTests.cs` — xUnit tests for both variants with the payload `dbo'].Orders; DROP TABLE Audit; --`; established that the only test code in the checkout belongs to the unbuilt C# sample, not to this product.
- Repository Git history and commit `bb9e679` — established the provenance that fixes baseline 1.0 in section 2.1.4 and the exclusion rationale that the C# files predate the Python application.
- Local runtime verification of `app.main:app` (uvicorn 0.58.0 on Python 3.12.3, scratch virtualenv outside the checkout, fastapi 0.168.2, starlette 1.10.0, jinja2 3.1.6) — established the verified acceptance evidence: `GET /` 200 `text/html` 518 bytes, `GET /health` 200 `application/json` `{"status":"ok"}`, `GET /static/style.css` 200 `text/css` 1046 bytes with `etag` and `last-modified`, `404` for unrouted and missing-asset paths, `405` with `allow: GET` for non-GET methods, `307` redirects for `/static`, `/health/`, `/docs/` and `/openapi.json/`, OpenAPI 3.1.0 with exactly the two application paths, and working-directory independence.
- Installed Starlette source (`starlette/templating.py`, version 1.10.0) — established that `Jinja2Templates` constructs its Jinja2 environment with `select_autoescape()`, supporting the autoescape statement in F-001-RQ-002.
- No web sources were consulted: every requirement, acceptance criterion, constraint and assumption rests on the checkout or the local run recorded above. No attachments were supplied for this project.

# 3. Technology Stack

## 3.1 Programming Languages

The checkout contains two executable language stacks and two declarative ones. The delivered application is Python with HTML and CSS; the C# sources at the repository root carry embedded T-SQL and are not buildable. No other language appears anywhere in the tracked files.

### 3.1.1 Reconciliation With the Reference Stack

The reference technology stack supplied with this specification describes a distributed, polyglot product (AWS, Docker, Terraform, GitHub Actions, Flask, Auth0, MongoDB, LangChain, React/TypeScript, TailwindCSS, React Native, Swift, Kotlin, Objective-C, Electron). Only Python is present. Each reference item is reconciled against the checkout below, and only the present items are documented in the remainder of this section.

| Reference-stack item | Disposition | Evidence |
|---|---|---|
| Python (backend) | Present — the only server language | `pyproject.toml` line 5 (`requires-python = ">=3.10"`); `app/main.py` |
| Flask | Absent — the web framework is FastAPI | `app/main.py` lines 3-6 import `fastapi`, never `flask` |
| AWS | Absent — no SDK, no IaC, no credential or region reference | No `.tf` file, no `boto3`, no CI config in `git ls-files` |
| Docker | Absent — no container definition or compose file | No `Dockerfile`, `docker-compose.yml` or `.dockerignore` in the checkout |
| Terraform | Absent | No `*.tf`, `*.tfvars` or `.terraform/` anywhere |
| GitHub Actions | Absent | No `.github/` directory; the only CI-adjacent artefact is a `dotnet test` line in a code comment (`TenantSchemaRepositoryTests.cs` line 7) |
| Auth0 | Absent — no identity provider, SDK, tenant domain or client credential | No auth dependency in `pyproject.toml` lines 6-10; no configuration file at all |
| MongoDB | Absent — no driver, model or connection string | No `pymongo`/`motor`/`mongoengine` dependency; `app/main.py` imports only `pathlib` and `fastapi` |
| LangChain | Absent | No `langchain` dependency or import |
| React, TypeScript, TailwindCSS | Absent — the front end is one static HTML document and one hand-written stylesheet with no build step | `app/templates/index.html` (18 lines), `app/static/style.css` (46 lines); no `package.json`, no `node_modules`, no `tailwind.config.*` |
| React Native (iOS/Android) | Absent | No mobile project, manifest or source file |
| Swift, Kotlin, Objective-C, Electron | Absent | No `.swift`, `.kt`, `.m`, `.mm` or Electron main-process file in `git ls-files` |
| ASP.NET / .NET web hosting | Absent — the C# files are plain classes with no project, host or `Program.cs` | No `.csproj`, `.sln`, `global.json` or `NuGet.config` |
| C# | Present as three unbuilt source files | `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` |
| T-SQL (SQL Server dialect) | Present only as string literals inside the C# sample | `TenantSchemaRepository.cs` lines 35-72; `TenantSchemaRepository_Fixed.cs` lines 49-90 |

```mermaid
flowchart LR
  subgraph Delivered["Delivered application"]
    Py["Python 3.10+<br/>app/main.py"]
    Html["HTML5<br/>templates/index.html"]
    Css["CSS custom properties<br/>static/style.css"]
  end
  subgraph Sample["Unbuilt security sample"]
    Cs["C# 9+ syntax<br/>three root .cs files"]
    Tsql["T-SQL literals<br/>Tenants, sys.schemas, EXEC"]
  end
  Server["uvicorn ASGI server<br/>CPython 3.12.3 observed"]
  Browser["Browser"]
  SqlSrv["SQL Server<br/>implied, never configured"]
  Py --> Server
  Server -->|renders| Html
  Server -->|serves| Css
  Html --> Browser
  Css --> Browser
  Cs -.->|would connect via| SqlSrv
  Tsql -.->|would execute on| SqlSrv
```

### 3.1.2 Language Inventory by Component

| Language | Version or standard | Component | Files | Role |
|---|---|---|---|---|
| Python | CPython `>=3.10` declared; executed under 3.12.3 | FastAPI service | `app/main.py` (23 lines), `app/__init__.py` (0 bytes) | All server behaviour: application construction, template environment, static mount, two async route handlers |
| HTML5 | Static document, UTF-8, responsive viewport | Landing page template | `app/templates/index.html` (18 lines) | The entire user-visible content, including the quotation and attribution |
| CSS | Hand-written, no preprocessor; custom properties and `clamp()` | Presentation layer | `app/static/style.css` (46 lines) | Layout, theming via five `:root` tokens, one fluid `clamp(22px, 4vw, 30px)` expression, zero media queries |
| C# | Language version undeclared; the code requires C# 9 or later | SQL-injection sample and its tests | `TenantSchemaRepository.cs` (81 lines), `TenantSchemaRepository_Fixed.cs` (101 lines), `TenantSchemaRepositoryTests.cs` (189 lines) | Demonstrates a second-order injection and its remediation; no host, project or entry point |
| T-SQL | Microsoft SQL Server dialect | Data access inside the C# sample | String literals in the three files | `INSERT`/`SELECT` against `Tenants`, `sys.schemas` catalog lookup, `EXEC()` nested dynamic SQL, `sp_executesql` with `QUOTENAME()` |

Absent languages, confirmed by exhaustive search of the tracked files rather than by naming: no JavaScript (`grep` for `<script>` and `.js` returns nothing), no TypeScript, no Swift, Kotlin or Objective-C, no shell script, and no `Makefile`.

**Python characteristics.** The surface is deliberately narrow: six import statements in total (`pathlib.Path` plus four FastAPI modules, `app/main.py` lines 1-6), no classes, no data models, one parameter annotation (`request: Request`), no return annotations, no type aliases, no `async` concurrency primitives beyond the two `async def` handlers, and no module docstring. `app/__init__.py` is empty and exists only to make `app` an importable regular package so that the ASGI import string `app.main:app` resolves (`README.md` line 9).

**C# characteristics.** The three files declare classes in the global namespace (no `namespace` declaration), so nothing distinguishes them as a library. `TenantSchemaRepository_Fixed.cs` line 23 uses target-typed `new(@"^[A-Za-z_][A-Za-z0-9_]{0,127}$")`, which requires C# 9 or later, yet the same file's interpolation at line 33 (`$"Invalid schema name: {schemaName!r}"`) uses Python's `!r` conversion syntax, which is not valid C# — the file cannot compile as written. The samples are therefore specification-grade illustrations of the vulnerability and the fix rather than a buildable artefact, and no language version is pinned anywhere because no project file exists.

### 3.1.3 Selection Criteria and Constraints

**Selection criteria.** Python with FastAPI was chosen for a service whose whole behaviour is two routes and one template: the framework supplies routing, request injection, HTML responses, static mounting and a Jinja2 template adapter in four import lines, so the module stays at 23 lines with no configuration, no dependency-injection graph and no middleware. The front end uses plain HTML and CSS rather than a JavaScript framework because the page has no interactivity, no data binding and no build step — the styling is 46 lines of CSS driven by five custom properties. C# was selected for the security sample because the vulnerability class under study is second-order SQL injection through ADO.NET command text, which needs the real `SqlCommand`/`SqlDataAdapter` surface and T-SQL `EXEC()` to demonstrate.

**Constraints and dependencies.**

| Constraint | Effect | Evidence |
|---|---|---|
| Declared interpreter floor is `>=3.10`, but the modern dependency wheels demand `>=3.11` | `starlette` 1.10.0 and `uvicorn` 0.58.0 both declare `Requires-Python >=3.11`, and `fastapi` 0.168.2 requires `>=3.11`; an install on 3.10 either fails or silently resolves to older releases. Python 3.10 itself reached end of life on 2026-10-01. The manifest floor is therefore stale rather than authoritative | `pyproject.toml` line 5; installed package metadata; external release data |
| No static typing and no type checker | No `mypy`, `pyright` or `typing` usage; correctness rests on the framework's runtime checks | `app/main.py`; no tool configuration in the checkout |
| No lock file and lower-bound-only constraints | The installed graph is whatever the resolver picks at install time | `requirements.txt` lines 1-3 |
| No .NET toolchain declared | No `.csproj`/`.sln`, so the C# code has no target framework, no NuGet restore and no compiler settings; `dotnet test` cannot run | Repository inventory |
| C# provider namespace is the legacy one | `using System.Data.SqlClient` targets the deprecated provider rather than `Microsoft.Data.SqlClient` | `TenantSchemaRepository.cs` line 16; `TenantSchemaRepository_Fixed.cs` line 14 |
| T-SQL is embedded in host-language strings | No `.sql` file, migration or schema script exists, so the database dialect appears only where the C# sample names it | `TenantSchemaRepository_Fixed.cs` lines 86-90 |


## 3.2 Frameworks and Libraries

Three direct framework dependencies are declared, and the Python service depends on five further libraries transitively. The C# sample depends on two framework namespaces and one test framework, none of which is declared in a project file.

### 3.2.1 Core Frameworks

| Framework | Declared constraint | Version observed in the environment | Role in this system | Evidence |
|---|---|---|---|---|
| FastAPI | `fastapi>=0.110.0` | Not resolvable in the environment at documentation time (constraint permits 0.110.0 upward; the current stable release is 0.168.2) | The web framework: constructs the ASGI application object, provides routing via `@app.get`, injects `Request`, returns `HTMLResponse`, re-exports the static-file and template adapters, and generates the OpenAPI 3.1 schema and the `/docs` and `/redoc` pages | `pyproject.toml` line 7; `requirements.txt` line 1; `app/main.py` lines 3-6, 8, 16-23 |
| Uvicorn | `uvicorn[standard]>=0.29.0` | 0.58.0 (declares `Requires-Python >=3.11`) | The ASGI server: imports `app.main`, resolves the module-level `app` object, binds the socket, and serves HTTP | `pyproject.toml` line 8; `requirements.txt` line 2; `README.md` line 9 |
| Jinja2 | `jinja2>=3.1.0` | 3.1.6 (declares `Requires-Python >=3.7`) | Template engine behind `fastapi.templating.Jinja2Templates`; renders `index.html` on every `GET /`. Never imported directly | `pyproject.toml` line 9; `requirements.txt` line 3; `app/main.py` lines 6, 11, 18 |

The framework usage itself is minimal and fully enumerated: `FastAPI(title="Quote App", version="0.1.0")` (`app/main.py` line 8), one `Jinja2Templates` instance anchored on `BASE_DIR`, one `StaticFiles` mount at `/static`, and two route decorators. There is no middleware, no dependency-injection provider, no lifespan hook, no exception handler, no CORS configuration, no request or response model, and no security scheme — so none of FastAPI's optional subsystems is in play.

### 3.2.2 Supporting and Transitive Libraries

| Library | Version observed | Introduced by | Function in this system |
|---|---|---|---|
| Starlette | 1.10.0 (`Requires-Python >=3.11`) | `fastapi` (which requires `starlette>=1.6.0` in current releases) | The ASGI toolkit underneath FastAPI: routing primitives, the `TemplateResponse` implementation, and the `StaticFiles` handler that serves `/static/style.css` with `etag`, `last-modified` and `accept-ranges` validators |
| Pydantic | 2.14.2 (`Requires-Python >=3.10`) | `fastapi` | Request/response validation and serialisation. The application declares no models, so its only work is JSON-encoding the `{"status": "ok"}` dictionary returned by `health` |
| AnyIO | 4.16.0 (`Requires-Python >=3.10`) | `starlette` | Async backend that runs the two `async def` handlers on the event loop |
| Click | 8.5.1 | `uvicorn` | Builds the `uvicorn` command-line interface used by the documented run command |
| h11 | 0.16.0 | `uvicorn` | Pure-Python HTTP/1.1 protocol implementation used when the `httptools` extension is absent |

**`uvicorn[standard]` extra expansion.** The `[standard]` extra is not a version pin but a dependency group; the installed uvicorn 0.58.0 metadata declares it as the following eight requirements, which any `pip install` of the project pulls in alongside the server:

| Extra requirement | Declared marker | Contribution |
|---|---|---|
| `httptools>=0.8.0` | `extra == 'standard'` | C-based HTTP parser (performance) |
| `uvloop>=0.15.1` | non-Windows, non-Cygwin, non-PyPy | Faster event loop |
| `watchfiles>=0.20` | `extra == 'standard'` | File watching for the `--reload` flag the README instructs developers to use |
| `websockets>=13.0` | `extra == 'standard'` | WebSocket protocol support, unused by this application |
| `python-dotenv>=0.13` | `extra == 'standard'` | `.env` loading for `--env-file`; no `.env` file exists in the checkout |
| `pyyaml>=5.1` | `extra == 'standard'` | YAML log configuration for `--log-config`; unused |
| `click>=7.0` | mandatory | CLI |
| `h11>=0.8` | mandatory | HTTP/1.1 protocol |

**Front-end "frameworks".** There are none: `index.html` is hand-written HTML5 with a single stylesheet link and no script tag, and `style.css` uses plain CSS custom properties with no framework, preprocessor, reset library or icon set. No web font is fetched — the `body` rule names `ui-sans-system, -apple-system, Segoe UI, Inter, sans-serif` (`app/static/style.css` line 17), so rendering depends entirely on fonts already installed on the client; `ui-sans-system` is not a recognised generic family name (the standard is `system-ui`), so that entry is skipped by the browser and the fallbacks decide the typeface.

### 3.2.3 C# Framework Surface

| Namespace or package | Origin | Use in the sample | Evidence |
|---|---|---|---|
| `System.Data` | .NET base class library | `DataTable` as the return type and result container; `SqlDataAdapter.Fill` to materialise rows | `TenantSchemaRepository.cs` lines 15, 77-78 |
| `System.Data.SqlClient` | NuGet package on .NET Core/.NET 5+, part of the .NET Framework class library on .NET Framework | `SqlConnection`, `CreateCommand`, `AddWithValue`, `ExecuteNonQuery`, `ExecuteScalar`, `SqlDataAdapter` | `TenantSchemaRepository.cs` line 16; `TenantSchemaRepository_Fixed.cs` line 14 |
| `System.Text.RegularExpressions` | .NET base class library | The compiled-pattern `Regex` allow-list `^[A-Za-z_][A-Za-z0-9_]{0,127}$` used by `ValidateSchemaName` | `TenantSchemaRepository_Fixed.cs` lines 15, 23, 30-35 |
| `System` | .NET base class library | `ArgumentException` raised for a rejected identifier; `string.Format`, `string.IsNullOrEmpty`, target-typed `new` | `TenantSchemaRepository_Fixed.cs` lines 12, 32-33; `TenantSchemaRepository.cs` line 69 |
| xUnit | NuGet (`using Xunit`), version undeclared | Test framework: `[Fact]`, `[Theory]`, `[InlineData]`, `Assert.NotNull`, `Assert.Throws`, `Assert.Contains` | `TenantSchemaRepositoryTests.cs` lines 12, 31-163 |

`System.Data.SqlClient` is the legacy provider: Microsoft deprecated that NuGet package on 2024-08-15 in favour of `Microsoft.Data.SqlClient`, which is where new SQL Server and Azure SQL features are implemented. Because no `NuGet.config`, `packages.config` or project file exists, neither provider is pinned to any version, and the deprecation cannot be detected or remediated by tooling in the repository.

### 3.2.4 Compatibility Requirements

| Requirement | Detail | Evidence |
|---|---|---|
| Request-first `TemplateResponse` signature | `templates.TemplateResponse(request, "index.html")` requires a Starlette release that accepts the request object as the first argument; the older `(name, {"request": request})` form is not used. Installed Starlette is 1.10.0, where the call is correct | `app/main.py` line 18 |
| Interpreter floor versus wheel floors | The manifest declares `>=3.10`, but `fastapi` 0.168.2, `starlette` 1.10.0 and `uvicorn` 0.58.0 all declare `Requires-Python >=3.11`. Only `jinja2` 3.1.6 (`>=3.7`) and `pydantic` 2.14.2 (`>=3.10`) are compatible with the declared floor. An install on Python 3.10 can therefore only succeed by resolving to older releases of all three framework packages, which changes framework defaults such as the redirect status codes, docs paths and static-file behaviour | `pyproject.toml` line 5; installed package metadata |
| Pydantic major version | FastAPI's current line requires Pydantic 2.x; no model is declared, so the major-version choice only affects serialisation of the health dictionary and the generated OpenAPI schema | `app/main.py` lines 21-23 |
| Template autoescaping | `Jinja2Templates` enables autoescaping for `.html` templates, which is moot here because the template contains no expressions (`grep` for `{{`, `{%`, `{#` returns nothing) | `app/templates/index.html` |
| `[tool.uvicorn]` is descriptive only | The table declares `host = "0.0.0.0"` and `port = 8000`, but uvicorn's CLI does not read a `[tool.uvicorn]` table from `pyproject.toml`, so the values take effect only if passed as command-line arguments | `pyproject.toml` lines 12-14; observed default bind `127.0.0.1:8000` recorded in section 2.5.5 |
| C# language level | Target-typed `new` in the field initialiser requires C# 9 or later; no `global.json` or project property declares it | `TenantSchemaRepository_Fixed.cs` line 23 |
| Test-seam claim versus implementation | The test file's header states the tests "use a fake SqlCommand implementation to record the exact SQL that would be sent to SQL Server, without needing a live database" (`TenantSchemaRepositoryTests.cs` lines 2-5), but no fake or abstraction is defined anywhere in the file, and the repositories are constructed with the literal connection string `"fake"`. As written, each test that opens a connection would fail at `SqlConnection.Open()`, so the stated seam and the actual code do not agree | `TenantSchemaRepositoryTests.cs` lines 2-5, 34, 65, 105, 139 |

### 3.2.5 Justification for Major Choices

| Choice | Justification | What it costs |
|---|---|---|
| FastAPI over Flask | FastAPI supplies async handlers, `Request` injection, `HTMLResponse`, `StaticFiles` and `Jinja2Templates` from four import statements and generates the OpenAPI document automatically — enough for a two-route service with no boilerplate. The delivered code exercises none of FastAPI's validation layer, so the heavier framework is chosen for the HTML and schema conveniences rather than for typed request handling | A larger transitive graph (Starlette, Pydantic, AnyIO) than Flask would need |
| Uvicorn with the `standard` extra | The extra supplies `watchfiles` (required by the `--reload` flag in the documented run command) and C-accelerated parsing and loop implementations for production | Six additional runtime packages, of which only `watchfiles` is used by the documented workflow |
| Jinja2 through `Jinja2Templates` | It is FastAPI's supported HTML path and keeps the door open for context variables; today the template renders identically every request | FastAPI's `jinja2` dependency is exercised purely as a file reader |
| Hand-written CSS instead of a CSS framework | The whole design is five colour tokens, three component rules and one `clamp()` expression; a framework would exceed the stylesheet it replaces | No utility classes, no autoprefixing, no minification; re-theming edits five tokens (`app/static/style.css` lines 1-7) |
| ADO.NET with raw T-SQL in the C# sample | The sample exists to demonstrate nested dynamic SQL and its remediation, which requires direct control of `CommandText`; the fix relies on SQL Server's `QUOTENAME()` and `sp_executesql`, features an ORM would obscure | No data-access abstraction, no connection pooling configuration, no migrations, and a provider (`System.Data.SqlClient`) that is deprecated |
| xUnit for the sample's tests | `[Theory]`/`[InlineData]` expresses the nine allow-list cases (valid and invalid identifiers) compactly in one method | No project file, so the suite is illustrative only |


## 3.3 Open Source Dependencies

All open-source consumption is from the Python Package Index by way of `pip`; the C# files reference NuGet-distributed namespaces but declare no package. No dependency in the checkout is pinned, hashed or locked.

### 3.3.1 Python Package Dependencies

| Package | Constraint as declared | Registry | Kind | Version resolved in the environment |
|---|---|---|---|---|
| `fastapi` | `>=0.110.0` | PyPI | Direct | Absent from the environment at documentation time; the constraint admits any release from 0.110.0 upward, and current stable is 0.168.2 |
| `uvicorn[standard]` | `>=0.29.0` | PyPI | Direct, with an extra that pulls eight further requirements | 0.58.0 |
| `jinja2` | `>=3.1.0` | PyPI | Direct | 3.1.6 |
| `starlette` | *(none — transitive)* | PyPI | Transitive of `fastapi` | 1.10.0 |
| `pydantic` | *(none — transitive)* | PyPI | Transitive of `fastapi` | 2.14.2 |
| `anyio` | *(none — transitive)* | PyPI | Transitive of `starlette` | 4.16.0 |
| `click` | *(none — transitive)* | PyPI | Transitive of `uvicorn` | 8.5.1 |
| `h11` | *(none — transitive)* | PyPI | Transitive of `uvicorn` | 0.16.0 |

The same three direct constraints are stated twice, once in `pyproject.toml` lines 6-10 and once in `requirements.txt` lines 1-3, in identical form: lower bound only, no upper bound, no environment marker, no hash, no `-r` include and no index URL. Neither file is a lock file — there is no `uv.lock`, `poetry.lock`, `pdm.lock`, `pip-tools` output or `constraints.txt` anywhere in the checkout — so transitive versions are decided at install time.

```toml
dependencies = [
    "fastapi>=0.110.0",
    "uvicorn[standard]>=0.29.0",
    "jinja2>=3.1.0",
]
```

### 3.3.2 Transitive Expansion

`uvicorn[standard]` is the only ranged dependency that expands into additional packages: `httptools`, `uvloop`, `watchfiles`, `websockets`, `python-dotenv` and `pyyaml`, plus the mandatory `click` and `h11`. Their declared markers mean the installed set is platform-dependent — `uvloop` is skipped on Windows, Cygwin and PyPy — so two hosts installing the same project can end up with different package inventories. `fastapi` similarly expands through `starlette`, `pydantic`, `pydantic-core` and `anyio`, none of which the project constrains.

The practical consequence is visible in the environment: the installed set (Starlette 1.10.0, uvicorn 0.58.0, Jinja2 3.1.6, Pydantic 2.14.2, AnyIO 4.16.0) reflects whatever the resolver chose, and `fastapi` itself was not present in that environment, so `import app.main` fails with `ModuleNotFoundError` until the declared dependencies are installed. The checkout carries no provisioned virtual environment, no `Dockerfile` and no CI job that would install them.

### 3.3.3 .NET Dependencies

| Dependency | How it is referenced | Declared version |
|---|---|---|
| `System.Data.SqlClient` | `using System.Data.SqlClient;` (`TenantSchemaRepository.cs` line 16, `TenantSchemaRepository_Fixed.cs` line 14) | None — no `csproj`, `packages.config` or `NuGet.config` exists |
| `System.Data`, `System.Text.RegularExpressions`, `System` | `using` directives | Ship with the framework; still undeclared because there is no target framework |
| xUnit | `using Xunit;` (`TenantSchemaRepositoryTests.cs` line 12) | None |

A restore of these packages is impossible from the repository as it stands: with no project or solution file there is nothing for NuGet to resolve against, so the sample has no reproducible dependency graph. If it were projectised, the `System.Data.SqlClient` namespace would resolve either to the .NET Framework class library or to a NuGet package that Microsoft deprecated on 2024-08-15 (latest published version 4.9.1) in favour of `Microsoft.Data.SqlClient`.

### 3.3.4 Supply-Chain Posture

| Property | State in this repository | Consequence |
|---|---|---|
| Version pinning | None; lower bounds only | Installed versions drift on every fresh install; framework-default behaviour (docs paths, redirect codes, static-file validators, `TemplateResponse` signature) can change without a code change |
| Integrity verification | No hashes, no `--require-hashes`, no signature verification | A compromised or substituted artefact would be installed silently |
| Manifest duplication | `pyproject.toml` and `requirements.txt` list the same three packages independently | The two can diverge; nothing reconciles them |
| Vulnerability scanning | No Dependabot/Renovate configuration, no `pip-audit`/`safety` invocation, no scanning workflow | The deprecated `System.Data.SqlClient` reference and any future advisory would go unnoticed |
| Build-time isolation | No build backend, no virtual-environment declaration, no constraints file | Installation depends entirely on the operator's ambient interpreter |
| Licence metadata | `pyproject.toml` declares no `license`, `authors` or `classifiers`; no `LICENSE` file exists | Third-party licence obligations are untracked and the project's own redistribution terms are unstated |
| Artefact hygiene | No `.gitignore`, though `app/__pycache__/*.cpython-312.pyc` files exist on disk | Compiled bytecode is one `git add .` away from being committed |


## 3.4 Third-Party Services

The delivered application integrates with no third-party service. It makes no outbound network call, reads no environment variable, holds no credential and contacts no identity, monitoring, analytics or cloud endpoint; its only external contract is inbound HTTP. The single service dependency implied anywhere in the checkout belongs to the unbuilt C# sample.

### 3.4.1 External APIs and Integrations

None. The complete import list of the Python product is `pathlib.Path` plus four FastAPI modules (`app/main.py` lines 1-6), so no HTTP client (`requests`, `httpx`, `aiohttp`), database driver, message-broker client or cache client exists. There is no webhook receiver, no callback route, no scheduled job and no background worker. The only outbound references produced by the system are the HTML document and its stylesheet link, both served from the same origin; the page loads no third-party script, font, image or stylesheet, so there is no external asset origin that could fail or be observed.

| Integration surface | Direction | Protocol | Authentication |
|---|---|---|---|
| `GET /` | Inbound | HTTP | None |
| `GET /health` | Inbound | HTTP | None |
| `GET /static/*` (in practice `/static/style.css`) | Inbound | HTTP | None |
| `GET /openapi.json`, `/docs`, `/redoc` | Inbound | HTTP | None — enabled by framework default |
| Outbound to any service | — | — | No outbound path exists |

### 3.4.2 Authentication Services

No identity provider is integrated: there is no Auth0, Cognito, Entra ID, Okta or Keycloak SDK, no JWT library, no session middleware, no cookie handling and no credential of any kind in the checkout. Every route, including the framework-generated `/docs`, `/redoc` and `/openapi.json`, is anonymous, which is consistent with a public landing page and a liveness probe but leaves exposure control entirely to whatever sits in front of the process. Because the application reads no configuration and no secrets, it also has no mechanism to receive an identity-provider credential if one were added later.

### 3.4.3 Monitoring, Logging and Telemetry

No external monitoring or observability service is configured. There is no Sentry, OpenTelemetry, Datadog, New Relic, Prometheus client or analytics tag; no logging configuration, no log handler and no custom log line exists in `app/main.py`. The operational signal available to an external system is therefore limited to:

- uvicorn's own access and error log, emitted to the process's standard streams with the server's default configuration;
- `GET /health`, returning the constant `{"status": "ok"}` without performing any I/O (`app/main.py` lines 21-23), which asserts only that the ASGI process is serving traffic — not that templates or static assets are intact;
- the framework-generated `/openapi.json`, which advertises the application title `Quote App` and version `0.1.0` (`app/main.py` line 8).

Any uptime monitor, APM agent or log aggregator in front of the service is an external decision that the repository neither configures nor documents.

### 3.4.4 Cloud Services and Hosting

No cloud provider is referenced: no AWS, Azure or GCP SDK, no region, bucket, queue, secret store or managed runtime appears in any tracked file, and no infrastructure-as-code directory exists. Deployment target, TLS termination, DNS, reverse proxying and any CDN are outside the repository. The only deployment-shaped values are the descriptive `[tool.uvicorn]` entries `host = "0.0.0.0"` and `port = 8000` (`pyproject.toml` lines 12-14), which uvicorn's CLI does not read and which the documented run command overrides by binding `127.0.0.1:8000` (`README.md` line 9).

### 3.4.5 Implied SQL Server Dependency of the C# Sample

The only third-party service the code anywhere expects is a Microsoft SQL Server instance. Both repository classes take a connection string through their constructors and hold it in a private field (`TenantSchemaRepository.cs` lines 20-25; `TenantSchemaRepository_Fixed.cs` lines 19-28); no default, configuration binding or server name is supplied, and the tests pass the literal string `"fake"`. The T-SQL they issue requires features specific to SQL Server: the `sys.schemas` catalog view, `EXEC()` of a nested string, and `QUOTENAME()` with `sp_executesql` (`TenantSchemaRepository_Fixed.cs` lines 86-90). Because there is no project file and no configuration, this dependency is a documented expectation rather than an integration: nothing in the delivered application can reach that database.


## 3.5 Databases and Storage

The delivered application has no datastore. The only persistence in the system is the source tree itself, read from the filesystem at request time; the only data model described anywhere in the checkout is the SQL Server tenant-schema model embedded in the unbuilt C# sample.

### 3.5.1 Primary and Secondary Databases

None. There is no database driver in the dependency set (`pyproject.toml` lines 6-10), no connection string, no ORM, no migration, no schema script, no volume and no seed data in the checkout. `app/main.py` imports `pathlib` and four FastAPI modules only, and its two handlers perform no I/O beyond reading the template and serving the stylesheet bytes. Startup succeeds with no datastore present, which is the behaviour recorded as `SC-1` in section 1.2.3.

| Aspect | State | Evidence |
|---|---|---|
| Database engine | None used by the application | No driver dependency; `app/main.py` lines 1-6 |
| Connection configuration | None; no environment variable or config file is read | Whole-module inspection of `app/main.py` |
| Schema management | None; no DDL, migration tool or model | Repository inventory — no `.sql`, no `alembic.ini` |
| Data written at runtime | Nothing; no filesystem write path exists in the application | No `open(..., "w")`, upload handler or temp-file use |
| Session or state store | None | No session middleware, no cookie handling |

### 3.5.2 Tenant-Schema Data Model of the C# Sample

The C# sample describes a schema-per-tenant multi-tenant design in which tenant metadata lives in a shared table and each tenant's business data lives in a table inside a schema named after the tenant. No DDL exists, so column types, keys, indexes and constraints are unspecified; the model below is everything the queries state.

| Object | Kind | Referenced by | Notes |
|---|---|---|---|
| `Tenants` | Table with at least `TenantId` and `SchemaName` | `INSERT INTO Tenants (TenantId, SchemaName) VALUES (@tenantId, @schemaName)`; `SELECT SchemaName FROM Tenants WHERE TenantId = @tenantId` | The registry mapping a tenant to the schema that holds its rows. Both statements are fully parameterised in the vulnerable and fixed versions alike (`TenantSchemaRepository.cs` lines 35, 58) |
| `sys.schemas` | SQL Server catalog view | `IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = '{0}')` | Used to guard the dynamic statement; in the vulnerable file the name is interpolated with `string.Format` (`TenantSchemaRepository.cs` lines 70-72) |
| `[<schema>].Orders` | Per-tenant table in its own schema | `EXEC('SELECT * FROM [{0}].Orders')` (vulnerable); `N'SELECT * FROM ' + QUOTENAME(@schema) + N'.Orders'` (fixed) | The tenant's own data. The schema name arrives as data from the `Tenants` table and becomes an identifier, which is why the fixed version treats it as untrusted on read-back (`TenantSchemaRepository_Fixed.cs` lines 80-90) |

```mermaid
flowchart LR
  Caller["Repository caller<br/>tenantId, schemaName"]
  subgraph SqlServer["SQL Server instance (implied)"]
    Tenants[("dbo.Tenants<br/>TenantId, SchemaName")]
    SysSchemas["sys.schemas<br/>catalog view"]
    subgraph TenantA["Schema reporting"]
      OrdersA[("Orders")]
    end
    subgraph TenantB["Schema acme"]
      OrdersB[("Orders")]
    end
  end
  Caller -->|"INSERT / SELECT (parameterized)"| Tenants
  Tenants -->|"SchemaName read back as identifier"| SysSchemas
  SysSchemas -->|"dynamic SQL selects"| OrdersA
  SysSchemas -->|"dynamic SQL selects"| OrdersB
```

The two repository classes implement the same model and differ only in how the identifier reaches the SQL text: `string.Format` splicing into nested `EXEC()` in `TenantSchemaRepository.cs`, versus allow-list validation on write and on read-back plus `QUOTENAME()` inside a parameterised `sp_executesql` call in `TenantSchemaRepository_Fixed.cs`. Since there is no project file, no connection string and no server configuration, this model is documented intent rather than a storage tier of the running system.

### 3.5.3 Persistence Strategy

The application's persistence is its own source tree, read through absolute paths derived from `Path(__file__).resolve().parent` (`app/main.py` line 10). Two directories are addressed that way:

| Directory | Consumer | Access pattern |
|---|---|---|
| `app/templates/` | `Jinja2Templates` built at import | The environment is created once with `FileSystemLoader(directory)` and `select_autoescape()`, so templates are compiled and cached in process memory; `GET /` renders `index.html` from that cache on each request |
| `app/static/` | `StaticFiles` mount at `/static` (`app/main.py` line 13) | File bytes are read from disk and served with `etag`, `last-modified` and `accept-ranges` validators; no write verb exists |

Because there is no `html=True` on the mount, no directory listing or default document is exposed, and path resolution is confined to `app/static`. Both paths have no fallback, so asset availability is tied to the deployment artefact being the source tree itself — content changes are code changes and require a redeploy. Nothing is persisted at request time, which is what allows an arbitrary number of stateless replicas to serve identical bytes.

### 3.5.4 Caching Solutions

No cache tier exists: no Redis, Memcached, in-process cache decorator, `Cache-Control` header set by application code, or CDN origin in front of the service. The two caching mechanisms actually in play are both incidental:

- **Jinja2's in-process template cache** — the compiled template and its loader stay in the `Jinja2Templates` instance created at import, so repeated requests do not re-parse the file, but they do re-render the document.
- **Client validators from `StaticFiles`** — `/static/style.css` is served with `etag` and `last-modified`, letting browsers and any intermediary revalidate instead of re-downloading; because the prefix is unversioned and filenames are not hashed, cache busting depends on those validators.

### 3.5.5 Storage Services

No object store, block storage, shared filesystem, bucket, content-delivery origin or backup target is referenced. The application writes no files, keeps no session state and emits no logs to disk of its own accord; uvicorn's output goes to the process's standard streams, so log retention is entirely the deployment platform's concern.


## 3.6 Development and Deployment

The project has no build system, no container definition, no pipeline and no test or lint tooling. What it does have is a documented two-command developer workflow and a stateless runtime that can be started by any process manager.

### 3.6.1 Development Tooling

| Tool | Purpose | State |
|---|---|---|
| CPython interpreter | Runs the application | Required `>=3.10` (`pyproject.toml` line 5); 3.12.3 used in the environment and confirmed by the bytecode cache `app/__pycache__/*.cpython-312.pyc` |
| `pip` | Installs the three declared dependencies | The only installation mechanism documented (`README.md` line 8) |
| `uvicorn --reload` | Local development server with file watching | The documented run command (`README.md` line 9); the reloader requires `watchfiles`, supplied by the `[standard]` extra |
| Virtual-environment tooling | Isolation of installed packages | None declared — no `.venv`, `tox.ini`, `noxfile.py`, `poetry` or `uv` configuration |
| Formatter, linter, type checker | Code quality gates | None: no `ruff`, `black`, `flake8`, `isort`, `mypy` or `pyright` configuration in the checkout |
| Test runner for Python | Application tests | None: no `tests/` directory, no `pytest` configuration and no test dependency |
| .NET SDK and `dotnet test` | Building and testing the C# sample | Referenced in a comment (`TenantSchemaRepositoryTests.cs` line 7) but not installed in the environment and unusable without a project file |
| Editor and repository hygiene | Shared settings, ignored paths, hooks | No `.editorconfig`, no `.gitignore`, no pre-commit hooks, no `.vscode/` or `.idea/` configuration |

### 3.6.2 Build System

There is no build. `pyproject.toml` contains only a `[project]` table and a `[tool.uvicorn]` table — no `[build-system]`, no `[project.scripts]`, no `[project.optional-dependencies]` and no `[tool.*]` settings for any linter or test runner. The project is therefore not installable as a distribution (no wheel or sdist can be built) and is run from the source tree, with dependency installation as the only preparatory step.

| Build concern | Implementation |
|---|---|
| Dependency installation | `pip install -r requirements.txt`, or the equivalent resolution from `pyproject.toml` |
| Compilation | None for the Python product; Python compiles modules to bytecode on import |
| Asset pipeline | None: the HTML and CSS files are served verbatim, with no minification, transpilation, bundling, hashing or image processing |
| Version stamping | Manual and duplicated: `version = "0.1.0"` in `pyproject.toml` line 3 and `FastAPI(title="Quote App", version="0.1.0")` in `app/main.py` line 8; nothing keeps the two in step |
| Reproducibility | Not achievable: lower-bound-only constraints and no lock file |
| Packaging of the C# sample | Impossible: no `.csproj`, `.sln`, `global.json` or `Directory.Build.props` |

### 3.6.3 Containerization

None. The checkout contains no `Dockerfile`, `docker-compose.yml`, `.dockerignore`, `Procfile`, `systemd` unit, Helm chart or Kubernetes manifest, and the environment used for this analysis has no container runtime installed. The application is nevertheless container-friendly because it is stateless and configuration-free: it needs only an interpreter with the three packages, the source tree (the `templates/` and `static/` directories must remain siblings of `main.py`), and a command line that names the interface to bind — the manifest's `0.0.0.0:8000` does not bind anything by itself. `/health` is the natural readiness and liveness probe; because it performs no I/O, it will report `ok` even if the template or stylesheet is missing, so a container healthcheck based on it validates process liveness only.

### 3.6.4 CI/CD

No continuous integration or delivery exists. There is no `.github/workflows/`, `.gitlab-ci.yml`, `azure-pipelines.yml`, `Jenkinsfile`, `circle.yml` or `bitbucket-pipelines.yml`; no automated install, lint, test, build, scan, publish or deploy step is defined anywhere. The repository's automation evidence is limited to three commits on `main` (`New Web project`, `my new commit`, `Add C# nested dynamic SQL injection test case`) and two non-default remote branches that hold fixtures rather than product code (`origin/python-cve` with a Python variant of the injection sample; `origin/test-blitzyignore` with 654 generated files). Every quality gate that would normally run in a pipeline — dependency installation check, dependency vulnerability scan, secret scan, unit test run, lint — must currently be executed by hand, and the C# test suite cannot be executed at all.

### 3.6.5 Runtime Topology and Deployment Requirements

```mermaid
flowchart TD
  subgraph Source["Source tree (no build step)"]
    Manifest["pyproject.toml<br/>requires-python &gt;=3.10"]
    Req["requirements.txt<br/>three lower-bound constraints"]
    Code["app/main.py<br/>templates/index.html<br/>static/style.css"]
  end
  Install["pip install<br/>PyPI resolution"]
  Server["uvicorn app.main:app<br/>default bind 127.0.0.1:8000"]
  Users["Visitors<br/>GET / and /static/style.css"]
  Probe["Monitor<br/>GET /health"]
  subgraph Absent["Not defined in the repository"]
    Docker["Container image"]
    Pipeline["CI/CD pipeline"]
    Iac["Infrastructure as code"]
  end
  Manifest --> Install
  Req --> Install
  Install --> Server
  Code -->|imported by| Server
  Users --> Server
  Probe --> Server
  Server -.->|packaging and hosting left to the operator| Docker
```

| Requirement | Detail | Evidence |
|---|---|---|
| Interpreter | CPython at or above the declared 3.10; in practice 3.11 or newer, because the current `fastapi`, `starlette` and `uvicorn` releases require it | `pyproject.toml` line 5; installed metadata |
| Installed packages | `fastapi`, `uvicorn` (with the `standard` extra) and `jinja2`; nothing is pre-provisioned in the checkout | `requirements.txt`; environment inspection |
| Start command | `uvicorn app.main:app` — the import string must resolve the module-level `app` object | `app/main.py` line 8; `README.md` line 9 |
| Bind address | Must be supplied on the command line; the documented command binds loopback only, so container or remote access requires an explicit `--host`/`--port` | `pyproject.toml` lines 12-14; `README.md` line 9 |
| Layout coupling | `templates/` and `static/` must ship as siblings of `main.py`; both paths are resolved from `BASE_DIR` with no fallback | `app/main.py` lines 10-13 |
| Statelessness | No session, cache, volume or write path, so replicas can be started independently and scaled horizontally without coordination | Whole-module inspection |
| Process model | One ASGI process per container or host as documented; no worker configuration, graceful-shutdown setting, reverse-proxy configuration or TLS setup is defined | No server configuration in the checkout |
| Observability hooks | `/health` for liveness; uvicorn's access log on standard streams; `/openapi.json` for the route inventory | `app/main.py` lines 8, 21-23 |


## 3.7 References

**Repository files**

- `pyproject.toml` — PEP 621 manifest: project name and version, `requires-python = ">=3.10"`, the three dependency constraints, and the descriptive `[tool.uvicorn]` host/port; confirmed the absence of `[build-system]`, scripts and dev groups.
- `requirements.txt` — the same three PEP 508 constraints, lower-bound only, with no hashes, index URL or lock semantics.
- `README.md` — the documented install and run commands, the ASGI import string, and the stated project structure.
- `app/main.py` — the whole application: framework imports, `app` construction, `BASE_DIR`, `Jinja2Templates`, the `/static` mount, and the `index` and `health` handlers.
- `app/__init__.py` — empty package marker that makes `app.main:app` importable.
- `app/templates/index.html` — static HTML5 landing page with no template syntax, whose only outbound reference is `/static/style.css`.
- `app/static/style.css` — hand-written stylesheet: five `:root` tokens, no `@media`, no `@import`, no `url()`, no web font.
- `TenantSchemaRepository.cs` — the deliberately vulnerable ADO.NET sample: parameterised `INSERT`/`SELECT` on `Tenants`, then `string.Format` splicing of the read-back schema name into nested `EXEC()`.
- `TenantSchemaRepository_Fixed.cs` — the remediated sample: `Regex` identifier allow-list, re-validation on read, and `QUOTENAME()` inside a parameterised `sp_executesql`; also the source of the C# 9 target-typed `new` and the non-compiling `{schemaName!r}` interpolation.
- `TenantSchemaRepositoryTests.cs` — xUnit suite (`[Fact]`, `[Theory]`, `[InlineData]`) documenting the injection payload and the fix, including the `dotnet test` comment and the claimed-but-absent fake `SqlCommand`.

**Repository folders**

- `/` (repository root) — inventory established the absence of `.github/`, `Dockerfile`, `docker-compose.yml`, `*.tf`, `*.csproj`, `*.sln`, `LICENSE`, `.gitignore` and any editor or tool configuration.
- `app/` — confirmed the Python package contains only `__init__.py`, `main.py`, `static/` and `templates/`: no config module, router package, model or test.
- `app/templates/` — single template with no Jinja2 expressions, loops or includes.
- `app/static/` — single stylesheet, no fonts, images, scripts or build artefacts.

**Runtime environment evidence**

- Installed package metadata for `starlette` 1.10.0, `uvicorn` 0.58.0, `jinja2` 3.1.6, `pydantic` 2.14.2 and `anyio` 4.16.0 — `Requires-Python` floors and the `uvicorn[standard]` extra requirements.
- Starlette's `Jinja2Templates` implementation — confirmed `Environment(loader=FileSystemLoader(directory), autoescape=select_autoescape())` and the request-first `TemplateResponse(request, name)` signature.
- `app/__pycache__/*.cpython-312.pyc` — evidence the module was imported under CPython 3.12.
- Git metadata — three commits on `main`; remote branches `origin/python-cve` (5 files) and `origin/test-blitzyignore` (654 files), neither of which is part of the delivered stack.

**External sources**

- [web] dotnet/SqlClient issue 2778, "System.Data.SqlClient package is now deprecated" (2024-08-15) — deprecation of the NuGet provider and the Microsoft.Data.SqlClient successor.
- [web] NuGet Gallery, System.Data.SqlClient and Microsoft.Data.SqlClient — latest published versions (4.9.1; 8.0.0 for .NET 10+, 7.1.2 for .NET 8/9) and the successor guidance.
- [web] Microsoft Learn, "Install, Update, and Deploy Microsoft.Data.SqlClient" and "SqlClient driver support lifecycle" — confirmation that new SQL Server features ship only in the maintained provider.
- [web] PyPI project data for fastapi (0.168.2), starlette (1.10.0), uvicorn (0.58.0) and jinja2 (3.1.6) — current stable versions and `Requires-Python` floors used to test the declared `>=3.10` against the modern dependency set.
- [web] Python Developer's Guide, "Status of Python versions", and PEP 619 — Python 3.10 end of life on 2026-10-01; current stable release 3.15.3.


# 4. Process Flowchart

## 4.1 System Workflows

The runtime documented in sections 1.2 and 2.2 executes seven workflows. Six belong to the shipped FastAPI application (features F-001 to F-006); the seventh belongs to the C# SQL-injection sample that sits at the repository root but is never built or executed as part of the product. Every runtime workflow is request-scoped: a workflow begins when uvicorn accepts a TCP connection and ends when the response is written. No workflow waits on a database, a message broker, a remote API, a scheduler, a background task or another request, because the checkout contains no such client — the only imports in `app/main.py` are `pathlib.Path` and four FastAPI modules (lines 1-6). This section names each workflow, traces its steps and decision points against observed behaviour, and identifies the error path each one takes. The diagrams that render these workflows appear in section 4.4.

### 4.1.1 Core Business Processes

**Workflow inventory.** Each identifier below is used consistently in sections 4.2, 4.3 and 4.4.

| ID | Workflow | Trigger | Terminal states | Features |
|---|---|---|---|---|
| WF-01 | Visitor page view | Browser `GET /` | 200 HTML, 500 render failure, 405, 404, 307 | F-001, F-004, F-003 |
| WF-02 | Liveness probe | Monitoring `GET /health` | 200, 405, 307 | F-002 |
| WF-03 | Stylesheet delivery | Browser `GET /static/style.css` | 200, 304, 206, 404, 405, 307 | F-003 |
| WF-04 | Process bootstrap and shutdown | Operator launches or stops uvicorn | Ready, import failure, clean stop | F-005 |
| WF-05 | Schema and interactive documentation | Developer `GET /openapi.json`, `/docs`, `/redoc` | 200, 307 | F-006 |
| WF-06 | Unroutable request rejection | Any other path or verb | 404, 405, 307 | Framework routing |
| WF-07 | Tenant schema registration and read | Caller of the C# sample's two methods | `DataTable`, `ArgumentException`, empty `DataTable` | None (not built) |

**WF-01 — Visitor page view (end-to-end user journey).** The journey spans two HTTP requests and involves two actors: the browser and the single `app.main` process. It is the only workflow a member of the public can initiate.

| # | Actor | Step and observed system behaviour | Evidence |
|---|---|---|---|
| 1 | Browser | Issues `GET /`; no credentials, cookies or body are required, and an arbitrary query string is tolerated (`GET /health?verbose=1` returns the same 15-byte payload) | `app/main.py` lines 16-18 |
| 2 | uvicorn | Accepts the connection, parses HTTP/1.1, builds the ASGI scope and delegates to the application; an access-log line is the only record of the request | Observed log `INFO: 127.0.0.1:… - "GET / HTTP/1.1" 200 OK` |
| 3 | Router | Matches the path against the route table built at import, in order: `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc`, the `/static` mount, `/`, `/health`; `/` matches the `index` route | Route table observed on the imported app object |
| 4 | Router | Resolves the handler: `index` is registered for GET only, so any other verb is rejected before the handler runs | `app/main.py` line 16; `POST /` → 405 `allow: GET` |
| 5 | Handler | FastAPI injects the `Request` object, satisfying the handler's single parameter | `app/main.py` line 17 |
| 6 | Jinja2 | `templates.TemplateResponse(request, "index.html")` resolves `index.html` from `BASE_DIR/templates` through the Jinja2 loader, reading the file from disk on each request; no template bytecode cache is configured in the repository | `app/main.py` lines 11, 18 |
| 7 | Jinja2 | Renders the 18-line template. It contains no `{{`, `{%` or `{#` construct, so the output is the file itself; autoescaping is nonetheless active for `.html` | `app/templates/index.html` lines 1-18 |
| 8 | uvicorn | Returns `200`, `text/html; charset=utf-8`, `content-length: 518` | Observed response |
| 9 | Browser | Parses the document, finds the single sub-resource reference `href="/static/style.css"`, and initiates WF-03 | `app/templates/index.html` line 7 |
| 10 | Browser | Fetches the stylesheet, then applies the design: five `:root` colour tokens, a centred CSS Grid body and `clamp(22px, 4vw, 30px)` quotation text (F-004) | `app/static/style.css` lines 1-46 |
| 11 | Browser | Renders the final page and idles; no script runs, no further request is issued, and no state is written | No JavaScript in the template or stylesheet |

**Decision points in WF-01 and its neighbours.** Every branch below was exercised against a running process; the "false" branch column names what the caller actually receives.

| ID | Decision | True branch | False branch |
|---|---|---|---|
| DP-01 | Does the process import successfully? (`app/main.py` lines 8-13) | Startup completes and the socket opens | No socket: import raises, e.g. `RuntimeError: Directory '…/static' does not exist` from the mount on line 13 |
| DP-02 | Does the request path match a route? | Dispatch to the matched handler | 404 with `{"detail":"Not Found"}` (22 bytes) |
| DP-03 | Does the method match the route's verb set? | Handler executes | 405 with `allow: GET` and `{"detail":"Method Not Allowed"}` (31 bytes) |
| DP-04 | Does the path lack a trailing slash where the router requires one? | Handler executes | 307 with an empty body and a `location` header (`/health/` → `/health`, `/static` → `/static/`) |
| DP-05 | Is the template present under `BASE_DIR/templates`? | Render succeeds, 200 | `TemplateNotFound` propagates, 500 `text/plain` `Internal Server Error` |
| DP-06 | Does the requested asset resolve to a file inside `BASE_DIR/static`? | 200 (or 304/206 as in WF-03) | 404 JSON; directory requests are refused because the mount is created without `html=True` |

**WF-02 — Liveness probe.** The shortest workflow in the system and the only one with no filesystem access.

| # | Actor | Step and observed system behaviour | Evidence |
|---|---|---|---|
| 1 | Probe | Issues `GET /health`, optionally with a query string; sends no headers or credentials | `app/main.py` lines 21-23 |
| 2 | Router | Matches `/health`; the registered verb set is GET only | `POST /health`, `HEAD /health`, `PUT`, `OPTIONS` → 405 |
| 3 | Handler | Returns the dictionary literal `{"status": "ok"}`; no parameter is injected, no I/O is performed, no dependency is resolved | `app/main.py` line 23 |
| 4 | FastAPI | Encodes the literal with the default JSON response: `application/json`, 15 bytes, body `{"status":"ok"}` | Observed response |
| 5 | Probe | Records the outcome. A 200 asserts process liveness only — it says nothing about template or asset availability | Verified: with `templates/` removed, `/health` still returned 200 |

**WF-03 — Stylesheet delivery, including cache and range paths.** This is the only workflow with a conditional-request branch.

| # | Actor | Step and observed system behaviour | Evidence |
|---|---|---|---|
| 1 | Browser | Issues `GET /static/style.css`. Because the mount precedes the two routes in the route table, the mount handles the request | `app/main.py` line 13 |
| 2 | Mount | Resolves the path segment after `/static/` inside `BASE_DIR/static`. Traversal attempts (`/static/../main.py`, `/static/%2e%2e/main.py`) resolve to nothing and return 404 | Verified 404 on both forms |
| 3 | Mount | Checks the client validators. With a matching `If-None-Match`, it answers `304 Not Modified` with the `etag` and no body | Verified 304 |
| 4 | Mount | Serves the file with `content-type: text/css; charset=utf-8`, `content-length: 1046`, `accept-ranges: bytes`, `last-modified` and `etag: "f062d3734e0975867e2292d72cbf68bd"` | Observed headers |
| 5 | Mount | For a byte range (`Range: bytes=0-9`), answers `206 Partial Content` with the 10-byte slice | Verified 206 |
| 6 | Browser | Applies the downloaded stylesheet; F-004 completes the presentation | `app/static/style.css` |

**WF-04 — Process bootstrap and shutdown.** No application-level initialisation exists: there is no startup hook, migration, connection pool, warm-up or configuration read. The import-time statements on lines 8-13 are the entire bootstrap.

| # | Actor | Step and observed system behaviour | Evidence |
|---|---|---|---|
| 1 | Operator | Installs the three declared dependencies (`pip install -r requirements.txt`) and starts uvicorn with the import string `app.main:app` plus host and port arguments | `README.md` lines 5-11; `pyproject.toml` lines 12-14 |
| 2 | uvicorn | Logs `Started server process [pid]`, then `Waiting for application startup.` | Observed stderr |
| 3 | CPython | Imports `app` (empty marker) then `app.main`, executing the module top to bottom: `FastAPI(...)` (line 8), `BASE_DIR` (line 10), `Jinja2Templates(...)` (line 11) and the `StaticFiles` mount (line 13) | `app/main.py` lines 1-13; `app/__init__.py` |
| 4 | Jinja2 | Constructs the environment without touching the filesystem; a missing `templates/` directory is therefore invisible at this step | Verified: import succeeded with `templates/` removed |
| 5 | Starlette | `StaticFiles(directory=…)` validates the directory immediately and raises `RuntimeError` if it is absent, aborting the import | Verified `RuntimeError: Directory '…/static' does not exist` |
| 6 | FastAPI | Registers the two decorators and the default documentation routes, then uvicorn logs `Application startup complete.` and `Uvicorn running on http://<host>:<port>` | Observed stderr |
| 7 | Operator | Stops the process (signal); uvicorn logs `Shutting down`, `Waiting for application shutdown.`, `Application shutdown complete.`, `Finished server process`. No resource is released because none was acquired | Observed stderr on SIGTERM |

**WF-05 — Schema and interactive documentation.** Generated from the two decorators at import, so there is nothing to maintain and no update step (F-006).

| # | Actor | Step and observed system behaviour | Evidence |
|---|---|---|---|
| 1 | Developer | Requests `/openapi.json`, `/docs` or `/redoc` | Route table entries `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc` |
| 2 | FastAPI | Serves the schema cached at import: `openapi` `3.1.0`, `info.title` "Quote App", `info.version` "0.1.0", `paths` exactly `/` (operationId `index__get`, 200 `text/html`) and `/health` (operationId `health_health_get`, 200 `application/json`); 422 bytes observed | Observed document |
| 3 | FastAPI | Serves the Swagger UI and ReDoc HTML shells, whose assets are fetched by the browser from a public CDN; no repository file configures these paths, and no authentication precedes them | Verified 200 `text/html` on both |

**WF-06 — Unroutable request rejection.** The framework's handling of everything the application does not declare. These are the error-handling paths the application itself never sees.

| Request shape | Result | Meaning for operators |
|---|---|---|
| `GET /nope`, `GET /index.html`, `GET //` | 404, `{"detail":"Not Found"}`, 22 bytes | There is no catch-all route and no SPA rewrite, so broken links surface as 404 |
| `GET /static/` | 404, same JSON | No directory listing and no index document on the mount |
| `POST`, `PUT`, `DELETE`, `OPTIONS` or `HEAD` on `/` or `/health` | 405, `allow: GET`, `{"detail":"Method Not Allowed"}`, 31 bytes | Method restriction is enforced by the router before any handler runs |
| `POST /static/style.css` | 405, `allow: GET, HEAD` | The mount accepts read verbs only |
| `/health/`, `/static`, `/docs/` | 307 with `location` to the canonical path | Probes and clients must follow redirects to reach the payload |

**Error handling paths observed.** The system separates startup failures from request failures, and the distinction matters for recovery.

| Failure | Detected at | Externally visible result | Recovery |
|---|---|---|---|
| `app/static` directory absent | Import, `app/main.py` line 13 | No listener at all; connection refused | Restore the directory and restart; no in-process recovery exists |
| `app/templates` directory absent | Request time, `app/main.py` line 18 | `GET /` → 500 `text/plain` `Internal Server Error`; traceback on stderr; `/health` and `/static/style.css` still 200 | Restore the directory; a restart is not required for the exception to stop, but every `/` request fails until the file is present |
| Template file present but malformed | Request time | 500, same envelope | Fix the template |
| Unknown path or wrong verb | Routing, before the handler | 404 or 405 JSON detail | Client-corrected |
| Loopback-only bind by default | Process start, no arguments | The service is unreachable from other hosts although `pyproject.toml` declares `0.0.0.0` | Pass `--host` explicitly |

### 4.1.2 Integration Workflows

**Data flow between systems.** The product has exactly one integration boundary: plain HTTP/1.1 between an HTTP client (a browser, a probe, or a command-line tool) and the uvicorn process. There is no outbound integration of any kind — no HTTP client library, database driver, message producer, identity provider, secret manager or telemetry exporter appears in the checkout, and the module's import list confirms it (`app/main.py` lines 1-6). Data crossing the boundary is correspondingly small.

| Boundary | Direction | Payload crossing it | Size observed |
|---|---|---|---|
| `GET /` | Inbound request, outbound document | No request input; response is the rendered template | 518 bytes |
| `GET /health` | Inbound request, outbound literal | No request input; response is one JSON key | 15 bytes |
| `GET /static/style.css` | Inbound request, outbound asset | No request input; response is the stylesheet file | 1046 bytes |
| `/openapi.json`, `/docs`, `/redoc` | Inbound request, outbound document | No request input; response is a generated schema or an HTML shell | 422 bytes for the schema |

Nothing flows outbound from the process to a third party. The only reference to an external origin anywhere in the delivered files is the CDN that the generated `/docs` and `/redoc` pages name for their own assets, which the browser — not the server — fetches.

**API interactions.** Two application routes and three generated documentation routes make up the entire interface. Interaction characteristics that shape the diagrams in section 4.4:

- **No request inputs are consumed.** No handler declares a path parameter, query model, body model, header or cookie (`app/main.py` lines 16-23), so no request content can alter a response. The generated schema therefore contains no `components`, no request bodies and no parameters.
- **No content negotiation is performed by application code.** The response class is fixed per route: `HTMLResponse` on `/` and the default JSON response on `/health`.
- **No authentication or authorization is applied.** Every route, including the documentation routes, answers an anonymous request with no header.
- **No cross-request coupling exists.** Responses are byte-identical across requests; there is no session, cookie, cache entry or lock that one request could observe from another.
- **The integration contract is the status code plus body.** Section 2.3 records the executable acceptance criteria for each of the 32 requirements; the callers who depend on them are the browser (WF-01, WF-03) and the monitoring probe (WF-02).

**Event processing flows.** None exist. The checkout contains no message-broker client, no `BackgroundTasks` usage, no `asyncio` task creation, no signal handler beyond uvicorn's own, and no event-emitting code path. A request produces its response synchronously inside the request cycle and then the workflow ends; nothing is queued, published or deferred.

**Batch processing sequences.** None exist. There is no scheduler, cron entry, worker process, queue consumer, migration runner or periodic job in the repository, and no file is written by the application at any point. Consequently there is no batch start/end boundary, no partial-batch failure mode, and no idempotency or resume logic to document — a fact worth stating explicitly, because a reader looking for retry and reconciliation behaviour will not find it here (see section 4.3.2).

**Integration failure modes.** Because there is one boundary, the integration failure surface is limited to four conditions: the process is not listening (connection refused), the path or verb is not routable (404/405), the rendered document cannot be resolved (500 on `/`), or a client uses the non-canonical path form and receives a 307 it does not follow. Each is recorded above in the WF-06 table.

### 4.1.3 Non-Runtime Sample Workflows in the Checkout

The repository root carries three C# files — `TenantSchemaRepository.cs` (81 lines), `TenantSchemaRepository_Fixed.cs` (100 lines) and `TenantSchemaRepositoryTests.cs` (189 lines) — which are not part of the product. The checkout has no `.csproj`, `.sln`, `global.json` or `NuGet.config`, so the code is not built by any project, is never loaded by the Python process, and every class sits in the global namespace. Their flow is documented here because it is a real process in the repository and because sections 4.2 to 4.4 must not mistake it for an application workflow.

**WF-07 — Tenant schema registration and read.** Two public methods on `TenantSchemaRepository` form a two-stage workflow over a SQL Server instance: stage 1 stores a schema name, stage 2 reads it back and uses it to build dynamic SQL.

| # | Step | Vulnerable implementation | Fixed implementation |
|---|---|---|---|
| 1 | Open connection | `new SqlConnection(_connectionString)` from the constructor argument, `conn.Open()` (lines 32-33) | Identical (lines 46-47) |
| 2 | Validate the input | No validation of `schemaName` | `ValidateSchemaName` rejects empty or non-matching names with `ArgumentException` (line 44, regex at line 23) |
| 3 | Persist the schema name | Parameterized `INSERT INTO Tenants (TenantId, SchemaName) VALUES (@tenantId, @schemaName)` via `AddWithValue` and `ExecuteNonQuery` (lines 35-38) | Same statement, unchanged and still parameterized (lines 49-52) |
| 4 | Read it back (stage 2a) | Parameterized `SELECT SchemaName FROM Tenants WHERE TenantId = @tenantId` through `ExecuteScalar`; a `null` result returns a new empty `DataTable` and ends the workflow (lines 56-64) | Identical read (lines 70-78) |
| 5 | Re-validate on the way out | Not performed — the value is trusted because it came from the database | `ValidateSchemaName(schemaName)` runs again after the read (line 81) |
| 6 | Build the dynamic statement | `string.Format("IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = '{0}') EXEC('SELECT * FROM [{0}].Orders')", schemaName)` — the value is spliced twice into a statement that itself builds a second statement for `EXEC()` (lines 69-72) | Parameterized `sp_executesql` whose `@schema` parameter is wrapped server-side by `QUOTENAME()` (lines 86-94) |
| 7 | Execute and return | `SqlDataAdapter.Fill(new DataTable())` on the concatenated text (lines 74-79) | `SqlDataAdapter.Fill` on the parameterized text (lines 92-98) |

**Decision points in WF-07.**

| ID | Decision | True branch | False branch |
|---|---|---|---|
| DP-07 | Is `schemaName` null, empty or outside `^[A-Za-z_][A-Za-z0-9_]{0,127}$`? (fixed only) | `Throw ArgumentException` — the workflow ends before any connection is opened or before the read value is used | Continue to the next step |
| DP-08 | Does `ExecuteScalar` return `null` for the tenant? | Return an empty `DataTable`; no dynamic SQL is built or executed | Use the returned string as the schema name |
| DP-09 | Does the stored schema name contain a quote (vulnerable path)? | The literal in the `EXEC()` payload is broken and whatever follows is parsed as T-SQL, which is the second-order injection sink | The statement resolves `[<schema>].Orders` and returns its rows |

**Test workflow.** `TenantSchemaRepositoryTests.cs` documents six test cases intended for `dotnet test` (line 7): a `[Fact]` pair proving the vulnerable path builds injected SQL and the fixed path throws on store, a `[Fact]` for the fixed read path whose body holds comments but no assertion, a `[Fact]` for acceptance of a valid name, a `[Theory]` of nine `InlineData` rows (three accepted: `dbo`, `_temp`, `schema123`; six rejected: the quote payload, a double-quote payload, `123schema`, `schema-name`, `schema name`, and the empty string), and a documentation-only `[Fact]` describing the two-stage nature of the defect. The constant payload is `dbo'].Orders; DROP TABLE Audit; --` (line 16). Two facts constrain how far this workflow can be relied on: the file's header describes a "fake SqlCommand implementation" that does not exist in the checkout, and the fixed implementation would not compile because line 33 interpolates `{schemaName!r}`, Python repr syntax, inside a C# interpolated string. The tests are therefore a specification of intended behaviour, not an executed part of this system.


## 4.2 Flowchart Requirements

This sub-section states what each flowchart in section 4.4 must contain and which rules each workflow enforces. It is the specification the diagrams are drawn to, so a reviewer can check a diagram against it element by element. Where a required category has nothing to express — retries, authorization checkpoints, regulatory controls — the requirement is recorded as an explicit absence with its evidence, not omitted.

### 4.2.1 Diagram Notation and Element Conventions

Every diagram in section 4.4 uses the same shapes for the same concepts, so that a reader who learns the legend once can read all of them. Node identifiers follow `WF-<nn>-<role><n>` in flowcharts and `DP-<nn>` for decisions, matching the identifiers assigned in section 4.1.

| Concept | Mermaid shape | Naming convention | Rule |
|---|---|---|---|
| Start point | `(["text"])` stadium | `Start` | Every flowchart has exactly one, labelled with the trigger |
| End point | `(["text"])` stadium | `End<Outcome>` | Every terminal path reaches one; labelled with the status or state, e.g. `End200` |
| Process step | `["text"]` rectangle | `S<n>` | One verb per box; the evidence line number appears in the accompanying table, not in the box |
| Decision | `{"condition?"}` diamond | `DP-<nn>` | The condition is a question and both outgoing edges are labelled with the outcome, never with "yes/no" alone where the status code is known |
| Subroutine or framework step | `[["text"]]` | `Fw<n>` | Used for behaviour the repository does not implement but relies on: routing, JSON encoding, static-file resolution, schema generation |
| Data store or file | `[("text")]` cylinder | `File<Name>` | Only genuine files on disk: `index.html`, `style.css`; there is no database to depict |
| System boundary | `subgraph` | `AppProcess`, `Browser`, `Operator`, `Probe` | Each actor or system is its own lane; the application lane contains only what runs inside `app.main` plus uvicorn |
| Error state | `["text"]` with `classDef err` | `E<n>` | Every error box names the status code and the body shape where one is produced |
| External or out-of-process call | `>"text"]` asymmetric | `Ext<n>` | Reserved for the CDN asset fetch on `/docs` and `/redoc`, the only third-party hop in the system |

Additional conventions applied throughout section 4.4:

- **Terminal states are distinct nodes.** A 200, a 404, a 405, a 307, a 500 and a connection failure are never collapsed into a single "end" box, because each has a different recovery action in section 4.3.2.
- **Framework decisions are shown, not hidden.** The route/method/trailing-slash decisions DP-02 to DP-04 are framework behaviour with no application code behind them, but they determine what a caller receives, so they are diagrammed as diamonds rather than omitted.
- **Sequence diagrams use real participants only.** The participants are `Browser`/`Probe`, `uvicorn`, `Router`, `Handler`, `Jinja2`, `Filesystem`. No datastore, broker or identity participant is introduced, because none exists.
- **State diagrams model request or process state, not domain state.** The system holds no domain entity, so the only meaningful state machines are the per-request lifecycle of WF-01 and the process lifecycle of WF-04.

### 4.2.2 Per-Workflow Element Requirements

**Start and end points, with timing.** The repository defines no SLA, SLO, timeout or performance target; the response-time figures below are measurements taken on one development host during this review and are recorded as observations, not as commitments.

| Workflow | Start point | End points | Timing and SLA consideration |
|---|---|---|---|
| WF-01 | Browser issues `GET /` | 200 HTML 518 bytes; 500 render failure; 404; 405; 307 | No target defined. Median 0.6 ms, p95 0.8 ms over 30 sequential requests; the only I/O is one template file read per request, and no template cache is configured |
| WF-02 | Probe issues `GET /health` | 200 JSON 15 bytes; 405; 307 | No target defined and no timeout contract. Median 0.5 ms, p95 0.6 ms; no I/O, so latency is the framework's JSON path only |
| WF-03 | Browser issues `GET /static/style.css` | 200 1046 bytes; 304; 206; 404; 405; 307 | No target defined. Median 1.2 ms, p95 1.5 ms. Revalidation (`304`) removes the payload from repeat loads; `accept-ranges` permits partial fetch |
| WF-04 | Operator launches uvicorn | Ready (`Application startup complete.`); import failure; clean stop | No target defined. Measured ~322 ms from process launch to the first successful `/health` 200, including interpreter start; no initialisation work exists to lengthen it |
| WF-05 | Developer requests a documentation path | 200 schema or 200 HTML shell; 307 | No target defined; the schema is cached at import and served without regeneration. `/docs` and `/redoc` remain usable only if the browser can reach the external asset host |
| WF-06 | Any request that matches no route or wrong verb | 404; 405; 307 | No target defined; rejected by routing before handler execution, so cost is the routing decision alone |

**Decision diamonds that must appear.** Each entry in this table is a diamond that section 4.4 draws; the last two rows are the only decisions in the non-runtime sample.

| Decision | Workflow | Condition | Branches |
|---|---|---|---|
| DP-01 | WF-04 | Does `import app.main` complete? (static directory check on `app/main.py` line 13) | Yes → server listens; No → `RuntimeError`, no listener |
| DP-02 | WF-01, WF-02, WF-03, WF-05, WF-06 | Does the path match a route or the static mount? | Yes → continue; No → 404 `{"detail":"Not Found"}` |
| DP-03 | WF-01, WF-02, WF-03, WF-06 | Is the method GET (or GET/HEAD for the mount)? | Yes → handler or file resolution; No → 405 with `allow` header |
| DP-04 | WF-02, WF-03, WF-05, WF-06 | Is a trailing slash present where the canonical path has none? | Yes → 307 to the canonical path; No → continue |
| DP-05 | WF-01 | Does the Jinja2 loader find `index.html` under `BASE_DIR/templates`? | Yes → render, 200; No → `TemplateNotFound`, 500 |
| DP-06 | WF-03 | Does the requested file exist inside `BASE_DIR/static`? | Yes → 200/304/206; No → 404 (directory requests included) |
| DP-07 | WF-07 | Does `schemaName` match `^[A-Za-z_][A-Za-z0-9_]{0,127}$`? (fixed implementation only) | Yes → continue; No → `ArgumentException` before any SQL runs |
| DP-08 | WF-07 | Does the tenant read return `null`? | Yes → empty `DataTable`, workflow ends; No → value used as the schema name |

**System boundaries and user touchpoints.**

| Workflow | Inside the boundary | Outside the boundary (touchpoints) |
|---|---|---|
| WF-01 | ASGI scope, router, `index` handler, Jinja2 render, response serialisation | Browser issuing the request and parsing the document; human reading the page |
| WF-02 | Router, `health` handler, JSON encoding | Monitoring probe, uptime service or load-balancer health check making an HTTP GET |
| WF-03 | Mount, path resolution inside `app/static`, validators, byte streaming | Browser's resource loader and CSS engine; any intermediate HTTP cache honouring `etag`/`last-modified` |
| WF-04 | Interpreted import of `app.main`, mount construction, socket bind | Operator or deployment platform supplying the command line and the host/port arguments |
| WF-05 | Schema cache, generated routes, HTML shells | Developer's browser and the public CDN that serves the Swagger UI and ReDoc assets |
| WF-06 | Router rejection and the framework's error envelope | Any client, including scanners and link checkers, that sends an undeclared path or verb |

**Error states and recovery paths that must be drawn.**

| Error state | Workflow | Visible result | Recovery path in the diagrams |
|---|---|---|---|
| Import failure (missing `static/`) | WF-04 | No listener; connection refused by the client | Restore the directory, relaunch; no in-process branch exists |
| Render failure (missing `templates/`) | WF-01 | 500 `text/plain`; traceback on stderr; `/health` unaffected | Restore the template; the diagram shows the failure isolated to the `/` branch while the probe branch still reaches 200 |
| Not found | WF-01, WF-03, WF-06 | 404, 22-byte JSON envelope | Correct the path; no redirect fallback exists |
| Method not allowed | WF-01, WF-02, WF-03, WF-06 | 405 with `allow: GET` or `allow: GET, HEAD` | Client switches to a supported verb; `HEAD` is not a substitute for `GET` on the two routes |
| Trailing-slash redirect | WF-02, WF-03, WF-05, WF-06 | 307 with `location`, empty body | Client follows the redirect; a probe configured not to follow reports failure |
| Validation rejection | WF-07 | `ArgumentException` with an "Invalid schema name" message | Caller supplies a plain identifier; nothing is written to the database |

**Timing constraints recorded in the workflows.** Beyond the measured response times, four structural timing facts belong on the diagrams: (1) the template is read and rendered afresh on every `GET /`, with no caching layer in the repository; (2) the static asset's `etag`/`last-modified` validators allow a repeat load to terminate at `304` without transferring 1046 bytes; (3) `GET /` responses carry no `cache-control`, `etag` or `last-modified` header, so the HTML is not revalidatable and every navigation reaches the handler; (4) no timeout, retry budget or back-off value is configured anywhere, so all deadlines are inherited from uvicorn's defaults and from the client.

### 4.2.3 Validation Rules

**Business rules enforced at each step.** Every rule below is enforced by code or by a framework default the code selects; none is documented as a policy in the repository.

| Step | Rule enforced | Enforced by | Result of violation |
|---|---|---|---|
| WF-01 step 4 | `/` serves GET only | Router verb matching against the `@app.get` decorator (`app/main.py` line 16) | 405 with `allow: GET` |
| WF-01 step 6 | The template must be named `index.html` and must sit under `BASE_DIR/templates` | Literal template name in the handler call plus the `Jinja2Templates` directory (`app/main.py` lines 11, 18) | `TemplateNotFound` → 500 |
| WF-01 step 7 | Every visitor receives the identical document | Handler builds no context; template contains no dynamic expression (`app/templates/index.html`) | Not violable without a code change |
| WF-02 step 3 | The health payload is exactly `{"status": "ok"}` | Dictionary literal returned from the handler (`app/main.py` line 23) | A change is a breaking contract change for probes |
| WF-03 step 2 | Only files under `app/static` are reachable | Starlette resolves the request path inside the configured directory | 404, including for `/static/`, `/static/../main.py` and `/static/%2e%2e/main.py` |
| WF-03 step 2 | No directory listing and no index document | Mount created without `html=True` (`app/main.py` line 13) | 404 on `/static/` |
| WF-03 steps 3-5 | Only read verbs; only file bytes | Mount's verb set and byte streaming | 405 `allow: GET, HEAD`; `206` for a valid range |
| WF-04 step 3 | Assets are addressed relative to the package, never to the working directory | `BASE_DIR = Path(__file__).resolve().parent` (`app/main.py` line 10) | Not violable at runtime; a relative path would silently change behaviour |
| WF-04 step 5 | `app/static` must exist before the process can start | `StaticFiles` constructor validation | `RuntimeError` at import; no listener |
| WF-05 step 2 | The published path set equals the implemented path set | Schema generated from the decorators at import | A new route changes the document with no code edit |
| WF-07 DP-07 | A schema name must be a plain identifier of at most 128 characters | `IdentifierRegex` and `ValidateSchemaName` (`TenantSchemaRepository_Fixed.cs` lines 23, 30-35) | `ArgumentException` before any SQL executes |
| WF-07 DP-08 | A tenant with no stored schema yields an empty result rather than an error | `result == null` branch (vulnerable lines 61-62; fixed lines 75-76) | Empty `DataTable` returned |

**Data validation requirements.** The shipped application validates no input, because it accepts none: neither handler declares a path parameter, query model, body model or header (`app/main.py` lines 16-23), and no request value reaches the renderer or the response. The only validation the product performs is defensive and structural — the existence of `app/static` at import, and the resolution of `index.html` at render time. The template's autoescaping (Starlette configures `select_autoescape()` for `.html`) is active but currently unexercised, since the template interpolates nothing; it becomes the control that governs any future dynamic value. In contrast, WF-07's validation is substantive: a single allow-list regex applied twice, on the way in and again on the way out, plus server-side `QUOTENAME()` escaping of the identifier inside a parameterized `sp_executesql`.

**Authorization checkpoints.** There are none, and their absence is deliberate and uniform across every surface. No route, mount or generated documentation path evaluates a credential, a cookie, a token, a session, a role or a client address; the checkout contains no authentication dependency, no middleware and no security scheme, so the generated OpenAPI document declares no `security` section. Consequence for the diagrams: no authorization diamond appears in any runtime flowchart. The reader should note the resulting exposure — `/docs`, `/redoc` and `/openapi.json` are reachable anonymously and disclose the application title and version, and section 2.5.6 assigns the decision to restrict them to the deployment layer, since no repository file can disable them.

**Regulatory and compliance checks.** The repository implements no regulatory control: no consent or cookie banner (the application sets no cookie), no audit log (there is no logging configuration and the only record is uvicorn's access line), no data-retention or purge job (nothing is persisted), no encryption configuration, no data-subject export or erasure path, and no accessibility or content-licensing statement. The template and stylesheet reference no third-party origin, so no cross-origin tracking occurs, and no request value is logged beyond the URL that uvicorn writes. Two compliance-relevant facts remain open rather than satisfied: the repository carries no `LICENSE` file, and the quotation's redistribution terms are undocumented (constraint C-05 in section 2.6); and the unpinned dependency constraints mean the framework defaults that produce redirects, error envelopes and documentation routes can change without any repository edit, so a compliance review that depends on those defaults should pin them first.


## 4.3 Technical Implementation

### 4.3.1 State Management

**State inventory.** The system holds no domain state. Everything that persists between two requests is either immutable configuration built at import or a read-only file on disk, and the only mutable state in the process belongs to the ASGI server itself.

| State | Instance | Created | Lifetime | Mutable at runtime |
|---|---|---|---|---|
| ASGI application | `app = FastAPI(title="Quote App", version="0.1.0")` (`app/main.py` line 8) | Import | Process | No |
| Asset root | `BASE_DIR = Path(__file__).resolve().parent` (line 10) | Import | Process | No |
| Template environment | `templates = Jinja2Templates(...)` (line 11) | Import | Process | Only the loader's compiled-template LRU cache |
| Static mount | `app.mount("/static", StaticFiles(...))` (line 13) | Import | Process | No |
| Route table and OpenAPI schema | Derived from the two decorators (lines 16, 21) | Import | Process | No |
| Request object | FastAPI-injected argument to `index` | Per request | Until the response is written | Yes, then discarded |
| Rendered document | String built by `_TemplateResponse.__init__` | Per request | Until the response is written | No |
| Listening socket and connection state | uvicorn | Process start | Process | Yes, per connection |
| Files on disk | `app/templates/index.html`, `app/static/style.css` | Repository | Until edited | Yes, externally |

There is no session store, no cookie, no cache service, no counter, no feature flag, no connection pool and no configuration object. The absence is verifiable in two ways: `app/main.py` imports nothing capable of holding state beyond `pathlib` and FastAPI (lines 1-6), and no module-level variable is reassigned after import.

**State transitions.** Two state machines carry the whole system, and section 4.4.5 draws both.

The per-request transition sequence for WF-01 is: `Received` (uvicorn parsed the request) → `Routed` (router selected the `index` route after the path and verb decisions DP-02 to DP-04) → `HandlerEntered` (FastAPI injected `Request`) → `Rendering` (Jinja2 resolved `index.html` and is producing the string) → `Responded` (200 written). Every state is entered and left within one request; no state survives into the next. A failure at `Rendering` transitions directly to `RenderFailed`, which emits 500 and leaves the two other routes unaffected. WF-02 skips `Rendering` entirely (`HandlerEntered` → `Responded`), and WF-03 never enters `HandlerEntered`, because the mount resolves the file without application code.

The process transition sequence for WF-04 is: `NotStarted` → `Importing` (module executed top to bottom) → `Ready` (uvicorn logs `Application startup complete.`) → `Serving` (socket accepting) → `Stopping` (signal received) → `Stopped` (`Finished server process`). `Importing` has one failure exit, to `ImportFailed`, reached when the `StaticFiles` constructor finds no directory; no process exists afterwards to record it.

**Data persistence points.** The application writes nothing: no file, no database row, no cache entry, no log file and no metric. The only durable artifacts are the two files under `app/templates` and `app/static`, which are read-only from the application's perspective and are shipped with the source. Persistence is therefore not a boundary the workflows cross; it is a precondition they rely on. Adding one would require new code rather than new configuration, because the checkout contains no ORM, migration tool, session middleware or settings module — a fact section 2.5.7 records as a cross-cutting constraint.

**Caching requirements.** Four caching layers exist, three of them framework defaults and one under the operator's control; none is configured in the repository.

| Layer | Configuration found | Observed behaviour | Consequence for the flowcharts |
|---|---|---|---|
| Jinja2 compiled templates | Environment defaults only: `auto_reload=True`, LRU cache of compiled templates, no bytecode cache | An edited `index.html` was served on the next request without restarting the process | The render step is never a barrier to content changes; there is no "restart to pick up copy" step in WF-01 |
| Response caching for `/` | No `cache-control`, `etag` or `last-modified` on the observed response | Every navigation reaches the handler and re-renders | No 304 path exists for the HTML; a proxy cannot revalidate it either |
| Static asset validators | Provided by `StaticFiles`: `etag`, `last-modified`, `accept-ranges` | `If-None-Match` → 304 with no body; `Range` → 206 | WF-03 terminates early for repeat loads; the 1046-byte asset need not be re-sent |
| Asset freshness | None: no fingerprinting or versioned filenames | Appending 13 bytes to `style.css` changed `content-length` to 1058 and produced a new `etag` | A deploy invalidates the asset through its validators, not through its URL |

There is no application-level cache, no shared cache, no CDN configuration and no in-memory memoisation of rendered output.

**Transaction boundaries.** The shipped application defines no transaction, because it mutates nothing; its only completion boundary is the request/response cycle, which is atomic from the caller's perspective in the sense that a response is either written or not. Because no state is shared between requests, there is no consistency problem for a boundary to protect: two concurrent visitors cannot observe each other's effects, and a failed request leaves nothing to roll back. One implementation detail deserves attention when reasoning about concurrency: Starlette 1.10 renders the template eagerly inside `_TemplateResponse.__init__`, so the document is fully materialised in the handler through synchronous filesystem I/O on the event loop before any byte is sent. The boundary is therefore single-threaded and blocking for the duration of one file read, and throughput is bounded by the event loop rather than by any lock or transaction.

The non-runtime sample has real transaction semantics worth recording for WF-07: each method opens its own `SqlConnection` and closes it at scope exit, no `SqlTransaction` is created, and statements therefore commit and execute in autocommit mode. `RegisterTenant` is one statement on one connection; `GetTenantRows` reads on one connection and then executes the dynamic statement on a second command over the same connection, without a transaction spanning the two. That missing boundary is precisely what makes the two-stage defect possible — a value written in stage 1 is reused in stage 2 with no invariant enforced between them.

### 4.3.2 Error Handling

**Retry mechanisms.** None exist in the application. No handler retries, backs off, re-executes or queues a failed operation; there is no `try`/`except` block in `app/main.py` (23 lines, none present), no retry library in the three declared dependencies, and no idempotency or de-duplication logic. Retry is entirely the caller's decision, which is viable only because all three routes are GET and therefore idempotent: a browser retries the stylesheet, and a probe's retry policy is whatever its operator configured. uvicorn does not replay a request that produced a 500. For the workflows in section 4.4 this means no diagram contains a retry loop, and a reviewer should read the absence as the designed behaviour rather than as an omission.

**Fallback processes.** None exist, at any layer.

| Failure | Fallback available | What the caller actually receives |
|---|---|---|
| `index.html` missing or unparsable | No alternate template, no in-code document, no static HTML copy | 500 with `content-type: text/plain; charset=utf-8` and the body `Internal Server Error` — deliberately not JSON, unlike the 404/405 envelopes |
| Stylesheet missing | No inline style, no fallback asset | HTML still 200 and fully readable; the page renders unstyled |
| Unknown path | No catch-all route, no SPA rewrite, no redirect to `/` | 404 `{"detail":"Not Found"}`, 22 bytes |
| Unsupported verb | No method override, no CORS preflight handler | 405 with `allow: GET` (or `allow: GET, HEAD` on the mount), `{"detail":"Method Not Allowed"}`, 31 bytes |
| `app/static` absent | No lazy mount retry | Process does not start; the client sees connection refused |

A related asymmetry is operationally significant: `/health` performs no dependency check, so a service whose templates are gone answers 200 on the probe while every page request fails with 500. Section 4.4.3 draws this split explicitly.

**Error notification flows.** Three channels exist, all of them uvicorn's; the application contributes none.

| Error class | Surfaced to | Mechanism | Detail disclosed |
|---|---|---|---|
| Request outcome (any status) | Whoever reads the process output | One access-log line per request: `INFO: <client> - "GET /path HTTP/1.1" <status>` | The URL and status only |
| Unhandled exception (500) | Process stderr | Full Python traceback, e.g. ending `jinja2.exceptions.TemplateNotFound: 'index.html' not found in search path: …` | Full stack to stderr; the HTTP client receives only `Internal Server Error` |
| Startup failure | Process stderr and the launching shell | The import-time exception and a non-zero exit status | Full traceback to stderr; nothing to the network because no socket was opened |

There is no application log statement, no structured logging, no log level configuration, no metrics endpoint, no tracing, no health-of-dependencies signal, no alerting integration and no error-reporting service in the checkout. An operator therefore learns of a failing page only by observing 500s in stderr or access logs, or by watching the page itself — the probe will not report it. Nothing in the repository forwards these lines anywhere, so shipping them to a collector is a deployment-layer responsibility.

**Recovery procedures.** Each failure has exactly one recovery path, and every one of them is an operator action rather than an automatic process.

| Failure | Recovery action | Restart needed | Actor |
|---|---|---|---|
| Missing `app/static` at startup | Restore the directory beside `main.py`, then relaunch uvicorn | Yes — the process never started | Operator or deployment pipeline |
| Missing `index.html` (500 on `/`) | Restore `app/templates/index.html`; the next request renders it because the loader revalidates the file | No — verified: a template edit took effect without a restart | Operator or developer |
| Malformed template | Correct the template and redeploy | No | Developer |
| Unresolvable dependencies | Reinstall from `requirements.txt`, or pin versions, since the constraints carry lower bounds only | Yes | Operator |
| Service unreachable from another host | Relaunch with `--host 0.0.0.0`; the `[tool.uvicorn]` value in `pyproject.toml` is never read | Yes | Operator |
| Unwanted documentation exposure | Block `/docs`, `/redoc` and `/openapi.json` at the reverse proxy or load balancer; no repository setting can disable them | No | Platform team |
| Probe reporting failure | Check the probe's verb (HEAD returns 405) and whether it follows the 307 from `/health/` | No | Operator |

For WF-07 the recovery semantics are code-level rather than operational: the vulnerable implementation offers no recovery once a poisoned schema name is stored, which is the point of the sample; the fixed implementation recovers by rejecting the value with `ArgumentException` before the write and again before the dynamic statement is built, so the failure is contained to the caller's request.


## 4.4 Required Diagrams

The fourteen diagrams below render every workflow named in section 4.1. They use the notation fixed in section 4.2.1, label decisions with the `DP-` identifiers introduced there, and show status codes rather than generic success or failure. Each diagram was rendered with the Mermaid CLI before publication, so the syntax is known to parse. Three conventions carry across all of them: the application lane contains only what `app/main.py` and uvicorn actually execute; every terminal node states the observable outcome; and where the repository supplies no behaviour — retry, fallback, queuing, persistence — the diagram has no such node, so the absence is visible rather than implied.

### 4.4.1 High-Level System Workflow

The whole system on one canvas: four external actors, the uvicorn process, the route and verb gates that every request passes, the three application surfaces, the framework-generated documentation, and the two read-only files the process serves. The only third-party hop in the system is the CDN that the browser contacts for Swagger UI assets after `/docs` or `/redoc` returns its HTML shell; the server itself never makes an outbound request.

```mermaid
flowchart LR
  subgraph Actors["Outside the system boundary"]
    Browser["Browser"]
    Probe["Monitoring probe"]
    Developer["Developer"]
    Operator["Operator"]
  end

  subgraph Process["uvicorn process hosting app.main"]
    Server["uvicorn HTTP/1.1 listener"]
    Router{"Path is declared?"}
    Verb{"Verb allowed?"}
    Docs["Generated routes<br/>/openapi.json /docs /redoc"]
    IndexHandler["index handler<br/>GET / only"]
    HealthHandler["health handler<br/>GET / only"]
    AssetMount["StaticFiles mount<br/>/static, GET and HEAD"]
    Jinja["Jinja2 render<br/>autoescape for .html"]
    NotFound["404 Not Found<br/>22-byte JSON"]
    NotAllowed["405 Method Not Allowed<br/>allow header"]
    subgraph Files["Read-only package files"]
      Tpl[("templates/index.html")]
      Css[("static/style.css")]
    end
  end

  CDN["Public CDN for Swagger UI assets"]

  Operator -->|"launch with import string"| Server
  Browser -->|"GET /"| Server
  Browser -->|"GET /static/style.css"| Server
  Probe -->|"GET /health"| Server
  Developer -->|"GET /openapi.json"| Server
  Server --> Router
  Router -->|"no"| NotFound
  Router -->|"yes"| Verb
  Verb -->|"no"| NotAllowed
  Verb -->|"GET"| IndexHandler
  Verb -->|"GET"| HealthHandler
  Verb -->|"GET or HEAD"| AssetMount
  Verb -->|"GET"| Docs
  IndexHandler --> Jinja
  Jinja --> Tpl
  AssetMount --> Css
  IndexHandler -->|"200 text/html 518 B"| Browser
  HealthHandler -->|"200 application/json 15 B"| Probe
  AssetMount -->|"200 text/css 1046 B or 304"| Browser
  Docs -->|"200 schema or HTML shell"| Developer
  Developer -->|"browser fetches assets"| CDN
  NotFound -->|"404"| Browser
  NotAllowed -->|"405"| Browser
```

| Element | Reading of the diagram | Evidence |
|---|---|---|
| Four actors, one interface | All four actors reach the same listener over HTTP; none is authenticated | `app/main.py` lines 16-23; no auth dependency or middleware anywhere |
| One decision gate before dispatch | The path must be declared; the verb must be allowed for it | Observed 404 on `/nope`, `/index.html`, `//`; observed 405 with `allow: GET` |
| Three application surfaces | `/`, `/health` and the `/static` mount; the docs routes are framework-generated | `app/main.py` lines 13, 16, 21; route table on the imported app |
| Two files, both read-only | The rendered document and the stylesheet are the only data the process serves | `app/templates/index.html`, `app/static/style.css` |
| No outbound edge | Nothing leaves the process; the CDN is contacted by the browser, not the server | Import list at `app/main.py` lines 1-6 |

### 4.4.2 Detailed Process Flows per Core Feature

#### 4.4.2.1 F-001 Landing Page Rendering

The end-to-end journey of WF-01, from the browser's request through routing, rendering and the second request for the stylesheet. The render branch is the only place in the system where a request-time filesystem failure can occur.

```mermaid
flowchart TD
  Start(["Browser issues GET /"]) --> Recv["uvicorn parses request<br/>and builds ASGI scope"]
  Recv --> Match{"DP-02 path matches<br/>the index route?"}
  Match -->|"no"| E404["404 Not Found<br/>detail Not Found"]
  Match -->|"yes"| Verb{"DP-03 verb is GET?"}
  Verb -->|"no"| E405["405 Method Not Allowed<br/>allow: GET"]
  Verb -->|"yes"| Inject["FastAPI injects Request<br/>into index handler"]
  Inject --> Render["templates.TemplateResponse<br/>resolves index.html"]
  Render --> Found{"DP-05 template found<br/>under BASE_DIR/templates?"}
  Found -->|"no"| E500["500 Internal Server Error<br/>text/plain body, traceback on stderr"]
  Found -->|"yes"| Build["Jinja2 renders the 18-line document<br/>content is literal, no interpolation"]
  Build --> Encode["Response object built with<br/>already-rendered content"]
  Encode --> Ok200["200 text/html charset=utf-8<br/>content-length 518"]
  Ok200 --> Parse["Browser parses document<br/>finds link rel stylesheet"]
  Parse --> Fetch["Browser starts WF-03<br/>GET /static/style.css"]
  Fetch --> Style["WF-03 returns 200 or 304"]
  Style --> Paint["Browser applies theme F-004<br/>grid centring, clamp typography"]
  Paint --> EndOk(["End: page displayed"])
  E404 --> End404(["End: 404"])
  E405 --> End405(["End: 405"])
  E500 --> End500(["End: 500"])
```

Timing: no target is defined. Rendering is synchronous inside the handler — Starlette 1.10 materialises the document in `_TemplateResponse.__init__` — so the response object already holds the 518-byte body before any byte is written. Measured median 0.6 ms, p95 0.8 ms.

#### 4.4.2.2 F-002 Liveness Health Endpoint

The probe path, including the two ways a correct probe configuration still fails: a trailing slash that the client does not follow, and a verb other than GET (HEAD included).

```mermaid
flowchart TD
  Start(["Probe issues GET /health"]) --> Recv["uvicorn parses request"]
  Recv --> Match{"DP-02 path matches<br/>the health route?"}
  Match -->|"no"| E404["404 Not Found"]
  Match -->|"yes"| Slash{"DP-04 trailing slash<br/>on the path?"}
  Slash -->|"yes"| R307["307 Temporary Redirect<br/>location /health"]
  R307 --> Follow{"Client follows redirect?"}
  Follow -->|"no"| EndFail(["End: probe reports failure"])
  Follow -->|"yes"| Verb
  Slash -->|"no"| Verb{"DP-03 verb is GET?"}
  Verb -->|"no, including HEAD"| E405["405 Method Not Allowed<br/>allow: GET"]
  Verb -->|"yes"| Handler["health handler returns<br/>dictionary literal status ok"]
  Handler --> Encode["FastAPI default JSON response<br/>no I/O, no dependency check"]
  Encode --> Ok200["200 application/json<br/>content-length 15"]
  Ok200 --> EndOk(["End: probe records healthy"])
  E404 --> End404(["End: 404"])
  E405 --> End405(["End: 405"])
```

Timing: no target and no dependency deadline. Measured median 0.5 ms, p95 0.6 ms. Because the handler performs no I/O, the probe's verdict is unaffected by the state of the templates or the assets — the limitation section 2.3.2 records as F-002-RQ-002.

#### 4.4.2.3 F-003 Static Asset Delivery

The only workflow with a conditional-request branch and a partial-content branch. Both were exercised against the running process.

```mermaid
flowchart TD
  Start(["Browser requests /static/style.css"]) --> Mount["Mount handles any path<br/>under the /static prefix"]
  Mount --> Resolve["Resolve remainder inside BASE_DIR/static"]
  Resolve --> Exists{"DP-06 file exists<br/>and stays inside the directory?"}
  Exists -->|"no: missing file, directory, or traversal"| E404["404 Not Found<br/>22-byte JSON"]
  Exists -->|"yes"| Range{"Range header<br/>present?"}
  Range -->|"yes"| P206["206 Partial Content<br/>requested byte slice"]
  Range -->|"no"| Cond{"If-None-Match or<br/>If-Modified-Since matches?"}
  Cond -->|"yes"| S304["304 Not Modified<br/>etag only, no body"]
  Cond -->|"no"| S200["200 text/css charset=utf-8<br/>content-length 1046"]
  S200 --> Headers["Send etag, last-modified,<br/>accept-ranges: bytes"]
  Headers --> Cache["Browser caches the asset<br/>for later revalidation"]
  Cache --> EndOk(["End: stylesheet available"])
  P206 --> EndPartial(["End: partial asset delivered"])
  S304 --> EndCached(["End: cached copy reused"])
  E404 --> End404(["End: 404"])
```

Timing: the validators are the only timing lever in the system — a repeat load terminates at `304` in one round trip with no body. Measured median 1.2 ms, p95 1.5 ms for the full 1046 bytes. Traversal attempts (`/static/../main.py`, `/static/%2e%2e/main.py`) reach the 404 branch.

#### 4.4.2.4 F-004 Themed Presentation and Responsive Layout

F-004 is browser-side; its workflow begins after the stylesheet arrives. It is diagrammed because it is the step that turns the served bytes into the product's only visible artifact, and because it has a real failure mode — a class-name mismatch renders silently unstyled.

```mermaid
flowchart TD
  Start(["Stylesheet received by the browser"]) --> Parse["Parse the 46-line file<br/>seven rule blocks"]
  Parse --> Tokens["Build the :root token set<br/>bg, card, text, muted, accent"]
  Tokens --> Match{"Does every class used in<br/>index.html have a rule?"}
  Match -->|"no"| Unstyled["Element renders unstyled<br/>no error is raised"]
  Match -->|"yes"| Layout["Body uses CSS Grid<br/>place-items center, min-height 100vh"]
  Layout --> Width["Card bounded to max-width 720px<br/>width 100 percent"]
  Width --> Type["Quotation sized by clamp 22px to 30px<br/>no media query needed"]
  Type --> Paint["Paint the dark card theme<br/>gradient body, bordered card"]
  Paint --> Font["Font stack resolved locally<br/>no web font request"]
  Font --> EndOk(["End: page rendered as designed"])
  Unstyled --> EndPlain(["End: default browser styling"])
```

Timing: the only timing-relevant fact is that the design costs no additional request — the page load is exactly two HTTP calls, because the stylesheet declares no `@import`, `url()`, font or image. Responsiveness is achieved by one `clamp()` expression rather than by media queries, so there is no breakpoint transition to diagram.

#### 4.4.2.5 F-005 Application Packaging and Runtime Bootstrap

The startup and shutdown state changes of WF-04, with the single import-time failure branch.

```mermaid
flowchart TD
  Start(["Operator runs uvicorn app.main:app<br/>with host and port arguments"]) --> Proc["Process starts<br/>Started server process"]
  Proc --> Import["Import app package marker<br/>then app.main top to bottom"]
  Import --> Line8["Line 8: construct FastAPI object<br/>title Quote App, version 0.1.0"]
  Line8 --> Line10["Line 10: resolve BASE_DIR<br/>from __file__"]
  Line10 --> Line11["Line 11: build Jinja2Templates<br/>loader is lazy, no disk read"]
  Line11 --> Line13["Line 13: construct StaticFiles<br/>and mount at /static"]
  Line13 --> DirCheck{"DP-01 app/static<br/>directory exists?"}
  DirCheck -->|"no"| ImportFail["RuntimeError raised during import<br/>no socket is opened"]
  ImportFail --> EndDead(["End: process exits, client sees connection refused"])
  DirCheck -->|"yes"| Routes["Register decorators on lines 16 and 21<br/>plus generated docs routes"]
  Routes --> Schema["Generate OpenAPI 3.1.0 document<br/>cached for the process lifetime"]
  Schema --> Ready["Application startup complete<br/>uvicorn reports the bind address"]
  Ready --> Serve["Serving: socket accepts connections"]
  Serve --> Stop{"Stop signal received?"}
  Stop -->|"no"| Serve
  Stop -->|"yes"| Drain["Waiting for application shutdown<br/>no resources to release"]
  Drain --> EndOk(["End: shutdown complete, process finished"])
```

Timing: measured ~322 ms from launch to the first successful `/health` response, almost all of it interpreter start. There is no migration, warm-up, connection establishment or configuration read, so the bootstrap has no timing dependency on any external system. Host and port arrive on the command line; the `[tool.uvicorn]` values in `pyproject.toml` are never read.

#### 4.4.2.6 F-006 Framework-Generated API Schema and Documentation

```mermaid
flowchart TD
  Start(["Developer or client requests a docs path"]) --> Which{"Which path?"}
  Which -->|"/openapi.json"| Schema["Serve the schema cached at import<br/>openapi 3.1.0"]
  Which -->|"/docs"| Swagger["Serve the Swagger UI HTML shell"]
  Which -->|"/redoc"| Redoc["Serve the ReDoc HTML shell"]
  Which -->|"trailing slash form"| R307["307 redirect to the canonical path"]
  R307 --> Which
  Schema --> Body["Body lists exactly two paths<br/>/ returns text/html and /health returns JSON"]
  Body --> Meta["Title Quote App, version 0.1.0<br/>no security section, no request models"]
  Meta --> EndSchema(["End: 200 schema served"])
  Swagger --> Cdn{"Browser can reach<br/>the public CDN?"}
  Redoc --> Cdn
  Cdn -->|"yes"| Interactive["Interactive documentation renders"]
  Cdn -->|"no"| Blank["200 HTML shell renders empty"]
  Interactive --> EndDocs(["End: documentation usable"])
  Blank --> EndBlank(["End: shell without content"])
```

Timing: the schema is generated once at import and served from cache, so response cost does not grow with the number of callers. The documentation pages themselves depend on an external host, which is the only place in the system where a third party can affect what a user sees.

#### 4.4.2.7 WF-07 Tenant Schema Registration and Read (Non-Runtime Sample)

Included for completeness because the two-stage flow and its decisions are the only branching logic in the checkout besides routing. It is not part of the shipped product: no `.csproj` exists, the Python process never loads these types, and the fixed implementation would not compile as written (line 33 uses Python repr syntax).

```mermaid
flowchart TD
  Start(["Caller invokes a repository method"]) --> Which{"Which method?"}
  Which -->|"RegisterTenant"| ValidateIn{"DP-07 fixed build:<br/>identifier regex matches?"}
  ValidateIn -->|"no"| ExArg["Throw ArgumentException<br/>before any connection opens"]
  ValidateIn -->|"yes"| Insert["Open connection, parameterized<br/>INSERT INTO Tenants"]
  Insert --> Commit1["Autocommit, connection closed<br/>value now durable"]
  Which -->|"GetTenantRows"| Read["Open connection, parameterized<br/>SELECT SchemaName FROM Tenants"]
  Read --> NullQ{"DP-08 ExecuteScalar<br/>returned null?"}
  NullQ -->|"yes"| Empty(["End: empty DataTable returned"])
  NullQ -->|"no"| Revalidate{"DP-07 fixed build:<br/>re-validate read value?"}
  Revalidate -->|"no: vulnerable build"| Concat["string.Format splices the value<br/>into EXEC nested dynamic SQL"]
  Concat --> InjectQ{"DP-09 stored value<br/>contains a quote?"}
  InjectQ -->|"yes"| Inject["Attacker T-SQL parses inside EXEC<br/>second-order injection sink"]
  InjectQ -->|"no"| Fill["Adapter fills the table<br/>schema.Orders rows returned"]
  Revalidate -->|"yes: fixed build"| Quote["Parameterized sp_executesql with<br/>QUOTENAME on the identifier"]
  Quote --> Fill
  Fill --> EndOk(["End: DataTable returned"])
  Inject --> EndBad(["End: arbitrary statement executed"])
  ExArg --> EndReject(["End: caller handles the exception"])
```

Transaction boundary: one connection per method, no `SqlTransaction`, autocommit per statement. The two stages share no transaction, which is exactly why a value written safely in stage 1 can be dangerous in stage 2.

### 4.4.3 Error Handling Flowcharts

#### 4.4.3.1 Request-Level Error Routing

Every way a request can terminate, with the framework decision that selects it. The diagram deliberately shows no retry edge, because the application contains none.

```mermaid
flowchart TD
  Start(["Request arrives at uvicorn"]) --> Route{"DP-02 path matches<br/>a declared route or mount?"}
  Route -->|"no"| Nf["Build the framework 404 envelope"]
  Route -->|"yes"| Slash{"DP-04 non-canonical<br/>path form?"}
  Slash -->|"yes"| R307["307 with location header<br/>empty body"]
  R307 --> ClientFix{"Client follows<br/>the redirect?"}
  ClientFix -->|"no"| Stuck(["End: caller sees 307, not the resource"])
  ClientFix -->|"yes"| Verb
  Slash -->|"no"| Verb{"DP-03 verb in the<br/>allowed set?"}
  Verb -->|"no"| Nm["Build the framework 405 envelope<br/>with allow header"]
  Verb -->|"yes"| Run["Execute handler or serve file"]
  Run --> Raised{"Unhandled exception<br/>raised?"}
  Raised -->|"no"| Ok["200 with the expected body"]
  Raised -->|"yes"| Err["ErrorsMiddleware returns 500<br/>plain text body"]
  Err --> Trace["Traceback written to stderr<br/>client receives no detail"]
  Nf --> Log["uvicorn writes one access-log line<br/>client, path, status"]
  Nm --> Log
  Ok --> Log
  Trace --> Log
  Log --> EndLog(["End: status visible only in process output"])
```

| Outcome | Body shape | Recovery attempted by the system |
|---|---|---|
| 404 | JSON `{"detail":"Not Found"}`, 22 bytes | None; no catch-all, no rewrite, no redirect to `/` |
| 405 | JSON `{"detail":"Method Not Allowed"}`, 31 bytes, with `allow` header | None; the caller must use a supported verb |
| 307 | Empty, with `location` header | None; the caller must follow the redirect |
| 500 | `text/plain` `Internal Server Error` — not JSON | None; no handler, no fallback document, no retry |
| Connection refused | No HTTP response at all | None; requires an operator action |

#### 4.4.3.2 Startup Failure and Degraded Operation

The distinction that matters most operationally: a missing `static/` prevents the process from existing, while a missing `templates/` leaves a process that answers its probe successfully while failing every page request.

```mermaid
flowchart TD
  subgraph Startup["Startup failure path"]
    Boot["Import app.main"] --> StaticCheck{"app/static<br/>present?"}
    StaticCheck -->|"yes"| Ready["Listener opens, startup complete"]
    StaticCheck -->|"no"| NoProcess["RuntimeError during import<br/>process exits"]
    NoProcess --> Refused["All clients: connection refused<br/>no status code at all"]
  end

  subgraph Degraded["Degraded serving path with templates missing"]
    Ready --> TplCheck{"app/templates<br/>present when / is requested?"}
    TplCheck -->|"yes"| Fine["GET / returns 200 rendered page"]
    TplCheck -->|"no"| TplErr["TemplateNotFound raised in index handler"]
    TplErr --> Err500["500 plain text Internal Server Error<br/>traceback on stderr"]
    Ready --> ProbeQ{"Request targets /health?"}
    ProbeQ -->|"yes"| Probe200["200 status ok<br/>probe reports healthy"]
    Ready --> AssetQ{"Request targets /static?"}
    AssetQ -->|"yes"| Asset200["200 text/css<br/>stylesheet unaffected"]
  end

  Err500 --> Split["Observable split: page fails while<br/>probe and assets stay green"]
  Probe200 --> Split
  Asset200 --> Split
  Split --> Action["Recovery: restore index.html<br/>no restart required, loader revalidates"]
  Action --> Recovered(["End: page restored on next request"])
  Refused --> Manual(["End: operator restores directory and relaunches"])
```

This is the diagram to consult during an incident. A green probe with a broken page is expected behaviour of this design, not a contradiction: `/health` performs no I/O, so it cannot observe the template. Detection must therefore come from an external check on `/`, and recovery is a file restoration rather than a restart.

### 4.4.4 Integration Sequence Diagrams

#### 4.4.4.1 Page Load

The two-request journey of WF-01 with its participants ordered from client to disk. Every message maps to an observed exchange; the participants are the only ones that actually run.

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant U as uvicorn
  participant R as Router
  participant H as index handler
  participant J as Jinja2 engine
  participant F as Filesystem

  B->>U: GET / HTTP/1.1
  U->>U: parse request, build ASGI scope
  U->>R: dispatch
  R->>R: match path, then verify verb is GET
  R->>H: invoke index with injected Request
  H->>J: TemplateResponse request, index.html
  J->>F: resolve BASE_DIR/templates/index.html
  F-->>J: file content, revalidated by mtime
  J->>J: render literal markup, autoescape active
  J-->>H: rendered string in response object
  H-->>U: 200 HTMLResponse
  U-->>B: 200 text/html, content-length 518
  B->>B: parse document, find stylesheet link
  B->>U: GET /static/style.css
  U->>R: dispatch
  R->>F: mount resolves file inside BASE_DIR/static
  F-->>R: file bytes and stat data
  R-->>U: response with etag and last-modified
  U-->>B: 200 text/css, content-length 1046
  B->>B: apply stylesheet, paint themed page
  Note over B,U: two requests total, no script, no further fetch
```

#### 4.4.4.2 Probe, Revalidation and the HEAD Failure Mode

Three exchanges that operators depend on: the liveness call, a cache revalidation that terminates without a body, and a `HEAD` probe that a healthy service answers with 405.

```mermaid
sequenceDiagram
  autonumber
  participant P as Monitoring probe
  participant B as Browser
  participant U as uvicorn
  participant R as Router
  participant M as StaticFiles mount
  participant H as health handler

  P->>U: GET /health
  U->>R: dispatch
  R->>H: invoke health, no parameters
  H-->>R: dictionary literal status ok
  R-->>U: JSON response, content-length 15
  U-->>P: 200 application/json
  Note over P,U: no filesystem, datastore or dependency is consulted

  B->>U: GET /static/style.css with If-None-Match
  U->>R: dispatch
  R->>M: prefix /static matches the mount
  M->>M: compare client validator with file etag
  M-->>U: 304 with etag, no body
  U-->>B: 304 Not Modified
  Note over B,M: revalidation avoids resending 1046 bytes

  P->>U: HEAD /health
  U->>R: dispatch
  R-->>U: 405 with allow GET, no body sent
  U-->>P: 405 Method Not Allowed
  Note over P,U: a HEAD-based probe misreports a healthy service
```

The third exchange is a configuration trap rather than a defect: the routes register GET only, so a probe that sends `HEAD` sees 405 on a service that is fully functional for `GET`. The response declares `content-length: 31` while sending no body, as HEAD semantics require, so a client that waits for that declared body stalls until its own timeout.

### 4.4.5 State Transition Diagrams

#### 4.4.5.1 Request Lifecycle

The per-request state machine. No state survives the response, which is why there is no persistence edge and no transition between two requests.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Received: connection accepted
  Received --> Routed: path and verb matched
  Received --> NotFound: no route matches
  Received --> MethodNotAllowed: verb not in allowed set
  Received --> Redirected: non-canonical path form
  Routed --> Rendering: index handler invoked
  Routed --> Answered: health handler or mount
  Rendering --> Answered: template rendered
  Rendering --> RenderFailed: template missing or invalid
  Answered --> [*]: response written
  RenderFailed --> [*]: 500 plain text, traceback on stderr
  NotFound --> [*]: 404 JSON envelope
  MethodNotAllowed --> [*]: 405 with allow header
  Redirected --> [*]: 307 with location header

  note right of Rendering
    Synchronous file read on the event loop
    inside TemplateResponse construction
  end note
  note right of Answered
    No state carries into the next request
  end note
```

#### 4.4.5.2 Process Lifecycle

The process state machine of WF-04, showing the single import-time failure exit and a shutdown that has nothing to release.

```mermaid
stateDiagram-v2
  [*] --> NotStarted
  NotStarted --> Importing: operator launches uvicorn
  Importing --> ImportFailed: app/static missing
  Importing --> Ready: module executed, routes registered
  ImportFailed --> [*]: process exits, no socket
  Ready --> Serving: Application startup complete
  Serving --> Serving: request handled
  Serving --> Stopping: SIGTERM or SIGINT
  Stopping --> Stopped: application shutdown complete
  Stopped --> [*]

  note right of Importing
    Only lines 8 to 13 of app/main.py execute here
    No migration, config read or connection is attempted
  end note
  note right of Serving
    Nothing is persisted, so shutdown releases nothing
  end note
```


## 4.5 References

Every claim in this section rests on a file in the checkout or on a run of the checkout itself. No external or web source was consulted, because every behaviour documented here is observable locally.

**Application source**

- `app/main.py` — the entire runtime: the `FastAPI(title="Quote App", version="0.1.0")` object (line 8), `BASE_DIR` (line 10), the `Jinja2Templates` environment (line 11), the `/static` mount (line 13) and the two GET handlers (lines 16-23). Establishes WF-01, WF-02, WF-04, the import-time failure exit at line 13, and the absence of middleware, hooks, error handlers, logging and input parameters.
- `app/__init__.py` — the empty package marker that makes `app.main` importable (F-005-RQ-004).
- `app/templates/index.html` — the 18-line rendered document: head metadata, the stylesheet link at line 7 that starts WF-03, the `card`, `kicker` and `author` classes, and the absence of any Jinja2 expression that would make the render request-dependent.
- `app/static/style.css` — the 46-line stylesheet: five `:root` tokens, CSS Grid centring, `clamp(22px, 4vw, 30px)` typography, no `@media`, `@import`, `url()` or external asset, which is the evidence for the F-004 flow and for the two-request page load.
- `app/` — the package directory that contains `main.py`, `templates/` and `static/` as siblings; the sibling relationship is the precondition for both the mount and the template loader.
- `app/templates/`, `app/static/` — the two read-only directories the process serves, and the two paths whose presence determines the startup and request failure branches.

**Manifests and documentation**

- `pyproject.toml` — declares `requires-python = ">=3.10"`, the three lower-bound dependencies and the `[tool.uvicorn]` host and port values that uvicorn never reads; establishes that no build system, entry point, test group or extra configuration exists.
- `requirements.txt` — the same three unpinned dependencies as PEP 508 lines, establishing that no lock, hash or index URL constrains the installed graph.
- `README.md` — the install and run procedure (`pip install -r requirements.txt`, `uvicorn app.main:app --reload`), which is the start point of WF-04 and the only procedural documentation in the repository.

**Non-runtime sample sources**

- `TenantSchemaRepository.cs` — the deliberately vulnerable second-order SQL-injection sample: `RegisterTenant` (lines 30-39), the parameterized read at stage 2a (lines 56-64), the `null` early exit (lines 61-62) and the `string.Format` sink at stage 2b (lines 69-79). Establishes WF-07 and decisions DP-08 and DP-09.
- `TenantSchemaRepository_Fixed.cs` — the remediated counterpart: `IdentifierRegex` (line 23), `ValidateSchemaName` (lines 30-35), validation on write (line 44) and re-validation after the read (line 81), and the parameterized `sp_executesql` with `QUOTENAME()` (lines 86-94). Establishes DP-07 and the file's compile defect at line 33.
- `TenantSchemaRepositoryTests.cs` — the xUnit cases and `InlineData` matrix that specify intended behaviour, the `PAYLOAD` constant (line 16), and the `dotnet test` instruction that no project file in the checkout can satisfy.

**Verified runtime observations**

All status codes, headers, payload sizes, timing figures and error branches cited above were produced by running `uvicorn app.main:app` against this checkout with the resolved dependency set (fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6 on CPython 3.12.3), then exercising `/`, `/health`, `/static/style.css`, `/openapi.json`, `/docs`, `/redoc`, unknown paths, unsupported verbs, trailing-slash forms, conditional and range requests, traversal attempts, and a scratch copy with `templates/` and `static/` removed in turn. Measurements are single-host observations, recorded as such, not as commitments — the repository defines no SLA, SLO or timeout.


# 5. System Architecture

## 5.1 High-Level Architecture

### 5.1.1 System Overview

**Architecture style.** `quote-app` is a single-process, single-module, stateless, server-rendered web monolith hosted on the ASGI stack. The entire runtime is composed of four module-level statements in one 23-line file (`app/main.py` lines 8-13) plus two route decorators (lines 16-23); there is no service decomposition, no background worker, no message consumer and no outbound client. Deployment granularity therefore equals source-tree granularity: the unit of release is the `app` package with its two sibling asset folders, started by any process manager that can invoke `uvicorn app.main:app`.

```mermaid
flowchart TB
  subgraph Owned["Owned and shipped in the repository"]
    Main["app/main.py<br/>import-time composition"]
    Tpl["app/templates/index.html"]
    Css["app/static/style.css"]
    Man["pyproject.toml<br/>requirements.txt"]
  end
  subgraph Runtime["Process runtime supplied by dependencies"]
    Uvi["uvicorn<br/>HTTP/1.1 server"]
    Fw["FastAPI + Starlette<br/>app object, router, responses"]
    Jin["Jinja2<br/>template environment"]
    Py["CPython >= 3.10 interpreter"]
  end
  subgraph External["Actors outside the process boundary"]
    Browser["Web browser"]
    Probe["Monitoring probe"]
    Pypi["PyPI package index"]
  end
  Man -.->|"install-time resolution"| Pypi
  Pypi -.-> Py
  Py --> Uvi
  Uvi -->|"imports app.main:app"| Main
  Main --> Fw
  Main --> Jin
  Main --> Tpl
  Main --> Css
  Browser -->|"GET / , GET /static/style.css"| Uvi
  Probe -->|"GET /health"| Uvi
```

| Layer | Realisation in this system | Evidence |
|---|---|---|
| Transport and process host | uvicorn parsing HTTP/1.1 on a single TCP port; the documented start command is `uvicorn app.main:app --reload` | `README.md` line 9; `pyproject.toml` lines 12-14 |
| Application framework | One FastAPI instance owning routing, `Request` injection, response encoding and the generated schema | `app/main.py` line 8 |
| Request handlers | Two `async def` coroutines, `index` and `health`, holding all application logic | `app/main.py` lines 16-23 |
| View and asset layer | A `Jinja2Templates` environment rooted on the package directory and a `StaticFiles` mount at `/static` | `app/main.py` lines 11-13 |
| Content artifacts | One 18-line HTML document with no template syntax and one 46-line stylesheet with no imports | `app/templates/index.html`; `app/static/style.css` |
| Packaging and dependency surface | Three lower-bound-only requirements declared twice (manifest and requirements file) | `pyproject.toml` lines 6-10; `requirements.txt` lines 1-3 |

**Key architectural principles and patterns.** Each principle below is observable in the code rather than asserted in prose documentation.

- **Import-time composition (no lifecycle hooks).** The application object, the path anchor, the template environment and the static mount are all constructed when the module is imported, and nothing is deferred to a startup event. `app/main.py` registers no `lifespan`, `on_event`, startup or shutdown handler; the router's lifespan context is the framework default.
- **Absolute path anchoring.** `BASE_DIR = Path(__file__).resolve().parent` (`app/main.py` line 10) makes every content path independent of the process working directory. Both asset paths derive from it (lines 11 and 13), and no fallback path exists — the coupling this creates is documented in 5.2.1.
- **Convention over configuration.** No configuration file, environment variable or settings object exists in the checkout. Behaviour that other systems configure — documentation routes, 404/405 handling, JSON encoding, redirect forms — is supplied by FastAPI/Starlette defaults, and the OpenAPI document is generated from the two decorators.
- **Declaration over imperative code.** Routing is declared by decorator, static serving by `app.mount`, responses by `response_class`, and the health payload by a literal. The module contains no branching, looping, I/O orchestration or error handling of its own.
- **Statelessness.** The process holds no session, cookie, cache entry, lock or write path; the only mutable state is the Jinja2 template cache, which revalidates by mtime because `auto_reload` remains at the Starlette default. Any replica is functionally identical to any other, which is what makes horizontal replication safe in 5.2.1.
- **Layered presentation with a naming contract.** Markup, style and logic sit in three separate artifacts, coupled only by three CSS class names (`card`, `kicker`, `author`) and one stylesheet URL (`/static/style.css`). The template carries no Jinja placeholders, so the view layer never receives data.
- **Security posture by delegation.** No authentication, authorization, CORS, CSRF or rate-limiting code is written; the only input-handling control in force is Jinja2 autoescaping, which `Jinja2Templates` enables for `.html` templates (`app/main.py` line 11) and which never has a value to escape.

**System boundaries.** The table separates what the repository owns from what it merely consumes, because almost every operational characteristic of this system comes from the consumed side.

| Boundary | Inside | Outside | Evidence |
|---|---|---|---|
| Code ownership | `app/__init__.py`, `app/main.py` (23 lines), `app/templates/index.html`, `app/static/style.css` | FastAPI, Starlette, Jinja2, Pydantic, AnyIO, uvicorn, CPython, the operating-system filesystem, the end-user browser | `app/main.py` lines 1-6; `requirements.txt` |
| Request handling | `/`, `/health`, `/static`, plus framework-generated `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc` | Client-side rendering, network transport, TLS termination, DNS — none configured in the repository | Route table observed on the imported app object |
| Process lifecycle | Bind address and port supplied on the command line; no worker, reload or logging configuration in code | Supervision, restart policy, scaling, container build, reverse proxy | `pyproject.toml` lines 12-14; no `Dockerfile` or CI file in the checkout |
| Delivered-vs-sample content | The Python product | Three root C# files (`TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs`) which have no `.csproj`/`.sln`, are not imported by the Python process, and predate the app in history (commit `0ca0b8c` versus `bb9e679`); also the two non-default remote branches `origin/python-cve` and `origin/test-blitzyignore` | Repository inventory; `git log` |

**Major interfaces.** Five interfaces constitute the whole contract of the system:

- **HTTP/1.1 over a single TCP port** — two application routes (`GET /`, `GET /health`) and the `/static` prefix, plus four framework routes for schema and documentation. Verb restriction is enforced by the router: both application routes accept `GET` only, and any other verb returns 405 with `allow: GET`.
- **Generated OpenAPI 3.1.0 document** at `/openapi.json` — `info.title` "Quote App", `info.version` "0.1.0", `paths` exactly `/` and `/health`, 422 bytes as served. It is the machine-readable statement of the interface and contains no `components`, parameters or request bodies because no handler declares an input.
- **Filesystem read paths** — `BASE_DIR/templates` for the renderer and `BASE_DIR/static` for the mount. The application never writes a file, and no other path is read.
- **Process interface** — the import string `app.main:app`, CLI bind arguments, POSIX signals for shutdown, and log records on the standard streams.
- **Python import surface** — the module exports `app`, `BASE_DIR`, `templates`, `index` and `health`; `app/__init__.py` is an empty marker, so importing `app` has no side effect of its own.

### 5.1.2 Core Components

Components are listed at the granularity of distinct architectural responsibilities. C-01 to C-11 are runtime or packaging elements of the delivered Python product; the non-runtime C# sample is treated separately in 5.2.6 because it never executes as part of this system.

| Component | Primary responsibility | Key dependencies | Integration points |
|---|---|---|---|
| **C-01** ASGI application object (`app`) | Single ASGI callable that owns the route table, the static mount and the generated schema; the object uvicorn resolves | FastAPI 0.110.0+ (installed 0.168.2), Starlette 1.10.0, Pydantic 2.14.2, AnyIO | Exposes the ASGI signature to uvicorn; holds the mount and the two routes |
| **C-02** ASGI server and process host (uvicorn) | Parses HTTP/1.1, builds the ASGI scope, runs the two coroutines on the event loop, writes the response and emits the access log | uvicorn 0.29.0+ with the `standard` extra (installed 0.58.0), CPython 3.10+ (3.12 in the environment) | Import string `app.main:app`; CLI `--host`/`--port`; SIGTERM/SIGINT; stderr log stream |
| **C-03** Router and dispatch subsystem | Matches path then verb against the seven-entry route table in registration order; rejects unknown paths and verbs before any handler runs | Starlette routing; the `/static` mount; the two `APIRoute` objects | Invoked per request by C-02; dispatches to C-04, C-05, C-08 or the documentation routes |
| **C-04** `index` handler (`GET /`) | Renders the landing page and returns it as `text/html`; the only application code that touches the filesystem on the request path | Injected `Request`; C-06 template renderer; `HTMLResponse` | Registered on C-01's router; calls C-06; output consumed by the browser |
| **C-05** `health` handler (`GET /health`) | Returns the constant `{"status": "ok"}` for liveness probing; performs no I/O and resolves no dependency | Framework default JSON response encoding only | Registered on C-01's router; consumed by monitoring probes and container health checks |
| **C-06** Template renderer (`templates`, `Jinja2Templates`) | Materialises `index.html` into a `str` per request from a filesystem loader rooted at `BASE_DIR/templates` | Jinja2 3.1.0+ (3.1.6 installed); Starlette `Jinja2Templates`; `BASE_DIR` | Constructed in C-01's module; reads C-07 from disk on every request |
| **C-07** Landing page template (`app/templates/index.html`) | Fixed HTML5 document holding the page content, metadata and the single stylesheet reference; contains no template syntax | None at runtime; references `/static/style.css` | Read by C-06; its class names form the contract with C-09 |
| **C-08** Static asset mount (`/static`, `StaticFiles`) | Serves files from `BASE_DIR/static` with `etag`, `last-modified` and `accept-ranges` support; no directory listing | Starlette `StaticFiles`; `BASE_DIR`; `anyio` for off-loop file I/O | Mounted on C-01 before the two routes; serves C-09 to the browser |
| **C-09** Stylesheet (`app/static/style.css`) | Encodes the entire visual design as five custom-property tokens plus six component rules; no imports, fonts, images or scripts | None; hashed only by the framework's `etag` | Served by C-08; applied by the browser to C-07's classes |
| **C-10** Path anchor (`BASE_DIR`) | Resolves the package directory from `__file__` so both content paths survive any working directory | `pathlib.Path` from the standard library | Consumed by C-06 and C-08; the single point where deployment location enters the system |
| **C-11** Schema and documentation subsystem | Serves the OpenAPI document generated at import plus the Swagger UI and ReDoc HTML shells | FastAPI's default `openapi_url`, `docs_url`, `redoc_url`; browser-side CDN assets | Four framework routes on C-01's router; no authentication or configuration |

| Component | Critical consideration |
|---|---|
| **C-01** ASGI application object | Its construction is the composition step: `StaticFiles` validates its directory eagerly at import and raises `RuntimeError` if `app/static` is absent, so a missing asset folder prevents the process from starting at all rather than degrading one route. No middleware is registered (`app.user_middleware` is empty), so every cross-cutting concern in 5.4 is absent by construction rather than by configuration. |
| **C-02** ASGI server and process host | The `[tool.uvicorn]` table in `pyproject.toml` declares `host = "0.0.0.0"` and `port = 8000`, but uvicorn reads no such table, so the manifest's bind address is inert and the documented command binds loopback only. Single worker, no `--workers`, no reload settings, no proxy headers and no TLS are configured anywhere. |
| **C-03** Router and dispatch subsystem | Route precedence is positional: the `/static` mount is registered before `/` and `/health`, so the mount always handles the `/static` prefix; the framework's documentation routes precede everything. There is no catch-all route, so unknown paths surface as 404 rather than being rewritten. |
| **C-04** `index` handler | The handler renders synchronously inside the coroutine: Starlette's `.TemplateResponse` calls `template.render(context)` before returning, so the filesystem read and render both occupy the event loop. Because no cache headers are emitted, every page view is a full render. |
| **C-05** `health` handler | The payload is a constant, so a 200 proves only that the process is running and the event loop is responsive; with `app/templates` deleted, `/health` still returns 200 while `/` returns 500. It is a liveness signal, not a readiness or dependency check. |
| **C-06** Template renderer | `Jinja2Templates` is constructed without arguments beyond `directory`, so `auto_reload` is True and the bytecode cache is None: an edited template is picked up on the next request without restart, and every request performs a stat/mtime revalidation. The environment is built lazily, so a missing `templates/` directory is invisible at startup and surfaces as a 500 on `/`. |
| **C-07** Landing page template | Because it contains no Jinja constructs, the rendered body equals the file contents (518 bytes on the wire) and no context value can influence the output. Its coupling to C-09 is implicit: dropping the `card`, `kicker` or `author` class, or the `blockquote` element, silently removes styling without any error. |
| **C-08** Static asset mount | Mounted without `html=True`, so directory requests return 404 JSON. Path resolution stays inside `BASE_DIR/static` and traversal attempts return 404. Conditional requests receive 304 and byte ranges receive 206, which is the only caching and partial-content behaviour in the whole system. |
| **C-09** Stylesheet | The file is served verbatim with a content-derived `etag`, so changing it changes the validator and browsers refetch; there is no build, minification or content-hash filename. Its five `:root` tokens are the full theming surface. |
| **C-10** Path anchor | It is the only reason the service is working-directory independent. Both consumers treat the derived path as mandatory, so relocating `templates/` or `static/` away from `main.py` breaks the corresponding capability with no fallback. |
| **C-11** Schema and documentation subsystem | The schema is generated once at import and cached, so it always matches the route table and can never drift. The `/docs` and `/redoc` shells fetch their assets from a public CDN at the browser, which makes those two pages depend on internet reachability and on a third-party version choice the repository does not record. |

### 5.1.3 Data Flow Description

**Flow inventory.** Four flows exist, and all of them are request-scoped; there is no scheduled, deferred or inter-process flow anywhere in the checkout.

| Flow | Trigger | Path through the system | Output |
|---|---|---|---|
| DF-01 Page view | Browser `GET /` | uvicorn → router → `index` → Jinja2 loader → `BASE_DIR/templates/index.html` → render → `HTMLResponse` | 200 `text/html; charset=utf-8`, 518 bytes |
| DF-02 Liveness probe | Probe `GET /health` | uvicorn → router → `health` → dict literal → default JSON response | 200 `application/json`, 15 bytes `{"status":"ok"}` |
| DF-03 Asset delivery | Browser `GET /static/style.css` | uvicorn → router → `StaticFiles` mount → `BASE_DIR/static/style.css` → validator check → file bytes | 200 `text/css`, 1046 bytes; 304 when the client validator matches; 206 for a byte range |
| DF-04 Process bootstrap | Operator starts uvicorn | import `app` → import `app.main` → construct FastAPI object, `BASE_DIR`, Jinja2 environment, static mount → register routes → serve | Listening socket; no application initialisation beyond these four statements |

```mermaid
flowchart LR
  Client["HTTP client<br/>browser or probe"]
  subgraph Proc["uvicorn process hosting app.main"]
    Server["uvicorn<br/>HTTP/1.1 parse and ASGI scope"]
    Router["Router<br/>precedence: docs, /static, /, /health"]
    IndexH["index handler"]
    HealthH["health handler"]
    Jinja["Jinja2 environment<br/>loader on BASE_DIR/templates"]
    StaticH["StaticFiles<br/>rooted on BASE_DIR/static"]
    FsT[("index.html on disk")]
    FsS[("style.css on disk")]
  end
  Client -->|"GET /"| Server
  Client -->|"GET /health"| Server
  Client -->|"GET /static/style.css"| Server
  Server --> Router
  Router --> IndexH
  Router --> HealthH
  Router --> StaticH
  IndexH -->|"TemplateResponse request, name"| Jinja
  Jinja -->|"stat and read per request"| FsT
  Jinja -->|"rendered str, cached by mtime"| IndexH
  IndexH -->|"200 text/html 518 B"| Client
  StaticH -->|"read bytes, etag last-modified accept-ranges"| FsS
  StaticH -->|"200 or 304 or 206"| Client
  HealthH -->|"200 application/json 15 B"| Client
```

**Primary data flows in prose.** The page view (DF-01) is the only flow with two round trips from the browser's perspective. The server side is a straight line: uvicorn terminates HTTP and passes an ASGI scope; the router matches the path `/` against the `index` route; FastAPI injects a `Request` object to satisfy the handler signature; the handler passes the request and the template name to `TemplateResponse`, which asks the Jinja2 environment for `index.html`. The environment's `FileSystemLoader` resolves the name under `BASE_DIR/templates`, the template is rendered synchronously into a string, and the string is wrapped in an `HTMLResponse` that uvicorn writes back with `content-length: 518`. The browser then parses the document, finds the single sub-resource reference `href="/static/style.css"`, and starts DF-03, which the mount answers from disk with validators attached. The liveness flow (DF-02) touches no file and no collaborator: the handler returns a dictionary, and FastAPI's default JSON response encodes it to 15 bytes.

**Integration patterns and protocols.** Exactly one protocol crosses the process boundary: HTTP/1.1 on a single TCP port, with no TLS, no HTTP/2, no WebSocket usage and no compression configured. Internally, integration is by direct in-process call — the handlers call the template environment and the framework's response classes, and the mount is a routing entry rather than a proxy. There is no message broker, no remote call, no shared database and no inter-process communication, so no retry, timeout, circuit-breaker, idempotency or reconciliation pattern exists in the system.

**Data transformation points.** Five transformations occur, and only two of them are expressible in application code:

| Transformation | Input | Output | Where it happens |
|---|---|---|---|
| HTTP bytes to ASGI scope | Request line, headers, optional body | `scope` dict, `receive`, `send` | uvicorn, before application code runs |
| Template file to rendered document | File bytes on disk | UTF-8 `str` body | Starlette `TemplateResponse` via the Jinja2 environment |
| Python dictionary to JSON | `{"status": "ok"}` | `{"status":"ok"}`, 15 bytes | FastAPI's default JSON response |
| Static file to HTTP response | File bytes plus stat metadata | Body with `etag`, `last-modified`, `accept-ranges` | Starlette `StaticFiles` |
| Route table to OpenAPI document | The two decorators and their signatures | 422-byte OpenAPI 3.1.0 document | FastAPI at import, cached thereafter |

No request-side transformation exists: no handler declares a path parameter, query model, body model, header or cookie, so nothing in a request can be parsed into a value or validated. The generated schema consequently has no `components` section and no parameters.

**Key data stores and caches.** The system has no persistent store of any kind — no database, no volume, no object storage and no write path anywhere in the code. What it does hold is three in-process, read-only structures and one HTTP-level cache:

- **Jinja2 template cache** — an `LRUCache` associated with the environment, populated on first render and revalidated by mtime because `auto_reload` is True; it holds one entry for the single template.
- **Route table** — seven entries built at import in registration order (four documentation routes, the `/static` mount, `/`, `/health`) and never modified afterwards.
- **OpenAPI document** — generated on first access from the route table and cached by FastAPI, so it cannot disagree with the live routes.
- **Browser HTTP cache** — the only cross-request cache with an effect beyond the process. It is populated for `/static/style.css` through `etag` and `last-modified` and can answer subsequent requests with 304 or a byte range with 206. Responses from `/` carry no `cache-control`, `etag` or `last-modified`, so every page view is revalidated in full by re-rendering the template.

### 5.1.4 External Integration Points

The system integrates with five external parties. Two are runtime callers, one is a process supervisor, one exists only at install time, and one is a browser-side dependency the server never contacts.

| System | Integration type | Protocol and format | SLA requirements |
|---|---|---|---|
| Web browser (site visitor) | Inbound request/response, human-facing | HTTP/1.1; HTML5 document, one external CSS file, JSON only on error responses | None defined. Measured on a development host over 30 sequential requests: `GET /` median 0.0006 s, p95 0.0008 s; `GET /static/style.css` median 0.0012 s, p95 0.0015 s |
| Monitoring or uptime probe | Inbound liveness check | HTTP/1.1 `GET /health`; JSON `{"status":"ok"}` | None defined. None can be inferred from behaviour, because the payload is constant and asserts process liveness only |
| Operator or process supervisor | Out-of-band process control | Import string `app.main:app`; CLI bind arguments; SIGTERM/SIGINT; log records on stderr | None defined. Cold start to first successful `GET /health` measured at approximately 322 ms, dominated by interpreter and package import |
| PyPI package index | Build-time dependency retrieval | HTTPS through `pip` or any PEP 517 resolver; PEP 508 requirement specifiers | None defined. Constraints are lower bounds only (`fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`) with no pins or hashes, so availability and reproducibility depend entirely on the index at install time |
| Public CDN for Swagger UI and ReDoc assets | Browser-side fetch, never contacted by the server | HTTPS; static JavaScript and CSS bundles | None defined and none controllable here. Affects `/docs` and `/redoc` only, and no repository file records which CDN version is used |

**Data exchange patterns per integration point.** Each pattern below describes only what the code and the observed responses support.

- **Browser to server.** One request yields one complete, self-contained document; no request input is consumed and no cookie, header or session is read. The pattern is a strict request/response with no polling, streaming, long-polling, WebSocket or server-sent event path.
- **Browser to CDN.** Isolated to the two documentation shells. The user's browser fetches framework-owned asset bundles from a public origin while the server contributes only the HTML wrapper, so a blocked egress on the client degrades `/docs` and `/redoc` while leaving the landing page and health endpoint untouched.
- **Probe to server.** A repeated stateless `GET` with no payload and no dependency on prior calls. Because the response is a constant, the pattern cannot distinguish an instance that can render pages from one that cannot.
- **Operator to process.** Command-line arguments select the bind address and port; signals terminate the process; the standard error stream carries uvicorn's startup, shutdown and access records. No health-check protocol, readiness gate, metrics scrape or administrative endpoint besides `/health` exists.
- **Resolver to PyPI.** A one-way pull at install time. Nothing is published back, there is no private index configured, and after installation the process has no further outbound traffic of any kind.


## 5.2 Component Details

### 5.2.1 ASGI Application Object, Path Anchor and Process Host

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | C-01 is the single ASGI callable the server dispatches into. It owns the route table, the `/static` mount, the Jinja2 environment reference and the generated schema. C-10 resolves the package directory so both content paths are absolute. C-02 terminates HTTP, drives the coroutines and reports lifecycle transitions on stderr. |
| Technologies and frameworks | `FastAPI(title="Quote App", version="0.1.0")` (`app/main.py` line 8); `pathlib.Path` for `BASE_DIR` (line 10); uvicorn 0.29.0+ with the `standard` extra (`pyproject.toml` line 8), observed at 0.58.0 on CPython 3.12. |
| Key interfaces and APIs | The ASGI callable signature (`scope`, `receive`, `send`) consumed by uvicorn; the import string `app.main:app`; CLI bind arguments; SIGTERM/SIGINT for shutdown. `BASE_DIR` is consumed only by C-06 and C-08. |
| Data persistence requirements | None. Nothing is written; the only durable input is the presence of `BASE_DIR/templates` and `BASE_DIR/static` next to `main.py`. |
| Scaling considerations | Stateless by construction: no session, lock, cache entry or file handle outlives a request, so replicas need no sticky sessions and no shared state. Each replica carries its own copy of the two asset folders, and because the documented command starts one process with no `--workers`, additional capacity comes from additional processes or hosts. Cold start measured at approximately 322 ms. |

The composition sequence is the whole of the application's initialisation. Importing `app.main` executes the file top to bottom: the `FastAPI` constructor builds the router and registers the framework's four documentation routes; `BASE_DIR` resolves `Path(__file__).resolve().parent`; the `Jinja2Templates` constructor stores a filesystem loader without touching the disk; and `app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")` validates the static directory immediately, appending the mount to the route table. The two `@app.get` decorators then register the application routes. Introspection of the imported object confirms the absence of anything else: `app.user_middleware` is an empty list, the router declares no dependencies, the exception-handler map holds only the framework defaults, and the lifespan context is the framework's default merged context rather than a handler written here. Nothing in the module registers a startup hook, so there is no warm-up, no connection pool, no migration and no configuration read to fail.

Two consequences follow from the mount's eager validation, and they differ sharply in operational meaning. If `app/static` is absent, `StaticFiles.__init__` raises `RuntimeError` during import, uvicorn never binds and the failure is a connection refusal. If `app/templates` is absent, import succeeds because the Jinja2 loader is lazy, the server starts and reports readiness, and only `GET /` fails with a 500.

### 5.2.2 Routing and Dispatch Subsystem

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | C-03 resolves every request to a handler, decides the canonical path form, enforces the allowed verb set and produces the framework's error responses. C-11 exposes the schema derived from the same decorators. |
| Technologies and frameworks | Starlette `Router`, `Route` and `Mount` behind FastAPI; `APIRoute` for the two application routes; FastAPI's OpenAPI generator with Pydantic 2.14.2 for serialisation. |
| Key interfaces and APIs | The route table itself is the interface: seven entries in registration order. `/openapi.json` and `/docs`, `/docs/oauth2-redirect` and `/redoc` accept `GET` and `HEAD`; the `/static` mount handles its prefix for any verb the static handler supports; `/` and `/health` accept `GET` only. |
| Data persistence requirements | None. The table and the generated schema are built once at import and never mutated. |
| Scaling considerations | Dispatch is a linear scan of seven entries with no dynamic matching beyond path templates, so it adds no measurable cost. Because the schema is generated from the table, it cannot drift from the live routes; any replica exposes the same interface. |

| Path | Methods | Handler | Behaviour when matched |
|---|---|---|---|
| `/openapi.json` | GET, HEAD | `openapi` (framework) | Serves the schema cached at import: 422 bytes, `openapi` 3.1.0, title "Quote App", version "0.1.0", `paths` exactly `/` and `/health` |
| `/docs` | GET, HEAD | `swagger_ui_html` (framework) | HTML shell; the browser loads Swagger UI assets from a public CDN |
| `/docs/oauth2-redirect` | GET, HEAD | `swagger_ui_redirect` (framework) | OAuth redirect page emitted by the default docs setup, unreachable as a flow because no OAuth scheme is declared |
| `/redoc` | GET, HEAD | `redoc_html` (framework) | HTML shell; the browser loads ReDoc assets from a public CDN |
| `/static` | Prefix mount | `StaticFiles` (C-08) | Resolves the remainder of the path inside `BASE_DIR/static`; registered before the application routes, so it always wins for its prefix |
| `/` | GET | `index` (C-04) | Renders the landing page, 200 `text/html` |
| `/health` | GET | `health` (C-05) | Returns `{"status":"ok"}`, 200 `application/json` |

Dispatch order matters and is positional. A request first matches a path; a path that differs from a route only by a trailing slash receives a 307 with a `location` header (`/health/` → `/health`, `/static` → `/static/`) rather than being matched directly. A matched path with a disallowed verb yields 405 with an `allow: GET` header before the handler runs, so `POST /`, `PUT /health`, `OPTIONS /` and `HEAD /health` all return 405 even though the route exists. An unmatched path yields 404 with a 22-byte `{"detail":"Not Found"}` body. There is no catch-all route, no rewrite rule and no error page, so every non-routed request is answered by the framework rather than by application code.

### 5.2.3 Landing Page Path: `index` Handler, Renderer and Template

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | C-04 serves the visitor-facing page. It takes the injected `Request`, asks C-06 for `index.html` and hands the result to C-04's declared `response_class=HTMLResponse`. C-06 loads and renders the template; C-07 holds every user-visible string and the stylesheet reference. |
| Technologies and frameworks | `@app.get("/", response_class=HTMLResponse)` and `async def index(request: Request)` (`app/main.py` lines 16-18); `fastapi.templating.Jinja2Templates` (line 11); Jinja2 3.1.0+ (3.1.6 observed) with `FileSystemLoader` under `BASE_DIR/templates`. |
| Key interfaces and APIs | `GET /` with no declared input — no path parameter, query model, body model, header or cookie. Output is a complete HTML5 document, 518 bytes on the wire. |
| Data persistence requirements | The template file is the only content store, read from disk on each request. No state is written; a request cannot change what a later request renders. |
| Scaling considerations | The render is synchronous: Starlette's `TemplateResponse` calls `template.render(context)` inside the handler, so the file read and render run on the event loop and block other requests on the same worker for their duration. Each process keeps its own template cache and revalidates by mtime, because `auto_reload` is left at its default. Replicas must ship identical template copies, or visitors will see different content depending on which replica answers. |

The render pipeline has four observable properties. First, `TemplateResponse(request, "index.html")` uses the request-first signature, and Starlette inserts the request into the context under `"request"` even though the template never reads it. Second, the template contains no `{{`, `{%` or `{#` construct, so rendering is a pass-through of the file contents; the only formatting difference on the wire is that the template's trailing newline is not emitted, giving 518 bytes for an 18-line document. Third, autoescaping is active for `.html` templates because `Jinja2Templates` builds its environment with `jinja2.select_autoescape()`, but no value is ever substituted, so the control has nothing to act on. Fourth, because the environment has `auto_reload` enabled, an edit to `index.html` appears on the next request without restarting the process — verified by editing the kicker text while the server was running and receiving the new text on the following `GET /`.

The response carries no `cache-control`, `etag` or `last-modified`, so every page view re-renders the template from disk. When the template is missing or malformed, the exception propagates out of the handler: Starlette's server-error middleware converts it to 500 `text/plain` "Internal Server Error" and the traceback goes to stderr, with the request path being the only place in the system that can produce a 500.

### 5.2.4 Liveness Endpoint

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | C-05 answers a fixed JSON literal so a process supervisor, container runtime or uptime monitor can confirm the process is running and the event loop is responsive. It resolves no dependency and performs no I/O. |
| Technologies and frameworks | `@app.get("/health")` and `async def health()` with a dictionary return value (`app/main.py` lines 21-23); FastAPI's default `JSONResponse` encoding (Pydantic 2.14.2, AnyIO 4.16.0 for the coroutine). |
| Key interfaces and APIs | `GET /health` only; the payload is the constant `{"status":"ok"}`, 15 bytes, `application/json`. Query strings are ignored (`GET /health?verbose=1` returns the identical body). `HEAD /health` returns 405 because the route declares `GET` and FastAPI does not add `HEAD`. |
| Data persistence requirements | None. The handler reads and writes nothing. |
| Scaling considerations | Trivially scalable and safe to poll at high frequency: constant time, no allocation beyond the response, no shared state. Every replica answers identically, so a load balancer can probe any instance. |

The endpoint's semantic limit is worth stating precisely: a 200 asserts process liveness only. With `app/templates` removed the server still answers `/health` with 200 while `/` returns 500, because the handler never consults the template or asset layer. It is therefore not a readiness check for the page-rendering capability, and no deeper probe exists — the checkout contains no dependency endpoint, no cache check and no self-test route.

### 5.2.5 Static Asset Delivery Subsystem

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | C-08 serves the files under `BASE_DIR/static` on the `/static` prefix with cache validators and byte-range support, and confines resolution to that directory. C-09 is the single asset it serves today: the stylesheet that carries the entire visual design. |
| Technologies and frameworks | `app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")` (`app/main.py` line 13); Starlette `StaticFiles` and `FileResponse`; `anyio.to_thread.run_sync` for filesystem lookups; `mimetypes` for content types. |
| Key interfaces and APIs | `GET|HEAD /static/<path>`; 200 with `content-type: text/css; charset=utf-8`, `content-length: 1046`, `accept-ranges: bytes`, `last-modified` and `etag` for `style.css`; 304 for a matching `If-None-Match`; 206 for a satisfiable `Range`; 404 for a missing file or a directory request; 405 with `allow: GET, HEAD` for a write verb. |
| Data persistence requirements | The file tree is the store, served read-only. The application never writes to it, and no upload, cache directory or temporary path exists. |
| Scaling considerations | Each lookup runs on a worker thread rather than the event loop, so concurrent asset requests do not block the loop the way template rendering does. The `etag` is derived from file metadata — an MD5 of `st_mtime` plus `st_size` — not from content, so touching the file changes the validator and forces clients to refetch. Replicas must hold byte-identical asset trees, or clients will cache whichever version a given replica served. |

The mount is created without `html=True`, which is why `/static/` returns 404 JSON instead of a directory listing, and path resolution stays inside the mounted directory: `/static/../main.py` and its percent-encoded form both resolve to nothing and return 404. Content types come from the filename suffix, so adding an asset of another type requires no configuration, while a file with an unrecognised suffix would be served as a generic binary type. No compression, no `cache-control` `max-age`, no CDN origin and no asset fingerprinting is configured; the validators emitted by `StaticFiles` are the whole of the caching behaviour.

`style.css` itself is a 46-line, dependency-free file: five `:root` custom properties (`--bg` #0f1115, `--card` #181b22, `--text` #e8eaf0, `--muted` #9aa0b2, `--accent` #7c5cff) and six rules that reset the box model, centre the card with CSS Grid (`place-items: center` on `body`), paint a three-layer radial-gradient background, and style `.card`, `.kicker`, `blockquote` and `.author`. The only responsive construct in the system is the fluid `clamp(22px, 4vw, 30px)` on `blockquote`; there are no media queries, no `@import`, no `url()` references, no web fonts, no images and no scripts.

### 5.2.6 Non-Runtime Sample Code

| Attribute | Detail |
|---|---|
| Purpose and responsibilities | Three C# files at the repository root demonstrate a second-order SQL-injection defect and its remediation: `TenantSchemaRepository.cs` is the deliberately vulnerable version, `TenantSchemaRepository_Fixed.cs` the remediated one, and `TenantSchemaRepositoryTests.cs` an xUnit suite describing the expected behaviour of both. None of them participates in the running system. |
| Technologies and frameworks | ADO.NET (`System.Data`, `System.Data.SqlClient`) and `System.Text.RegularExpressions`; xUnit for the tests. No `.csproj`, `.sln`, `global.json` or `NuGet.config` exists in the checkout, so nothing builds or executes them. |
| Key interfaces and APIs | Two public methods per repository class — `RegisterTenant(tenantId, schemaName)` and `GetTenantRows(tenantId): DataTable` — over a SQL Server connection string supplied to the constructor. The fixed class adds the private `ValidateSchemaName` allow-list (`^[A-Za-z_][A-Za-z0-9_]{0,127}$`). |
| Data persistence requirements | The sample names a SQL Server `Tenants` table with `(TenantId, SchemaName)` columns plus a per-tenant schema holding an `Orders` table. No instance, connection string, migration or provisioning script exists, and the tests construct the repositories with the literal string `"fake"`. |
| Scaling considerations | Not applicable, and worth stating for the architectural record: the code is not deployed, not imported and not referenced by any Python module. Its presence in the repository is historical — it was added in commit `0ca0b8c`, before the web application arrived in `bb9e679`. |

The architectural significance of these files is negative: they must not be mistaken for a data-access tier. The Python product contains no database driver, no connection string and no persistence of any kind, so the tenant/schema model described here is documentation of an injection pattern rather than a description of this system's storage. Two defects in the files underline their illustrative status: `TenantSchemaRepository_Fixed.cs` interpolates `{schemaName!r}` — Python repr syntax — inside a C# interpolated string, so it would not compile, and the test file's header refers to a "fake SqlCommand implementation" that is not present in the checkout.

### 5.2.7 Component Interaction Diagram

```mermaid
flowchart TB
  Browser["Browser visitor"]
  Probe["Monitoring probe"]
  subgraph Host["uvicorn process hosting app.main"]
    Srv["C-02 uvicorn HTTP/1.1 server"]
    AppObj["C-01 FastAPI app object<br/>title Quote App version 0.1.0"]
    Router["C-03 router<br/>seven entries in registration order"]
    IndexH["C-04 index handler"]
    HealthH["C-05 health handler"]
    Mount["C-08 StaticFiles mount /static"]
    JinjaEnv["C-06 Jinja2Templates environment"]
    DocsRoutes["C-11 schema and docs routes"]
    Schema["OpenAPI 3.1.0 document<br/>cached at import"]
  end
  BaseAnchor["C-10 BASE_DIR from __file__"]
  TplFile[("C-07 index.html")]
  CssFile[("C-09 style.css")]
  Browser --> Srv
  Probe --> Srv
  Srv --> AppObj
  AppObj --> Router
  Router --> DocsRoutes
  Router --> Mount
  Router --> IndexH
  Router --> HealthH
  DocsRoutes --> Schema
  IndexH --> JinjaEnv
  JinjaEnv --> TplFile
  Mount --> CssFile
  BaseAnchor --> JinjaEnv
  BaseAnchor --> Mount
  HealthH -->|"constant payload, no I/O"| Srv
```

### 5.2.8 State Transitions

The process has a short, fully enumerated lifecycle, and every transition is observable in the startup and shutdown log lines.

```mermaid
stateDiagram-v2
  [*] --> Importing: uvicorn resolves app.main:app
  Importing --> ImportFailed: StaticFiles finds no app/static directory
  ImportFailed --> [*]: process exits, no socket bound
  Importing --> Listening: FastAPI object, BASE_DIR, Jinja2 env and mount built, routes registered
  Listening --> Listening: any request answered
  Listening --> Stopping: SIGTERM or SIGINT
  Stopping --> [*]: no resource released because none was acquired
```

A single request moves through a similarly small set of states, and the branches are the routing decisions described in 5.2.2.

```mermaid
stateDiagram-v2
  [*] --> Received: HTTP request parsed into an ASGI scope
  Received --> NotFound: no route matches the path
  NotFound --> [*]: 404 application/json
  Received --> PathMatched: route found
  PathMatched --> Canonicalised: path differs by trailing slash
  Canonicalised --> [*]: 307 with location header
  PathMatched --> MethodRejected: verb outside the route's methods
  MethodRejected --> [*]: 405 with allow header
  PathMatched --> HandlerRunning: verb accepted
  HandlerRunning --> Rendered: index route
  HandlerRunning --> Encoded: health route
  HandlerRunning --> Streamed: static route
  Rendered --> [*]: 200 text/html
  Encoded --> [*]: 200 application/json
  Streamed --> [*]: 200, 304 or 206
  Rendered --> ServerError: template cannot be loaded
  ServerError --> [*]: 500 text/plain
```

### 5.2.9 Sequence Diagrams for Key Flows

**DF-01 — landing page view followed by the stylesheet fetch.** The two requests are independent at the server; the browser serialises them because the second is discovered by parsing the first response.

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant U as uvicorn
  participant R as Router
  participant H as index handler
  participant J as Jinja2 environment
  participant F as index.html on disk
  B->>U: GET / HTTP/1.1
  U->>R: ASGI scope with path /
  R->>R: match route / with method GET
  R->>H: invoke coroutine with injected Request
  H->>J: TemplateResponse request, index.html
  J->>F: stat and read under BASE_DIR templates
  F-->>J: template source
  J-->>H: rendered string, autoescape active but no expressions
  H-->>U: HTMLResponse 200
  U-->>B: text/html charset utf-8, content-length 518
  B->>U: GET /static/style.css
  Note over B,U: continues as DF-03
```

**DF-02 — liveness probe.** No collaborator is consulted, so the response is identical for every instance and every request.

```mermaid
sequenceDiagram
  autonumber
  participant P as Monitoring probe
  participant U as uvicorn
  participant R as Router
  participant H as health handler
  P->>U: GET /health
  U->>R: ASGI scope with path /health
  R->>H: method GET accepted
  H-->>R: dict with status ok
  R-->>U: default JSON response
  U-->>P: application/json, 15 bytes
```

**DF-03 — static asset with cache and range branches.** The lookup runs on a worker thread, and the branch chosen depends only on the client's validators.

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant U as uvicorn
  participant M as StaticFiles mount
  participant T as Worker thread
  participant F as style.css on disk
  B->>U: GET /static/style.css, optional If-None-Match or Range
  U->>M: path remainder after /static/
  M->>T: anyio to_thread run_sync lookup_path
  T->>F: stat, then open and read
  F-->>T: content bytes and stat result
  alt If-None-Match matches the metadata etag
    M-->>B: 304 Not Modified with etag, empty body
  else Range header satisfied
    M-->>B: 206 Partial Content with the requested slice
  else plain GET
    M-->>B: 200 text/css, 1046 bytes, etag, last-modified, accept-ranges
  end
```


## 5.3 Technical Decisions

### 5.3.1 Architecture Style Decision

The system is a single-deployment-unit monolith with server-side rendering and no persistence, and the style is not incidental — it is the only style the delivered artifact supports. One 23-line module composes the runtime, the two routes are the entire business logic, and the content is two static files (`app/main.py`; `app/templates/index.html`; `app/static/style.css`). Nothing in the checkout defines a module boundary, a service contract, a message schema or a deployment descriptor that a more distributed style would require.

| Decision | Choice made | Alternative available | Tradeoff accepted |
|---|---|---|---|
| Unit of deployment | One Python package started by uvicorn as `app.main:app` | Multiple packages or services split by capability | No independent scaling or release of parts, but no inter-process contract, no network hop and no orchestration to operate |
| Internal structure | One module with import-time composition; layers exist by responsibility (route, handler, view, asset) rather than by package | `routers/`, `services/`, `templates/` package split | Layer boundaries are convention only, so the coupling between handler and renderer is direct method calls; a larger feature set would not fit |
| Rendering location | Server-side rendering through Jinja2 on every request | Client-side rendering against a JSON API, or static HTML pre-generated at build time | Each page view costs a template read and render; in exchange the browser needs no JavaScript, no API and no hydration |
| Content source | Files in the source tree, read at request time | Database, CMS or object storage | Content change is a file edit and (because `auto_reload` is on) is live on the next request; there is no editorial workflow, no versioning and no runtime authoring |
| State model | Fully stateless per request | Sessions, server-side caches, sticky routing | Any replica can serve any request; anything a user does leaves no trace, which also means nothing can be personalised |
| Process model | One process per deployment, bind address supplied on the command line | Multiple workers, an ASGI process manager, or a container orchestrator with replicas | Capacity scales by adding processes or hosts; the single event loop is shared by all in-flight requests, and synchronous template rendering blocks it |

**Justification and cost.** The style matches the workload: two idempotent `GET` routes, no inputs, no writes and no cross-request coupling. It also matches the evidence of effort — a 23-line entry module, an 18-line template with no template syntax, and a 46-line stylesheet with no dependencies. The costs are equally clear and are recorded in 5.4 rather than presented as future work: there is no observability instrumentation, no error recovery, no middleware, no cache control on rendered HTML, and no way to change content without access to the deployed source tree.

### 5.3.2 Communication Pattern Choices

| Pattern aspect | Choice | Evidence | Consequence |
|---|---|---|---|
| Transport | HTTP/1.1 on a single TCP port, cleartext, no HTTP/2, no compression | uvicorn default configuration; response headers show `server: uvicorn` and no encoding negotiation | TLS termination, proxy headers and compression are entirely the operator's responsibility outside this repository |
| Interaction style | Strict request/response; one request produces one complete document | Two `GET` routes; no streaming response, no `BackgroundTasks`, no SSE or WebSocket use anywhere despite `websockets` being installed by the `uvicorn[standard]` extra | No long-lived connections, no push, no server-initiated events |
| Payload format | HTML for the page, CSS for the asset, JSON only for the health payload and framework error bodies | `response_class=HTMLResponse` on `/`; default JSON response on `/health` and on 404/405 | No content negotiation is performed; the format is fixed per route |
| Contract publication | OpenAPI 3.1.0 generated from the two decorators and served at `/openapi.json` | Observed document: `paths` exactly `/` and `/health` | The contract is always consistent with the routes and requires no maintenance, but describes only status codes and media types because no inputs exist |
| Error signalling | HTTP status code plus framework JSON detail (`{"detail": ...}`), with `text/plain` for unhandled server errors | 404 and 405 bodies observed; 500 body observed with `templates/` removed | Clients can branch on status codes but have no machine-readable error schema for 500 responses |
| Retries and timeouts | None | No client library and no outbound call exists in the module | Nothing to retry, and no timeout to configure; the only latency is local rendering |

The rejected alternative — a JSON API consumed by a browser-side application — would have introduced a second deployment artifact, a client build step, and a serialisation contract, none of which the current content justifies. The page's only interactive surface is a stylesheet link; there is no form, no script and no dynamic data (`app/templates/index.html`).

### 5.3.3 Data Storage Solution Rationale

There is no data store: no database, no ORM, no driver, no volume, no object storage and no write path. The three declared dependencies are a web framework, a server and a template engine (`pyproject.toml` lines 6-10), and the import list in `app/main.py` confirms that no persistence client is loaded.

| Storage concern | How it is handled | Rationale | Cost |
|---|---|---|---|
| Site content | `app/templates/index.html`, read from disk per request | Content is one fixed document; a store would add a dependency and a failure mode for no capability | Editing content requires repository access and a deploy; there is no draft, schedule or audit trail |
| Presentation | `app/static/style.css`, served by the mount | Static, dependency-free CSS needs no pipeline | No minification, fingerprinting or preprocessing |
| Session and user data | Not collected | No feature reads or writes per-user state | No personalisation, no analytics, no consent surface |
| Transactional data | None | Nothing in the product mutates state; the only two routes are read-only | The C# sample's tenant model in the same repository is documentation of an injection class, not a data model of this system (see 5.2.6) |
| Operational state | Process memory only, rebuilt at start | Cold start measured at approximately 322 ms, so nothing needs to be persisted to stay fast | No warm caches across restarts and no cross-replica sharing |

**Deployment implication.** Because the two content paths are resolved from `BASE_DIR = Path(__file__).resolve().parent` (`app/main.py` line 10) with no fallback, the template and asset folders are part of the deployment artefact. The tree must ship intact and read-only; a network or read-only filesystem is acceptable for reads but adds latency to the per-request template stat and read described in 5.2.3.

### 5.3.4 Caching Strategy Justification

Caching in this system is entirely delegated to layers that already provide it, and the delegation is asymmetric: the asset path gets full HTTP validators, while the rendered page gets none.

| Layer | Caching behaviour | Justification | Cost |
|---|---|---|---|
| Browser, stylesheet | `etag` (MD5 of `st_mtime` plus `st_size`), `last-modified`, `accept-ranges`; matching `If-None-Match` returns 304; `Range` returns 206 | The framework emits these automatically for a `StaticFiles` mount, and the asset is immutable in practice | No `cache-control` `max-age`, so every page load revalidates with a conditional request rather than skipping it |
| Browser, landing page | No `cache-control`, `etag` or `last-modified` on `GET /` | Nothing was configured; the handler returns `HTMLResponse` without headers of its own | Every page view transfers the full 518-byte document and re-renders the template |
| Jinja2 template cache | Per-process `LRUCache` populated on first render, revalidated by mtime because `auto_reload` stays at the Jinja2 default | Development convenience: an edited template is visible on the next request without a restart | A stat and mtime check per request, and rendering on the event loop rather than in a worker thread |
| Jinja2 bytecode cache | None (`bytecode_cache=None`) | No configuration was passed to `Jinja2Templates` | Compilation happens in-process; negligible for an 18-line template with no logic |
| Application data cache | None | No data exists to cache | No invalidation logic to get wrong |
| Reverse proxy or CDN cache | None configured | No proxy or CDN is defined in the repository | Origin receives all traffic; caching policy is left to the operator |

The strategy is defensible for a single static page: the only artefact with meaningful bandwidth is the stylesheet, and the framework's validators already make repeat fetches conditional. The gap is that the HTML response carries no validator, so a browser cannot even ask whether the page changed — a deliberate-looking omission that the code simply never addresses.

### 5.3.5 Security Mechanism Selection

The selection is the framework's default posture, and it is defensible only because the system exposes no data: two read-only routes, constant or static responses, no inputs and no identity.

| Security concern | Mechanism in force | Evidence | Residual exposure |
|---|---|---|---|
| Authentication | None | No credential, header, cookie or token is read by either handler; no security scheme appears in the generated schema | Every route, including `/docs`, `/redoc` and `/openapi.json`, answers anonymous requests; there is nothing sensitive behind them, but there is also no way to restrict them |
| Authorization | None | No role, scope or policy check exists | Not applicable to a public page; would be required before any per-tenant feature such as the one the C# sample sketches |
| Transport security | None configured | No TLS, no HSTS, no redirect from HTTP; uvicorn binds whatever address it is given | Traffic is cleartext unless a TLS-terminating proxy is placed in front, and no repository file says it must be |
| Response header hardening | None | `app.user_middleware` is empty, so no CSP, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` or `Permissions-Policy` is added | Framing, MIME sniffing and referrer leakage are unmitigated at the application layer |
| CORS and CSRF | Not configured and not needed | No cross-origin API, no cookie, no state-changing verb accepted (`POST` → 405) | Any origin may read the public page; nothing mutable can be triggered |
| Injection | Template autoescaping enabled, unused | `Jinja2Templates` builds its environment with `jinja2.select_autoescape()`; the template contains no expression | No dynamic value reaches the response, so no server-side template injection path exists |
| Secrets management | None | No `.env`, no secret reference, no configuration module in the checkout | Nothing to leak; a future feature needing a secret would have no mechanism to supply one |
| Parameterised data access | Not applicable to the Python product; demonstrated in the C# sample | `TenantSchemaRepository_Fixed.cs` layers an allow-list regex, out-bound revalidation and `sp_executesql` with `QUOTENAME()` | The pattern the sample teaches — never re-trust a value because it came from your own database — has no analogue here, because this system reads no database |
| Rate limiting and abuse controls | None | No middleware, no proxy configuration | Any caller may request `/` as often as the server will accept it |

The significant architectural fact is the asymmetry between the repository's two halves: the C# sample documents a serious injection class in detail, while the shipped Python service contains no SQL, no credentials and no mutable state to protect. Security for the product therefore reduces to transport and header hardening, both of which are left to infrastructure outside the repository.

### 5.3.6 Route Dispatch Decision Tree

The decision structure below is the actual control flow of the router, in the order the server evaluates it. It has no application-authored branch: every decision is made by framework code configured implicitly by the two decorators and the mount.

```mermaid
flowchart TD
  Req["HTTP request received"] --> Parse["uvicorn parses and builds ASGI scope"]
  Parse --> Slash{"Path matches a route only after normalising the trailing slash?"}
  Slash -->|Yes| Redirect["307 with location header"]
  Slash -->|No| Match{"Does the path match a route in the table?"}
  Match -->|No| NotFound["404 JSON detail Not Found"]
  Match -->|Yes| Prefix{"Is it the /static prefix?"}
  Prefix -->|Yes| AssetExists{"File present inside BASE_DIR static?"}
  AssetExists -->|No| AssetMissing["404 JSON, directory listing never served"]
  AssetExists -->|Yes| Validators{"If-None-Match or Range supplied?"}
  Validators -->|"ETag matches"| NotModified["304 Not Modified, empty body"]
  Validators -->|"Range satisfiable"| Partial["206 Partial Content"]
  Validators -->|Neither| FullAsset["200 with etag, last-modified, accept-ranges"]
  Prefix -->|No| Verb{"Verb in the route's declared methods?"}
  Verb -->|No| MethodRejected["405 with allow header"]
  Verb -->|Yes| Target{"Which route matched?"}
  Target -->|"Route /"| Render["index renders index.html through Jinja2"]
  Target -->|"Route /health"| Constant["health returns status ok literal"]
  Target -->|"Documentation route"| Docs["Framework serves schema or UI shell"]
  Render -->|"Template found"| Ok200["200 text/html, 518 bytes"]
  Render -->|"Template missing or malformed"| ServerError["500 text/plain Internal Server Error"]
```

### 5.3.7 Architecture Decision Records

Each record states a decision that the repository already embodies, the context that made it reasonable, and the consequence a maintainer inherits.

| ID | Decision | Context and consequence | Evidence |
|---|---|---|---|
| ADR-01 | Build a single-module ASGI monolith rather than a layered or distributed application | Two read-only routes and static content do not need internal boundaries; the consequence is that handler, renderer and assets are coupled in one file's import block, so growth would require refactoring before any feature that mutates state | `app/main.py` lines 1-23 |
| ADR-02 | Render HTML on the server with Jinja2 instead of exposing a JSON API to a browser application | The page has no dynamic data and no interactivity; the consequence is a zero-script client and a per-request template read, and the framework's `jinja2` dependency is exercised as a file loader only | `app/main.py` lines 11, 18; `app/templates/index.html` |
| ADR-03 | Compose the entire object graph at import time with no startup or shutdown hooks | Nothing needs warming, pooling or disposing; the consequence is that an absent `static/` directory aborts startup while an absent `templates/` directory is invisible until the first page request | `app/main.py` lines 8-13; observed `RuntimeError` versus `TemplateNotFound` |
| ADR-04 | Serve assets through a Starlette `StaticFiles` mount rather than a reverse proxy, CDN or build pipeline | One 1046-byte stylesheet needs no pipeline; the consequence is that the application process carries asset traffic and emits metadata-derived validators but no `max-age` | `app/main.py` line 13; observed `etag`, `last-modified`, `accept-ranges` |
| ADR-05 | Introduce no data store | No feature writes or reads persistent state; the consequence is that content changes travel through the deployment, and no user-level behaviour can be recorded | `pyproject.toml` lines 6-10; `app/main.py` lines 1-6 |
| ADR-06 | Add no authentication or authorization layer | Both routes are public and stateless; the consequence is that the documentation and schema routes are equally exposed, and any future per-tenant feature would need an identity layer built from nothing | No handler reads credentials; schema declares no security scheme |
| ADR-07 | Register no application middleware | The framework defaults were sufficient for a static page; the consequence is the absence of compression, security headers, request identifiers, CORS and rate limiting, and therefore of any interception point for cross-cutting logic | `app.user_middleware` is empty; no `add_middleware` call in `app/main.py` |
| ADR-08 | Accept lower-bound-only dependency constraints with no lock file | Simplicity of a two-line manifest, twice written; the consequence is that installs float — a local install resolved fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0 and jinja2 3.1.6, all of which require Python 3.11+ although the manifest declares 3.10 | `pyproject.toml` lines 5-10; `requirements.txt` lines 1-3 |
| ADR-09 | Deploy as one process with the bind address supplied externally | The documented command is `uvicorn app.main:app --reload` with the default loopback bind; the consequence is that the `[tool.uvicorn]` host and port in the manifest take no effect and container deployment requires explicit `--host` | `README.md` line 9; `pyproject.toml` lines 12-14 |
| ADR-10 | Resolve content paths from `__file__` rather than the working directory or an environment variable | The service must run from any directory, including under a supervisor; the consequence is that a fixed layout — `templates/` and `static/` as siblings of `main.py` — becomes a hard deployment contract with no override | `app/main.py` lines 10-13 |
| ADR-11 | Keep the C# injection sample in the repository without a project file | The sample exists to exercise static analysis and to illustrate a defect class; the consequence is that it cannot be built or tested and must not be mistaken for a data-access tier of this system | Three root `.cs` files; no `.csproj`/`.sln` in the checkout |


## 5.4 Cross-Cutting Concerns

### 5.4.1 Monitoring and Observability

Four signals exist, all of them incidental to the framework rather than built for observation. The repository declares no metric, no dashboard, no alert threshold and no SLO.

| Signal | Source | What it establishes | Limit |
|---|---|---|---|
| Access log line per request | uvicorn's default access logger on stderr, for example `INFO: 127.0.0.1:… - "GET / HTTP/1.1" 200 OK` | That a request was received, which path and verb were used, and the status returned | Unstructured text; no latency, no request identity, no client correlation; lost unless the supervisor captures stderr |
| `GET /health` | `app/main.py` lines 21-23 | That the process is running and the event loop answers | Constant payload; returns 200 even when `/` is failing, so it cannot distinguish a working site from a broken one |
| `/openapi.json` | Generated at import from the route table | The asserted interface: exactly `/` and `/health` with their media types | Static; describes intent, not observed traffic |
| Process exit and shutdown records | uvicorn lifecycle log lines | Startup success or failure, and clean termination | No exit-code contract, no alerting hook, no readiness gate |

Missing capabilities are as informative as the present ones: there is no `/metrics` endpoint, no Prometheus, OpenTelemetry, Sentry or other instrumentation library among the three dependencies, no timing of any handler, no error counter, no saturation gauge, and no health variant that checks the template or asset layer. The only way to know that rendering has broken is to observe a 500 in the access log or to fetch `/` directly. Because `/health` is the natural probe target for a supervisor and it never fails while the process lives, a monitor built on it alone would report green through a total failure of the landing page.

### 5.4.2 Logging and Tracing

| Aspect | State in this system | Evidence |
|---|---|---|
| Application logging | None. The module imports no logging facility, configures no logger, handler or formatter, and emits no log record | `app/main.py` lines 1-23 |
| Framework logging | uvicorn's defaults: an access logger per request and an error logger for startup, shutdown and unhandled exceptions, both to stderr, formatted as text | Observed stderr during startup, request handling and SIGTERM shutdown |
| Configuration surface | uvicorn's `--log-level` and `--log-config` flags exist but nothing in the repository sets them; no `log_config` file, no `dictConfig` call | `README.md` line 9; no logging configuration file in the checkout |
| Request correlation | None. No request ID is generated, no header is read or propagated, and no middleware exists to attach one | `app.user_middleware` is empty |
| Exception traces | Emitted to stderr by the framework when a handler raises, including the `TemplateNotFound` case; the client receives only `text/plain` "Internal Server Error" | Observed with `app/templates` removed |
| Distributed tracing | Not present. The system makes no outbound call, so there is no span to propagate and no trace context to accept | No HTTP client, no instrumentation package |
| Sensitive data in logs | Low risk by construction: no handler accepts input and no credential or cookie is processed, so logs carry method, path, status and client address only | Handler signatures in `app/main.py` lines 16-23 |

The practical consequence is that diagnosis depends entirely on retaining the process's stderr. Nothing rotates, ships or indexes it, so once the supervisor's buffer is gone the only remaining evidence of a failure is the client-visible status code.

### 5.4.3 Error Handling Patterns

Error handling is uniformly the framework's. The application code contains no `try`, no `except`, no fallback response and no validation branch; the exception-handler map holds only `HTTPException`, `RequestValidationError` and `WebSocketRequestValidationError`, all installed by FastAPI. Three patterns therefore cover every failure: routing errors become JSON detail responses, unhandled handler exceptions become a plain-text 500 through the server-error middleware, and import-time failures prevent the process from starting at all.

| Failure | Detected at | Externally visible result | Recovery available |
|---|---|---|---|
| `app/static` directory absent or unreadable | Import, when the mount is constructed (`app/main.py` line 13) | No listener; connection refused | Restore the directory and restart. No in-process recovery exists |
| `fastapi`, `uvicorn` or `jinja2` not installed | Import | No listener; connection refused | Install the declared dependencies |
| `app/templates` directory or `index.html` missing | Request time, inside `index` (`app/main.py` line 18) | `GET /` → 500 `text/plain` "Internal Server Error"; traceback on stderr; `/health` and `/static/style.css` unaffected | Restore the file; the handler recovers on the next request without a restart |
| Template present but malformed | Request time | 500, same envelope | Fix the template |
| Unknown path, including `/index.html`, `//`, `/static/` and `/favicon.ico` | Routing, before any handler | 404 with 22-byte `{"detail":"Not Found"}` body | Client-corrected; there is no catch-all route and no rewrite |
| Disallowed verb on a known path | Routing, before any handler | 405 with `allow: GET` and 31-byte `{"detail":"Method Not Allowed"}` body | Client-corrected |
| Non-canonical path form | Routing | 307 with an empty body and a `location` header | Client follows the redirect |
| Client disconnects mid-response | uvicorn | No application-visible effect; the handler has already rendered the document | Not applicable |
| Unhandled exception of any other kind | Request time | 500 `text/plain`; traceback on stderr | Manual diagnosis from stderr; no retry or fallback document exists |

```mermaid
flowchart TD
  Start["Request enters the ASGI application"] --> Routing{"Router resolves path and verb"}
  Routing -->|"path unknown"| E404["404 JSON detail Not Found"]
  Routing -->|"verb not allowed"| E405["405 JSON detail with allow header"]
  Routing -->|"slash mismatch"| E307["307 redirect to canonical path"]
  Routing -->|"route matched"| Handler["Handler coroutine runs"]
  Handler -->|"health"| OkHealth["200 JSON status ok"]
  Handler -->|"static file"| AssetCheck{"File present inside BASE_DIR static?"}
  AssetCheck -->|"no"| E404
  AssetCheck -->|"yes"| OkAsset["200, 304 or 206 from StaticFiles"]
  Handler -->|"index"| RenderTry{"Template loadable from BASE_DIR templates?"}
  RenderTry -->|"yes"| OkPage["200 text/html rendered document"]
  RenderTry -->|"no, TemplateNotFound"| Middleware["Server-error middleware catches the exception"]
  Middleware --> LogTrace["Traceback written to stderr"]
  Middleware --> E500["500 text/plain Internal Server Error"]
  ImportCheck{"app/static present at import?"} -->|"no"| NoSocket["RuntimeError during import, no socket bound"]
  ImportCheck -->|"yes"| Start
```

There is no retry, timeout, circuit breaker, bulkhead, graceful degradation or fallback document anywhere in the system, and no error path notifies anything other than stderr. The one recovery behaviour that exists is implicit: because the template is re-read per request, restoring the file ends the 500 condition without a restart, whereas a missing `static/` directory cannot be repaired without one.

### 5.4.4 Authentication and Authorization Framework

The system has no authentication or authorization framework. There is no identity provider, no token validation, no session store, no cookie, no password handling, no role model and no policy evaluation; the generated OpenAPI document declares no `securitySchemes` and no per-operation `security`, which is the machine-readable confirmation that no credential is expected.

| Enforcement layer | State | Consequence |
|---|---|---|
| Route-level dependencies | The router declares no dependencies (`router.dependencies` is empty) and no route uses `Depends`, so there is no injection point where an identity would be resolved | Adding an authenticated route would require introducing a dependency or middleware that does not exist today |
| Middleware stack | Empty (`app.user_middleware` is `[]`) | No credential extraction, no rejection short-circuit, no audit record |
| Handler logic | Neither handler inspects the request beyond passing it to the renderer | No path can behave differently for different callers |
| Documentation routes | Served without any restriction, alongside `/openapi.json` | The interface is fully discoverable by any anonymous caller |
| Data boundary | No data store and no per-user data | Nothing exists to authorize access to |

For this system the omission is proportionate: both routes are public, read-only, input-free and identical for every caller, so an authorization check would have nothing to decide. The architectural risk is forward-looking rather than present — the repository contains no composition point (no dependency, no middleware, no configuration module) at which an identity layer could be inserted without modifying `app/main.py`'s import block, which is the same constraint recorded in ADR-06.

### 5.4.5 Performance Requirements and Service Level Expectations

No performance requirement, SLA, SLO, error budget or capacity target is stated anywhere in the repository: no benchmark, no load test, no timeout setting, no concurrency limit and no statement in `README.md`. The only performance facts are the payload sizes on the wire and the latencies measured on a development host while documenting this section.

| Route | Response size | Measured latency (30 sequential requests, single worker) |
|---|---|---|
| `GET /` | 518 bytes, `text/html; charset=utf-8` | median 0.0006 s, p95 0.0008 s, max 0.0030 s |
| `GET /health` | 15 bytes, `application/json` | median 0.0005 s, p95 0.0006 s, max 0.0008 s |
| `GET /static/style.css` | 1046 bytes, `text/css; charset=utf-8` | median 0.0012 s, p95 0.0015 s, max 0.0149 s |
| Process cold start | — | approximately 322 s/1000 (322 ms) from launch to the first successful `/health` response |

The structural limits matter more than the numbers. Template rendering is synchronous inside an `async def` handler, so the disk read and render occupy the event loop; a slow or network-mounted `templates` directory therefore delays every concurrent request on that worker, not just the one that triggered it. Static lookups, by contrast, run on a worker thread and do not block the loop. One process serves one core's worth of event-loop work, since the documented command starts no additional workers, and no compression is configured, so the 518-byte page and 1046-byte stylesheet travel uncompressed. Rendered HTML is delivered without validators, so repeat visits always transfer the full document.

Capacity therefore scales linearly with process count and not at all with request complexity: replicas are interchangeable, need no coordination, and each carries its own copy of the template and asset tree. Any request-level target an operator adopts — availability, p95 latency, error rate — must be defined outside this repository, because the code asserts none.

### 5.4.6 Disaster Recovery and Business Continuity

Recovery is simple because there is nothing to lose: no database, no volume, no write path and no state that outlives a request. The recovery point objective is effectively zero (no data exists to restore) and the recovery time objective is the time to obtain the source tree, install three packages and start the process — approximately the measured cold start plus install time.

| Failure scenario | Blast radius | Recovery action | Note |
|---|---|---|---|
| Process crash or host loss | Total until restart, because a single process serves everything | Restart the process; any replica is equivalent | No session, connection or lock is lost, so recovery needs no cleanup |
| Missing `app/static` directory | Startup failure: no listener at all | Restore the directory and restart | The mount validates eagerly, so this cannot be repaired in place |
| Missing or malformed `index.html` | `GET /` only; `/health` and assets stay 200 | Restore the file; the next request succeeds without restart | Because the template is read per request, this is the only self-healing path |
| Dependency install failure at rebuild time | Cannot deploy | Resolve the three lower-bound constraints against the package index | Unpinned constraints mean a rebuild may resolve different versions than a previous deployment (ADR-08) |
| Public CDN unavailable for documentation assets | `/docs` and `/redoc` render shells without their UI | None from this repository; the landing page and health endpoint are unaffected | No local asset fallback exists |
| Accidental content change deployed | Every replica serves the changed page | Revert the file and redeploy, or edit it in place where `auto_reload` picks up the change | No versioning or approval gate exists between repository and runtime |
| Corrupted deployment of both asset folders | Total | Redeploy the source tree | The tree is the artefact; no separate configuration or data restore is required |

**Continuity characteristics.** Statelessness is the system's real resilience property: replicas can be created, destroyed or replaced at will, and a rolling replacement changes behaviour only when the new copy carries different template or stylesheet content. The gaps are procedural rather than technical. There is no documented runbook, no backup requirement (and nothing to back up), no failover configuration, no readiness gate that would keep a broken instance out of rotation, and no alerting — so recovery depends on someone noticing a 500 in a log or a visitor reporting a broken page. The liveness endpoint would not reveal that failure on its own, which makes an external check of `GET /` the only reliable continuity signal the system offers.


## 5.5 References

## 5.5 References

Every factual statement in this section is grounded in the files below or in behaviour observed while running them locally. No external web source was consulted for this section.

**Runtime and application code**

- `app/main.py` — the sole executable module: import list, `FastAPI(title="Quote App", version="0.1.0")`, `BASE_DIR`, the `Jinja2Templates` environment, the `/static` mount, and the `index` and `health` handlers (lines 1-23)
- `app/__init__.py` — empty package marker; confirms that importing `app` itself performs no initialisation
- `app/templates/index.html` — the landing-page document, its metadata, the quotation content and the single `/static/style.css` reference; also the evidence that the template contains no Jinja2 syntax
- `app/static/style.css` — the five `:root` colour tokens, the grid centring, the card, kicker, blockquote and author rules, and the `clamp()` responsive expression
- `app/` — the complete Python package, establishing that no configuration, persistence, authentication or logging module exists beside `main.py`
- `app/templates/` — the template directory consumed by the Jinja2 loader via `BASE_DIR/templates`
- `app/static/` — the asset directory consumed by the `StaticFiles` mount via `BASE_DIR/static`

**Packaging and documentation**

- `pyproject.toml` — `requires-python = ">=3.10"`, the three lower-bound dependencies, and the inert `[tool.uvicorn]` host and port values
- `requirements.txt` — the same three PEP 508 constraints, confirming that no lock file or pinning exists
- `README.md` — the documented run command `uvicorn app.main:app --reload` and the project structure the deployment depends on

**Non-runtime sample code (explicitly outside the architecture)**

- `TenantSchemaRepository.cs` — the deliberately vulnerable ADO.NET sample whose two methods define the tenant/schema data model that this system does not implement
- `TenantSchemaRepository_Fixed.cs` — the remediated variant: allow-list regex, out-bound revalidation, `sp_executesql` with `QUOTENAME()`, and the `{schemaName!r}` interpolation that prevents it from compiling
- `TenantSchemaRepositoryTests.cs` — the xUnit suite, its `dbo'].Orders; DROP TABLE Audit; --` payload, and the `dotnet test` instruction that cannot be followed without a project file

**Behaviour verified at runtime**

- Local execution of the repository with fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, jinja2 3.1.6 and CPython 3.12.3, resolving `app.main:app`: route table order (`/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc`, the `/static` mount, `/`, `/health`), empty `app.user_middleware`, framework-only exception handlers, an empty router dependency list, OpenAPI `paths` of exactly `/` and `/health`, the empty Jinja2 template cache with `select_autoescape`, and the response headers for `/`, `/health` and `/static/style.css`
- Failure-path observation with `app/static` and then `app/templates` removed, which produced the import-time `RuntimeError` and the request-time `TemplateNotFound` → 500 behaviour described in 5.2.1, 5.3.7 and 5.4.3
- Starlette's `responses.py` and `staticfiles.py` in the installed release, confirming that the `etag` derives from `st_mtime` and `st_size` and that static lookups run through `anyio.to_thread.run_sync`


# 6. SYSTEM COMPONENTS DESIGN

## 6.1 Core Services Architecture

### 6.1.1 Applicability Assessment

**Core Services Architecture is not applicable for this system.**

`quote-app` is a single-deployable web application, not a distributed system. The entire delivered product is one Python module of 23 lines (`app/main.py`), two static content artifacts (`app/templates/index.html`, `app/static/style.css`) and one empty package marker (`app/__init__.py`). It contains no independently deployable service, no remote procedure call, no message broker, no shared data store and no inter-process communication of any kind. There is therefore no service topology for this section to describe: the patterns the section prompt enumerates — service discovery, load balancing, circuit breaking, retry and fallback, auto-scaling rules, failover configuration and bulkheads — have no subject in this codebase, and the evidence for that absence is the complete file inventory rather than a configuration review.

| Criterion for a core services architecture | State in this repository | Evidence |
|---|---|---|
| Independently deployable service units | Exactly one unit: the ASGI application object exported by `app.main` | `app/main.py` line 8; no second entry point, no `[project.scripts]` in `pyproject.toml` |
| Inter-service network communication | None. The application opens no outbound connection on any code path | No HTTP client, database driver, broker client or socket call in `app/main.py` lines 1-23 |
| Shared or external data store | None. No database, volume, object store or write path | Whole-module inspection; no persistence dependency in `requirements.txt` |
| Service registry, discovery or mesh | None | No configuration file, environment variable, DNS name or registry client in the checkout |
| Container, orchestration or IaC artifacts | None | No `Dockerfile`, compose file, Kubernetes manifest, Helm chart or Terraform file in the checkout |
| Pipeline-defined environment promotion | None | No `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile` or equivalent |

**Why the omission is structural, not an oversight.** The application's whole purpose is to return one fixed HTML document and one fixed JSON literal. `GET /` renders a template that contains no template expressions — its output is byte-identical to the file on disk — and `GET /health` returns the constant `{"status": "ok"}` (`app/main.py` lines 16-23). There is no input to validate, no state to coordinate, no third party to call and no data to persist, so decomposing it into services would introduce network hops between components that today communicate by in-process function calls. The composition that does exist is module-level and happens once at import: the FastAPI object, the path anchor `BASE_DIR`, the Jinja2 environment and the `StaticFiles` mount (`app/main.py` lines 8-13). Section 5.1.2 catalogues those eleven in-process components (C-01 to C-11); this section treats the whole set as one service instance.

**What this section therefore documents.** Rather than a fictional service map, the remainder of 6.1 reports the three architecture properties the prompt asks for at the only granularity this system supports — the process instance:

| Prompt area | Treatment in this section | Where |
|---|---|---|
| Service components, communication, discovery, load balancing, circuit breaking, retry/fallback | Reported as one boundary with a single inbound protocol, and the listed mechanisms documented as absent | 6.1.2 |
| Horizontal and vertical scaling, auto-scaling, resource allocation, capacity planning | Reported as process-count scaling of a stateless instance, with measured throughput and memory figures | 6.1.3 |
| Fault tolerance, disaster recovery, data redundancy, failover, degradation | Reported as restart-based recovery plus one partial-degradation path that the liveness probe cannot detect | 6.1.4 |
| Service interaction, scalability and resilience diagrams | Three diagrams drawn at the process and operator boundary | 6.1.5 |

Operational concerns that apply to the single instance regardless of topology — observability, logging, error handling, authentication, performance expectations and business continuity — are covered in 5.4 rather than duplicated here. Deployment prerequisites are in 3.6.5, and the rationale for choosing a monolith over a decomposed design is in 5.3.


### 6.1.2 Service Components

**Service boundary.** The system exposes exactly one service boundary: the HTTP listener of the process started as `uvicorn app.main:app`. Everything the repository owns sits inside that boundary, and there is no boundary inside it. The unit of deployment, the unit of scaling and the unit of failure are the same object — one process hosting one ASGI application object (`app/main.py` line 8).

| Inside the service boundary | Outside and supplied by the operator |
|---|---|
| `app/main.py` (module-level composition and two handlers) | Interpreter and the three installed packages (`requirements.txt`) |
| `app/templates/index.html` (rendered per request) | Bind address, worker count, log level (command-line arguments) |
| `app/static/style.css` (served verbatim) | Process supervision, restart policy, container packaging, reverse proxy, TLS |
| The route table and the generated OpenAPI document | DNS name, upstream load balancer, monitoring and alerting |

**Responsibilities.** The service performs four jobs, all read-only and all request-scoped. Table 5.1.2 enumerates the internal components; the table below states what the service as a whole is responsible for.

| Interface | Implementation | Responsibility | Collaborators |
|---|---|---|---|
| `GET /` | `index` handler, `app/main.py` lines 16-18 | Render `index.html` and return it as `text/html`; the only handler that touches the filesystem | Jinja2 environment over `BASE_DIR/templates` |
| `GET /health` | `health` handler, `app/main.py` lines 21-23 | Return the constant `{"status": "ok"}` as `application/json` for liveness probing | None — no I/O, no dependency check |
| `/static/*` | `StaticFiles` mount, `app/main.py` line 13 | Serve files under `BASE_DIR/static` with `etag`, `last-modified` and byte-range support | Filesystem only |
| `/openapi.json`, `/docs`, `/redoc` | Framework defaults on the same app object | Publish the interface description generated at import | Route table; a public CDN for the browser-side `/docs` assets |

**Inter-service communication patterns.** There are none, in either direction. The service initiates no outbound request: `app/main.py` imports only `pathlib.Path`, `fastapi`, `fastapi.responses`, `fastapi.staticfiles` and `fastapi.templating` (lines 1-6), and no HTTP client, broker client or database driver appears in `requirements.txt`. The only protocol crossing the boundary is inbound HTTP/1.1 on a single TCP port; internally, every interaction is a direct in-process call (`router → handler → Jinja2 environment` or `router → StaticFiles`), as traced in 5.1.3. The one browser-side dependency — the Swagger UI and ReDoc asset bundles used by `/docs` and `/redoc` — is fetched by the visitor's browser from a public CDN and is never contacted by the server.

Because there is no second party to talk to, the contract between parts of the system is not a protocol but a set of in-process conventions: three CSS class names (`card`, `kicker`, `author`) shared between the template and the stylesheet, and the single URL `/static/style.css` linking them. Breaking either produces a silent visual regression rather than an error, because no schema, version or handshake validates it.

**Service discovery mechanisms.** None exist. Discovery is reduced to a single string literal supplied by the operator: uvicorn imports the module path `app.main` and looks up the attribute `app`, which is how `README.md` line 9 launches the service. Nothing in the repository registers the service anywhere, advertises an address, or resolves another service's address — there is no registry client, no environment-variable lookup and no configuration module. Two related facts follow:

- The bind address is not discoverable from the manifest. `pyproject.toml` lines 12-14 declare `host = "0.0.0.0"` and `port = 8000` under `[tool.uvicorn]`, but uvicorn configures itself only from command-line options, `uvicorn.run()` keyword arguments and `UVICORN_*` environment variables, so that table is never read. The documented command therefore binds uvicorn's default `127.0.0.1:8000`, which is reachable only from the local host.
- Any address that clients use — a DNS name, a container service name, a load-balancer VIP — is defined entirely outside this repository. The application never learns its own public identity and emits no absolute URLs, so it behaves identically behind any host name.

**Load balancing strategy.** The repository configures none, but the application is deliberately compatible with any balancing scheme. Because each request is served without session, cookie, cache dependency or per-client state, no affinity or sticky session is required: any replica can answer any request, in any order. Two qualifications matter operationally:

- **Replicas are interchangeable only if they carry the same content.** The template and stylesheet are shipped inside the process image and re-read from disk per request, so a rolling replacement that carries a stale `index.html` serves a stale page until that replica is replaced (5.4.6).
- **A naive load balancer built on `/health` would route traffic to a broken instance.** The probe payload is a constant and performs no I/O, so an instance whose template is missing returns `200` on `/health` while returning `500` on `/`. Any readiness decision must therefore be based on `GET /` rather than `GET /health` (see 6.1.4).

**Circuit breaker patterns.** Not present, and not applicable in the usual sense: a circuit breaker protects a caller from a failing dependency, and this service has no dependency to call. The nearest analogue is the framework's handling of its own failures, and it contains no breaker behaviour — a template that cannot be loaded raises `jinja2.exceptions.TemplateNotFound`, the server-error middleware converts it to a plain-text `500`, and the next request retries the render immediately with no threshold, cooldown, half-open state or fallback document. The only failure that stops the service before it can serve at all is import-time: `StaticFiles` validates its directory when the mount is constructed (`app/main.py` line 13), so a missing `app/static` prevents the process from starting rather than degrading one route.

**Retry and fallback mechanisms.** Neither exists in the service. No retry library is declared, no handler catches an exception, no timeout is configured on anything, and there is no fallback page, cached copy or static mirror of the landing page. The observable behaviour by failure type:

| Failure | Service behaviour | Fallback available |
|---|---|---|
| Template missing or malformed | `500 text/plain` "Internal Server Error"; traceback on stderr; `/health` and `/static/style.css` unaffected | None. Recovery is implicit: the template is re-read per request, so restoring the file fixes the next request without a restart |
| `app/static` missing at import | `RuntimeError` during import; no socket bound | None. Requires restoring the directory and restarting |
| Dependency not installed | `ImportError`; no socket bound | None. Requires installing the declared requirements |
| Unknown path or disallowed verb | `404` or `405` JSON detail from the router | Framework default only |
| Client disconnect | No application-visible effect; the document was already rendered | Not applicable |

Retry, where it happens at all, is a client-side or supervisory concern that this repository neither implements nor documents: a browser may retry a `500`, and a process supervisor may restart a dead process, but neither behaviour is configured here. Adding server-side resilience would require a dependency to retry against; the one legitimate target today is the filesystem read behind `GET /`, which the code performs without any recovery path.

| Mechanism the prompt asks about | Present | Closest existing behaviour | Where documented |
|---|---|---|---|
| Service discovery | No | Operator-supplied import string and bind arguments | `README.md` line 9; `pyproject.toml` lines 12-14 |
| Load balancing | No | Stateless replicas that need no affinity | This sub-section; 6.1.3 |
| Circuit breaker | No | Immediate `500`, no threshold or cooldown | This sub-section; 5.4.3 |
| Retry | No | Per-request template re-read makes restore-then-succeed possible | 5.4.3 |
| Fallback | No | No static mirror or cached page exists | 5.4.3 |


### 6.1.3 Scalability Design

**Scaling model.** The only axis that matters is process count. Each process is self-contained — no shared cache, no session, no database connection, no lock — so adding replicas adds capacity linearly in the range where the host's CPU is not yet saturated, and removes nothing from the others. Vertical scaling yields little: one process runs one event loop, and the largest per-request cost (`GET /`) is executed synchronously on that loop. The repository states no scaling target, no replica count and no resource request; every scaling decision below is available to an operator but absent from the checkout (see 3.6.5).

### Horizontal Scaling

Horizontal scaling is performed by the operator, not configured in the repository, through either of two equivalent routes: `uvicorn app.main:app --workers N`, which forks N worker processes sharing one listening socket, or N independent processes (or containers) behind a reverse proxy or load balancer. Neither route requires a code change, because nothing in the application is per-process stateful:

- No session, cookie or cache dependency means no affinity rule is needed (6.1.2).
- No shared data store means no coordination, no migrations and no connection-pool sizing.
- `BASE_DIR` (`app/main.py` line 10) resolves from `__file__`, so a replica started from any working directory finds its own `templates/` and `static/` siblings; those two folders must therefore ship inside every replica image (5.2.1).
- The `--workers` default is `$WEB_CONCURRENCY` when set and `1` otherwise, and it is rejected in combination with `--reload`, so the `README.md` line 9 development command can never run multi-worker.

Measured on the development host used for this analysis (80 logical CPUs, one loopback listener, 32 concurrent connections, raw HTTP requests over new connections, 3 s per sample), saturating a single process:

| Configuration | `GET /` | `GET /static/style.css` | `GET /health` |
|---|---|---|---|
| 1 process (uvicorn default) | ~6,400 req/s | ~800 req/s | ~7,000 req/s |
| 2 processes (`--workers 2`) | ~9,350 req/s | ~1,540 req/s | ~10,700 req/s |
| 4 processes (`--workers 4`) | ~9,200 req/s | ~3,550 req/s | ~10,400 req/s |

The page path gained about 46% at two processes and then flattened, while the static path kept scaling, which is what the code predicts: template rendering occupies the event loop, so page throughput per process is CPU-bound, whereas `StaticFiles` performs its stat and read on the anyio thread pool. Beyond two workers the single-loop client harness saturated near 10,500 req/s, so additional server-side gains could not be measured with it. Read these figures as indicative shape, not as a capacity promise: the repository defines no benchmark and no target (5.4.5).

### Vertical Scaling

| Resource | Behaviour of one process | Consequence for vertical sizing |
|---|---|---|
| CPU | One event loop per process; the `GET /` render runs synchronously inside the coroutine, so a slow filesystem delays every concurrent request on that worker | Additional cores help only if additional processes are also created; enlarging a single core does not raise single-process page throughput |
| Memory | Resident set measured at 50,164 KB after startup and 51,464 KB after 400 mixed requests (~2.6% growth): the working set is the interpreter, the three packages and one cached template | 64 MB per replica is a realistic planning floor; adding RAM buys no performance |
| Threads and file descriptors | 5 threads and 14 open descriptors at idle; no child worker processes at the default `workers=1` | No thread-pool or descriptor tuning is needed at any plausible traffic level |
| Disk | Two asset directories read on the request path; the stylesheet re-read per request, the template re-read and revalidated by mtime per request | A network-mounted or slow `templates/` directory degrades every request on the loop, not just the rendering one |

### Auto-Scaling Triggers and Rules

No auto-scaling rule, threshold, cooldown or metric definition exists in the repository: there is no metrics endpoint, no Prometheus or OpenTelemetry instrumentation, no timing of any handler and no counter of any kind (5.4.1). Any auto-scaler must be driven by signals external to the application.

| Candidate signal | Available from this system | Suitability as a scaling input |
|---|---|---|
| CPU utilisation of the process | Operating-system metrics | Sound. The page path is CPU-bound, so CPU tracks load in the direction the design predicts |
| Request rate | uvicorn access-log lines on stderr | Workable only if a log pipeline parses them; nothing in the repository rotates, ships or indexes stderr |
| Per-request latency | Not emitted. No timing exists in the code or the default log format | Unavailable without adding instrumentation |
| Saturation or queue depth | Not emitted. `--limit-concurrency` exists but reports only via `503` responses | Unavailable; a `503` burst is a lagging symptom rather than a leading signal |
| Health of the serving path | `GET /health` returns a constant, so it cannot drive scaling or rotation | Unsuitable as the sole trigger: it stays `200` when `/` fails (6.1.4) |

### Resource Allocation Strategy

Because the application exposes no configuration surface, allocation is entirely a matter of the launch command and the hosting platform. Three allocation facts follow from the measurements and from the framework's behaviour:

- **Processes, not threads.** The workload is single-loop; distributing replicas across cores via `--workers` or multiple instances is the only way to use more than one core. uvicorn's `--limit-concurrency` option caps in-flight requests and answers the excess with an immediate `503`, which bounds memory per replica at the cost of explicit rejection; nothing in the repository sets it.
- **No warm-up cost to schedule around.** Startup to the first successful `GET /health` was measured at 329 ms including interpreter start, so a new replica becomes usable almost immediately and no readiness delay needs to be budgeted for start-up work.
- **No graceful-drain configuration.** SIGTERM triggers uvicorn's normal shutdown sequence, but no drain period, connection-draining header or pre-stop hook is defined in the repository, so in-flight requests on a terminating replica are the platform's responsibility.

### Performance Optimisation Techniques

The techniques actually present are few, and all of them are inherited from the framework rather than written here:

| Technique | Present | Effect and evidence |
|---|---|---|
| Conditional requests and byte ranges on static assets | Yes | `/static/style.css` returns `etag`, `last-modified` and `accept-ranges: bytes`; a matching `If-None-Match` yields `304`, and `Range: bytes=0-9` yields `206` — the only HTTP-level caching the system offers |
| Import-time composition | Yes | All wiring happens once at import (`app/main.py` lines 8-13); no per-request setup exists |
| Template bytecode cache | No | `Jinja2Templates` is constructed with only `directory`, so `auto_reload` is True and `bytecode_cache` is None: every render stats the file, and the only cache is the revalidated template entry |
| Response caching for `GET /` | No | The rendered page carries no `cache-control`, `etag` or `last-modified`, so every page view transfers the full 518-byte document |
| Compression | No | Neither GZip middleware nor server compression is configured; the 518-byte page and 1,046-byte stylesheet travel uncompressed |
| Asynchronous render | No | `TemplateResponse` renders synchronously inside the `async def` handler, so filesystem read and render occupy the event loop |
| Multiple workers | No | Not in `README.md` and not in `pyproject.toml`; the documented command starts one process |

Two optimisations are therefore available to an operator without touching code: run more processes, and put a caching reverse proxy in front of `/` (the page is a constant for a given deployment, so it is trivially cacheable even though the application itself emits no validators). A third — moving the render off the event loop or adding cache headers — requires editing `app/main.py`.

### Capacity Planning Guidelines

Capacity is a linear function of replica count, not of request complexity, and the planning inputs are small enough to state completely:

| Planning input | Basis | Guidance |
|---|---|---|
| Per-replica throughput | Measured ~6,400 page views/s and ~800 static requests/s for one process on a many-core development host | Treat 1,000–2,000 req/s per replica as a conservative working figure on modest hardware; measure on the target platform before committing |
| Per-replica footprint | 50 MB resident, 5 threads, 14 descriptors, one listening socket | Reserve ~64 MB and one core per replica |
| Replica count floor | A single replica is a single point of failure; the repository defines no redundancy | Minimum two replicas behind a balancer for any availability expectation, since a crash removes all capacity until restart |
| Failure-domain sizing | Any replica can serve any request at any time (6.1.2) | Size on peak CPU, not peak memory or connection count; no connection-pool limit exists to exhaust |

The practical conclusion is that throughput is unlikely to be the binding constraint for a landing page: a single process measured in the thousands of requests per second, on a document that changes only when the template file changes. Replicas should be planned for availability and for rolling replacement, and the capacity conversation should be about how many instances must remain serving during a deploy, not about how many are needed to absorb load.


### 6.1.4 Resilience Patterns

**Resilience posture.** The system's resilience comes from having almost nothing to lose rather than from defensive engineering. It holds no persistent state, calls no external system and performs no write, so the failure modes are limited to "the process is running" and "the files it needs are present". What it lacks is equally important: no readiness gate, no alerting, no failover configuration and no fallback content. The mechanisms below are stated exactly as they exist; the prompt's pattern names are retained so the gaps are unambiguous.

### Fault Tolerance Mechanisms

| Mechanism | How it works here | Evidence |
|---|---|---|
| Statelessness | No session, cookie, cache entry, connection or lock outlives a request, so a replica can be replaced at any moment without losing work | Whole-module inspection of `app/main.py`; the only mutable state is the Jinja2 template cache |
| Fail-fast at import | `StaticFiles` validates its directory while the mount is constructed, so a missing `app/static` stops the process instead of leaving a half-working server | `app/main.py` line 13 raises `RuntimeError` during import in that case |
| Request isolation | Two independent handlers and one mount; a template failure on `/` does not affect `/health` or `/static/style.css`, which keep returning `200` | Verified with `app/templates` removed |
| Framework error mapping | Three handlers only — `HTTPException`, `RequestValidationError`, `WebSocketRequestValidationError` — convert known failures to JSON detail responses; any other exception becomes a plain-text `500` through the server-error middleware | FastAPI defaults; no application `try`/`except` exists |
| Self-healing content path | The template is re-read per request, so restoring `index.html` ends a `500` condition on the next request without a restart | `auto_reload` is True because `Jinja2Templates` is constructed with only `directory` |
| Process supervision | uvicorn handles SIGTERM/SIGINT and logs a clean startup and shutdown sequence; restarting a dead process is the operator's responsibility | `README.md` line 9; no supervisor unit exists in the checkout |
| Dependency pinning as a tolerance mechanism | Absent. Constraints are lower bounds only, so a rebuild may resolve different versions | `requirements.txt` lines 1-3; `pyproject.toml` lines 6-10 |

There is no bulkhead, no timeout, no rate limit, no queue and no shed-load mechanism. uvicorn's `--limit-concurrency` would provide rejection-with-`503` beyond a threshold, but nothing in the repository sets it.

### Disaster Recovery Procedures

Recovery point objective is effectively zero and recovery time objective is the time to obtain the source tree, install three packages and start the process — approximately the 329 ms cold start measured for this analysis plus installation time. No runbook, backup schedule, restore procedure or escalation path exists in the checkout; the procedure below is therefore derived from how the system behaves, and business continuity is analysed in 5.4.6.

| Scenario | Blast radius | Recovery action | Recovery characteristics |
|---|---|---|---|
| Process crash or host loss | Total until restart; one process serves everything | Restart, or replace with any equivalent replica | No state to clean up; succeeds as soon as the interpreter and assets are present |
| Missing `app/static` directory | Total: no listener at all | Restore the directory and restart | Cannot be repaired in place, because the mount validates at import |
| Missing or malformed `index.html` | `GET /` only; `/health` and assets stay `200` | Restore the file; the next request succeeds | The only self-healing path, and the only recovery that needs no restart |
| Dependency install failure during rebuild | Deployment impossible | Resolve the three lower-bound constraints against the package index | Unpinned constraints make the resolved set non-reproducible |
| Public CDN unavailable (browser side) | `/docs` and `/redoc` render shells without their UI; landing page and health unaffected | Nothing available from this repository; no local asset fallback exists | Third-party dependency outside the service boundary |
| Bad content deployed | Every replica serves the changed page | Revert the file and redeploy, or edit in place and let `auto_reload` pick it up | No approval gate or versioning exists between repository and runtime |

### Data Redundancy Approach

The system stores no data, so there is nothing to replicate, back up or reconcile. Redundancy exists only in two forms:

- **Content redundancy across replicas.** Each replica carries its own copy of the two asset files inside its image — the same bytes, independently readable, with no shared mount and no synchronisation requirement.
- **A single client-side cache.** `/static/style.css` is the only response carrying validators (`etag`, `last-modified`, `accept-ranges`), so a browser can answer a repeat request with `304` or a partial `206`. Responses from `/` carry no validators and are always re-rendered and re-transferred.

The durable copy of the system is the Git repository itself: the source tree is the deployment artifact, so recovering the "data" means checking out a commit. No database, volume, object store or write path exists to protect.

### Failover Configurations

None are configured anywhere in the repository. There is no primary/standby pair, no leader election, no DNS-based failover, no health-gated rotation and no multi-region arrangement; the checkout contains no load balancer, orchestrator or infrastructure definition of any kind (3.6.3).

| Failover capability | Present | Consequence |
|---|---|---|
| Automatic process restart | Only if the supervising platform supplies it | Without a supervisor, a crash leaves the service down until manual intervention |
| Health-gated traffic removal | No | An instance failing on `/` but answering `/health` stays in rotation, because the probe cannot see the failure |
| Standby replica | No definition; possible by running more processes | Redundancy is an operator choice, not a property of the application |
| Address or region failover | No | DNS, VIPs and routing are entirely external to this repository |

Because replicas are interchangeable and stateless, failover is technically simple — the missing piece is not capability but configuration: nothing in the checkout trips it automatically, and nothing detects that it is needed.

### Service Degradation Policies

The system has no degradation policy — no fallback page, no cached copy of the landing page, no static mirror, no read-only mode and no way to signal partial availability. What actually happens when part of the system fails is determined entirely by which file is missing:

| Failed element | `/` | `/health` | `/static/style.css` | Signal an operator would see |
|---|---|---|---|---|
| `index.html` missing or malformed | `500 text/plain` | `200` | `200` | A traceback on stderr and a `500` line in the access log; green on the health probe |
| `app/static` missing | Service does not start | — | — | Import `RuntimeError`; connection refused |
| Process dead | Connection refused | Connection refused | Connection refused | Supervisor event; nothing from the application |
| Slow or network-mounted `templates/` | Latency rises for every request on that worker | Unaffected | Unaffected | No metric records it; only observed client latency reveals it |

The critical property of this table is the first row: degraded service is silent. `/health` returns `200` because it performs no I/O, so a monitor that checks only the health endpoint reports a healthy system while every page view fails. The only reliable degradation signal this system offers is an external check of `GET /` itself, which is why 6.1.5 draws the probe target as the page rather than the health endpoint. Introducing a real degradation policy would require either a readiness endpoint that renders the template or a fallback document served on render failure; neither exists, and neither can be added without editing `app/main.py`.


### 6.1.5 Required Diagrams

Three diagrams cover the section's architectural claims at the only granularity the system supports: one process, replicated without coordination. Each is labelled with a stable identifier for cross-referencing from 5.1 (high-level architecture), 5.4 (cross-cutting concerns) and 6.1.2 to 6.1.4.

| Diagram | Label | Question it answers | Detailed in |
|---|---|---|---|
| Service interaction | D-6.1-01 | What a caller reaches, and what the service never calls | 6.1.2 |
| Scalability architecture | D-6.1-02 | Where capacity comes from and what must be replicated | 6.1.3 |
| Resilience patterns | D-6.1-03 | Which failure produces which outcome, and what stays hidden | 6.1.4 |

### Diagram D-6.1-01 — Service Interaction

There is exactly one hop: a caller reaches the single listener on one TCP port, and everything after that is an in-process call. The diagram deliberately shows the mechanisms that do not exist, because their absence is the architectural fact this section reports.

```mermaid
flowchart LR
  subgraph Actors["Actors outside the process boundary"]
    Browser["Web browser"]
    Probe["Liveness probe"]
    OpCheck["Operator check of GET /"]
  end
  subgraph Instance["Service instance: one process running uvicorn app.main:app"]
    Server["uvicorn HTTP/1.1 listener on one TCP port"]
    Router["Router: /static, / and /health"]
    IndexH["index handler"]
    HealthH["health handler"]
    StaticH["StaticFiles mount"]
    Jinja["Jinja2 environment"]
    TplFile[("templates/index.html on disk")]
    CssFile[("static/style.css on disk")]
  end
  NoOut["No outbound call exists: no service registry, message broker, database, cache or downstream API"]
  Browser -->|"GET /"| Server
  Browser -->|"GET /static/style.css"| Server
  Probe -->|"GET /health"| Server
  OpCheck -->|"GET / is the reliable signal"| Server
  Server --> Router
  Router -->|"path /"| IndexH
  Router -->|"path /health"| HealthH
  Router -->|"prefix /static"| StaticH
  IndexH --> Jinja
  Jinja -->|"stat, render per request"| TplFile
  StaticH -->|"stat, read per request"| CssFile
  Server -.->|"never invoked"| NoOut
```

### Diagram D-6.1-02 — Scalability Architecture

Capacity is added by adding processes. Each replica is a complete, independent copy of the application and its two asset files, and no arrow connects replicas to one another — there is no cache, session or coordination channel for one to share.

```mermaid
flowchart TB
  Clients["Web browsers"]
  Balancer["Load balancer or reverse proxy: not defined in this repository"]
  subgraph Lever["Operator scaling levers, all outside the code"]
    L1["uvicorn --workers N, or N separate processes"]
    L2["Replica count set by the hosting platform"]
    L3["uvicorn --limit-concurrency to cap in-flight work with 503"]
  end
  subgraph Pool["Replica pool: shared nothing"]
    R1["Replica 1: app package with its own templates and static copy"]
    R2["Replica 2: app package with its own templates and static copy"]
    R3["Replica 3: app package with its own templates and static copy"]
  end
  Ready["Readiness gate must probe GET / ; GET /health alone stays green through a render failure"]
  Clients --> Balancer
  Balancer --> R1
  Balancer --> R2
  Balancer --> R3
  L1 -.->|"raises processes per host"| R2
  L2 -.->|"raises replica count"| R3
  L3 -.->|"bounds concurrent work"| R1
  Ready -.->|"drives rotation"| Balancer
```

### Diagram D-6.1-03 — Resilience Pattern Implementations

The diagram traces the failure paths that exist, distinguishing the one self-healing recovery (restoring the template) from the failures that need a restart, and marking the branch where the liveness probe stays green while page rendering is broken.

```mermaid
flowchart TD
  Start["Process launch or inbound request"] --> Alive{"Process started?"}
  Alive -->|"no: app/static missing, mount raises RuntimeError"| NoBoot["No listener bound, connection refused"]
  Alive -->|"yes"| Route{"Route requested"}
  Route -->|"GET /health"| HealthOk["200 application/json status ok, constant payload"]
  Route -->|"GET /static/style.css"| CssOk["200 text/css with etag, 304 on match, 206 on range"]
  Route -->|"GET /"| Tpl{"Template loadable from BASE_DIR/templates?"}
  Tpl -->|"yes"| PageOk["200 text/html, 518 bytes"]
  Tpl -->|"no: jinja2 TemplateNotFound"| Err500["500 text/plain Internal Server Error"]
  Err500 --> Trace["Traceback written to stderr only"]
  Trace --> Blind["Health probe still reports 200: degradation is silent"]
  Err500 --> Fix["Operator restores index.html"]
  Fix --> SelfHeal["Next request renders correctly, no restart needed"]
  NoBoot --> Restore["Operator restores the directory"]
  Restore --> Restart["Restart the process"]
  Restart --> Revive["Listener accepts traffic again"]
  HealthOk --> ProbeNote["Proves the event loop answers, not that pages render"]
```

Reading the three diagrams together gives the section's conclusion: the system is trivially scalable in the only dimension that matters (interchangeable processes) and poorly instrumented in the dimension that hurts (silent partial failure), because the endpoint provided for probing tests process liveness rather than the serving path.


### 6.1.6 References

- `app/main.py` — the entire service: `FastAPI(title="Quote App", version="0.1.0")` (line 8), `BASE_DIR` path anchor (line 10), Jinja2 environment (line 11), `StaticFiles` mount validated at import (line 13), `index` handler (lines 16-18), `health` handler (lines 21-23); established the single service boundary, the absence of middleware, error handling, retry, outbound clients and lifecycle hooks.
- `app/templates/index.html` — fixed 18-line document with no template syntax; established that `GET /` output cannot vary by request and that a missing file is a runtime, request-time failure.
- `app/static/style.css` — 46-line stylesheet served verbatim with no imports or external URLs; established the static delivery path and the class-name contract with the template.
- `app/__init__.py` — empty package marker; established that importing `app` performs no initialisation.
- `pyproject.toml` — project metadata, `requires-python >=3.10`, the three lower-bound dependencies (lines 6-10) and the inert `[tool.uvicorn]` host and port table (lines 12-14).
- `requirements.txt` — the same three constraints without pins, hashes or a lock file; established that dependency resolution is not reproducible and that no client, driver or broker library is present.
- `README.md` — the documented two-command workflow, `uvicorn app.main:app --reload` (line 9), which binds uvicorn's default loopback address and never starts multiple workers.
- `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` — inspected and excluded: no `.csproj`/`.sln` in the checkout, no reference from any Python module or manifest, so they contribute no service, no runtime path and no scalability or resilience property.
- `app/` — package folder confirming that only four files, one template and one stylesheet constitute the deployable unit.
- `app/templates/`, `app/static/` — the two asset folders that must ship inside every replica, since both paths resolve from `BASE_DIR` with no fallback.
- [web] Uvicorn settings documentation — [uvicorn.dev/settings](https://www.uvicorn.dev/settings) and the [0.29.0 settings reference](https://raw.githubusercontent.com/Kludex/uvicorn/0.29.0/docs/settings.md) — confirmed that uvicorn reads only command-line options, `uvicorn.run()` arguments and `UVICORN_*` environment variables, that no `[tool.uvicorn]` TOML table exists, that `--host` defaults to `127.0.0.1` and `--port` to `8000`, and that `--workers` defaults to `$WEB_CONCURRENCY` or `1`, is invalid with `--reload`, and that `--limit-concurrency` answers excess requests with `503`.
- [web] Uvicorn CLI source, [uvicorn/main.py](https://raw.githubusercontent.com/Kludex/uvicorn/main/uvicorn/main.py) — confirmed the Click option defaults and environment-variable prefix behind the scaling and binding behaviour described in 6.1.2 and 6.1.3.

Related specification sections referenced in this text: 3.6.5 (deployment requirements), 5.1.2 and 5.1.3 (components and data flows), 5.2.1 (component coupling and replication), 5.3 (technical decisions), 5.4.1 (observability), 5.4.3 (error handling), 5.4.5 (performance expectations) and 5.4.6 (business continuity).


## 6.2 Database Design

### 6.2.1 Applicability Assessment

**Database Design is not applicable to this system.**

The delivered product, `quote-app`, holds no database, opens no connection to any data store, and writes nothing at runtime. Its entire storage requirement is satisfied by two read-only files that ship inside the deployment artefact. There is therefore no schema to design, no index to tune, no replica to configure and no backup to schedule; the sections below report that absence precisely and then document the one data model that does appear in the checkout, which belongs to an unbuilt sample rather than to the running application.

#### 6.2.1.1 Basis of the Determination

The determination rests on the complete file inventory (ten tracked files) and on inspection of every executable line. `app/main.py` is the only Python module that contains code, and it is 23 lines long: six imports (`pathlib`, then four FastAPI modules), four module-level assignments and two handlers. No handler, import, middleware or startup hook reaches a data store, because nothing in the process can — the dependency set declares three packages and none of them is a database driver, ORM or cache client.

| Capability | State in this repository | Evidence |
|---|---|---|
| Database engine or driver | None. No driver package, no ODBC/JDBC/ADO.NET reference in the Python product | `pyproject.toml` lines 6-10 and `requirements.txt` lines 1-3 declare exactly `fastapi`, `uvicorn[standard]`, `jinja2` |
| Connection configuration | None. No connection string, DSN, host, port or credential is read anywhere | `app/main.py` lines 1-23 read no environment variable and open no configuration file |
| Schema, DDL or migration | None. No `.sql` file, no `CREATE TABLE`, no model class, no `alembic.ini` | Repository inventory: the only `.sql`-shaped text lives inside the C# sample's string literals |
| Write path | None. No `open(..., "w")`, no upload handler, no temp file, no ORM session flush | `app/main.py` lines 1-23; 60 mixed requests against a running instance created and modified no file in the tree |
| Runtime datastore handle | None. The process holds three sockets (one listener, plus accepted connections), pipes, `/dev/null`, its log redirect and its event-loop descriptors | Process file-descriptor table inspected during live traffic |
| External data service | None. No object store, broker, search index or cache server is addressed | No client library in the dependency set; no outbound connection in the handler code |

A repository-wide search for storage vocabulary — `sqlite`, `sqlalchemy`, `psycopg`, `pymysql`, `mysql`, `postgres`, `redis`, `memcach`, `mongo`, `alembic`, `migrat`, `orm`, `session`, `cache`, `connectionstring` — returns hits in only three files, all of them the C# sample described in 6.2.1.2. Zero hits occur in `app/main.py`, `app/templates/index.html`, `app/static/style.css`, `pyproject.toml`, `requirements.txt` and `README.md`.

#### 6.2.1.2 The Only Data Model in the Checkout

Three namespace-less C# files at the repository root describe a SQL Server schema-per-tenant design:

| File | Role in the sample | Referenced by the Python product |
|---|---|---|
| `TenantSchemaRepository.cs` | Deliberately vulnerable repository: parameterised `INSERT`/`SELECT` on `Tenants`, then `string.Format` splicing of the stored `SchemaName` into nested `EXEC()` T-SQL | No |
| `TenantSchemaRepository_Mixed` alias `TenantSchemaRepository_Fixed.cs` | Remediated repository: allow-list validation plus `QUOTENAME()` inside a parameterised `sp_executesql` call | No |
| `TenantSchemaRepositoryTests.cs` | xUnit tests asserting that the payload `dbo'].Orders; DROP TABLE Audit; --` is accepted by the vulnerable path and rejected by the fixed one | No |

This sample is a scanner fixture, not a storage tier of the system, for four independently sufficient reasons:

- **No build definition.** There is no `.csproj`, no `.sln`, no `Directory.Build.props` and no `.cs` file anywhere else in the tree, so neither the repository classes nor the tests can be built or run; the sample's own `dotnet test` instruction has nothing to execute.
- **No reference from the product.** No Python module imports, shells out to, or otherwise mentions these files; `requirements.txt` and `pyproject.toml` contain no .NET artifact, and `README.md` describes only the FastAPI application and omits the C# files from its structure listing.
- **Not compilable as written.** `TenantSchemaRepository_Fixed.cs` line 33 interpolates `{schemaName!r}` into its exception message — Python `repr` syntax, invalid inside a C# interpolated string — and the tests' header promises "a fake `SqlCommand` implementation" that the file never defines, while the tests themselves construct `new TenantSchemaRepository("fake")` and then open a `SqlConnection`.
- **Provenance.** Git history shows the sample arriving first (commit `0ca0b8c`, "Add C# nested dynamic SQL injection test case"), with its own README describing only the injection exercise, and the web product arriving later (commit `bb9e679`, "New Web project"), which replaced the README and left the C# files in place unreferenced.

Because the model is neither built nor reachable, it cannot have indexes, backups or replication configured in any environment. It is documented in this section as *intent* — the design a team would be reviewing if the sample were promoted into a service — and the section 3.5.2 account of the same two tables remains the authoritative description of its objects.

#### 6.2.1.3 How the Remaining Sub-Sections Are Framed

Every area the section prompt enumerates is addressed below, at the granularity the repository actually supports: the absent capability is stated with its evidence, and the closest existing mechanism is named so an operator knows what is really holding the data.

| Prompt area | Treatment | Where |
|---|---|---|
| Schema design: entities, models, indexes, partitioning, replication, backup | Reported absent for the application; the sample's implied model, access paths and isolation strategy documented as intent | 6.2.2 |
| Data management: migrations, versioning, archival, storage and retrieval, caching | Reported absent as database concerns, with the filesystem read path that replaces them documented and measured | 6.2.3 |
| Compliance: retention, backup and fault tolerance, privacy, audit, access control | Reported absent, with the properties that make the absence low-risk (no personal data, no writes, no credentials) stated explicitly | 6.2.4 |
| Performance: query optimisation, caching, pooling, read/write splitting, batching | Reported absent, with the measured caching behaviour of the two HTTP responses that carry data | 6.2.5 |
| Required diagrams | One ERD of the sample's model, one data-flow diagram of the delivered runtime, one replication diagram showing what replicates and what does not | 6.2.6 |

**What would make this section applicable.** A future change would have to add a driver dependency, a connection configuration source, DDL or a migration tool, and at least one write path — four additions, none of which exists. Until then, the persistence properties of the system are those of a static content server, and the operational concerns that would otherwise live in a database chapter (durability, recovery, access control) are carried by the deployment platform and by Git.


### 6.2.2 Schema Design

The application has no schema. `app/main.py` defines no model, issues no statement and never acquires a connection, so the design questions this sub-section normally answers — what the entities are, how they relate, which keys and indexes enforce those relations, how the data is partitioned, replicated and backed up — have no object in the running system. What the checkout does contain is a described-but-unbuilt SQL Server model inside the C# sample of 6.2.1.2, and that model is documented below as design intent, with each element marked according to whether the code states it or leaves it unspecified. Where the two versions of the sample differ, the fixed version is used as the reference because it states the identifier contract explicitly.

#### 6.2.2.1 Entity Relationships

The delivered system has no entities and therefore no relationships. Its only structured payloads are the constant JSON body `{"status": "ok"}` (`app/main.py` line 23) and the rendered HTML document, which contains a quotation, an attribution and two CSS class hooks — content literal to the template file, not records retrieved from anywhere.

The sample describes three related objects. All of them are reached only through the two statements in `TenantSchemaRepository.cs` lines 35 and 58 and the dynamic statement at lines 69-72, and the relationships below are those the SQL text states, not those a schema declares.

| Object | Kind | What the code evidences | What is unspecified |
|---|---|---|---|
| `Tenants` | Base table | Two columns, `TenantId` and `SchemaName` (line 35); `TenantId` used as the lookup predicate (line 58) | Column types, lengths, keys, uniqueness, nullability |
| `sys.schemas` | SQL Server catalog view | Read through `name = '{0}'` (line 70) | Nothing — server-defined |
| `<schema>.Orders` | Per-tenant table, one per tenant schema | Selected with `SELECT * FROM [{0}].Orders` (line 71) and, in the fixed file, `N'SELECT * FROM ' + QUOTENAME(@schema) + N'.Orders'` (line 88) | Every column, the primary key, foreign keys, and whether the table exists at all |

The relationship is a one-to-one mapping from a tenant row to a schema, and a one-to-many from that schema to its `Orders` rows: the `SchemaName` column is the handle that turns a tenant identifier into the namespace where that tenant's data lives. Because the mapping is expressed only as string interpolation into an identifier position, no foreign key enforces it — SQL Server cannot reference a schema name as a key, and no DDL exists to try.

```mermaid
erDiagram
    TENANTS {
        string TenantId "lookup key in WHERE TenantId = @tenantId; type and key not declared"
        string SchemaName "identifier of the tenant schema; constrained only by application code"
    }
    TENANT_SCHEMA {
        string name "one SQL Server schema per tenant, addressed as an identifier"
    }
    ORDERS {
        string columns "SELECT * only; no column list, no DDL, no key exists"
    }
    TENANTS ||--|| TENANT_SCHEMA : "SchemaName names"
    TENANT_SCHEMA ||--o{ ORDERS : "holds the tenant's rows"
```

**Diagram D-6.2-01 — Entity relationship model of the documented-intent sample.** Drawn from the SQL text alone; no keys, types or constraints are asserted because the checkout declares none.

One behavioural detail of the read path belongs here because it bears on the relationship's semantics: the guard at `TenantSchemaRepository.cs` lines 69-72 executes its `EXEC` only when the schema *does not* exist (`IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = '{0}')`). For a tenant properly registered in the schema it names, the statement therefore returns an empty result set, which is consistent with the tests asserting only `Assert.NotNull(result)` and never an expected row count. The read path is a payload harness for the dynamic-SQL sink, not a functioning tenant query, and the entity relationship above should be read the same way.

#### 6.2.2.2 Data Models and Structures

**Application data structures.** There are three, all in memory and all immutable for the life of a request: the FastAPI application object (`app/main.py` line 8), the `Jinja2Templates` instance that holds a compiled-template cache (line 11), and the two response payloads. None is persisted, serialised to disk or carried between requests.

**Sample data structures.** Two ADO.NET types appear in the C# files and nowhere else:

| Structure | Where | What it carries |
|---|---|---|
| `DataTable` | `TenantSchemaRepository.cs` lines 62, 77-79; `TenantSchemaRepository_Fixed.cs` lines 76, 96-97 | The result of the dynamic `SELECT *`, filled by `SqlDataAdapter`; returned empty when the tenant row is absent |
| `SqlConnection` / `SqlCommand` pair per method | Same files, opened per call | Connection lifetime scoped to one method invocation; no session, transaction or unit of work spans two calls |

The in-memory `DataTable` is the only structure the model materialises, and its shape is entirely determined at run time by whatever columns `Orders` happens to have — which is why no column-level data dictionary can be written from this repository.

**Constraints.** The repository declares no database constraint of any kind. The one constraint that exists is enforced in application code, in the fixed version only:

| Constraint | Layer | Rule | Declared where |
|---|---|---|---|
| Schema name must be a plain identifier | Application, C# | `^[A-Za-z_][A-Za-z0-9_]{0,127}$`, applied on write and again on read-back | `TenantSchemaRepository_Fixed.cs` lines 23, 30-35, 44, 81 |
| No equivalent exists in the vulnerable version | — | Any string is accepted and later spliced into T-SQL | `TenantSchemaRepository.cs` lines 36-37, 69-72 |
| Primary key, unique, foreign key, check, not-null | Database | None. No DDL exists in the checkout | Repository inventory (no `.sql`, no `CREATE TABLE`, no `.csproj`) |

#### 6.2.2.3 Indexing Strategy

No index is created, altered, dropped or hinted anywhere in the repository: the text `CREATE INDEX`, `INDEX`, `PRIMARY KEY` and `UNIQUE` appears in no file, and the sample's two statements are the only queries in evidence. What can be recorded is the access path each statement implies, and whether anything enforces it.

| Object | Predicate used by the code | Index the access path requires | Enforced |
|---|---|---|---|
| `Tenants` | `WHERE TenantId = @tenantId` (line 58) — one row per tenant expected | Unique index or primary key on `TenantId` | No. Two tenants could share an identifier, and the lookup would fail at `ExecuteScalar` ("more than one row") rather than return a deterministic tenant |
| `Tenants` | `INSERT INTO Tenants (TenantId, SchemaName)` (line 35) | None implied by the insert itself | No |
| `sys.schemas` | `WHERE name = '{0}'` (line 70) | The catalog's own index on `name` | Supplied by SQL Server, not by this repository; a dynamic name in the predicate also defeats plan reuse |
| `<schema>.Orders` | `SELECT *` with no predicate (lines 71, 88) | No predicate, so no supporting index is implied; the full row image is transferred regardless | No. `SELECT *` also couples the result shape to whatever columns the table acquires later |

The absence is not a tuning gap to be closed but a consequence of the sample never being built: there is no project file, no connection string and no server, so an index recommendation would have nowhere to run. For the application, the equivalent statement is simpler still — the only two "queries" it performs are a filesystem stat-and-read of `templates/index.html` and of `static/style.css`, and the only index over those files is the filesystem's own directory structure.

#### 6.2.2.4 Partitioning Approach

The sample's partitioning strategy is isolation by schema: each tenant's `Orders` table lives in a schema whose name is stored per tenant, which gives physical separation without a partition function. The strategy is stated only by the shape of the query at lines 69-72, and three of its operational consequences are visible in the code:

- **A tenant is provisioned by creating a schema**, but no DDL in the checkout creates one; the sample assumes the schema already exists and merely tests for its absence.
- **The isolation boundary is a shared database, not a shared table.** One set of `sys.schemas` entries and one `Tenants` table are common to all tenants, so a compromise of the `Tenants` row redirects every subsequent read.
- **No table-level partitioning exists** — no partition function, scheme, filegroup, or columnstore — so growth is handled by the database engine's own file allocation.

The application partitions nothing, because it stores nothing. Its only separation of concerns on the storage side is directory-based: `templates/` and `static/` are distinct roots resolved from `BASE_DIR` (`app/main.py` lines 10-13), each mounted or loaded independently, with `StaticFiles` confined to the `static` directory and no path escaping it.

#### 6.2.2.5 Replication Configuration

No replication is configured, in either the application or the sample:

| Replication mechanism | Present | Evidence |
|---|---|---|
| SQL Server Always On availability group, mirroring or log shipping | No | No connection string, server name or failover partner exists; the sample accepts a connection string through its constructor and stores it in a private field (`TenantSchemaRepository.cs` lines 20-25) |
| Read replica or secondary endpoint | No | Every statement uses the single `_connectionString` supplied to the constructor; no second endpoint is modelled |
| Application-level dual write or outbox | No | Each method opens its own connection and issues one statement; nothing coordinates two stores |
| Content replication across service replicas | Yes, by deployment only | Each instance carries its own copy of the two asset files inside its image; no shared mount or synchronisation channel exists (6.1.4) |

The read/write topology the delivered system actually has is therefore a fan-out of identical, independent read-only copies of two files, not a replicated database. Nothing reconciles them, because there is nothing to reconcile — the bytes are the same in every replica by construction, and a divergent replica is a stale image rather than a lagging follower.

#### 6.2.2.6 Backup Architecture

No backup exists at any layer of this system, and none is defined in the repository: there is no dump script, no snapshot job, no retention schedule, no dump destination, no `pg_dump`/`BACKUP DATABASE` invocation and no storage credential of any kind.

| Asset | What protects it | Recovery point objective | Recovery mechanism |
|---|---|---|---|
| Application source, template and stylesheet | The Git history, which is the authoritative copy and the deployment artefact | The last commit — the working tree is the same bytes that run | Check out the commit and redeploy; no data restore step exists |
| Rendered page content | Nothing beyond the source file | Zero — the page is derived from the file on every request | Restore `app/templates/index.html`; the next request renders from it without a restart (verified: an edit changed the served byte count within about a second and a revert changed it back) |
| Request history | Nothing. uvicorn writes access lines to stderr and the application writes no log file | Total loss on process exit unless the platform captures stderr | Outside the repository; no rotation, shipping or indexing exists |
| Sample database | Nothing. No instance exists to back up | Not applicable | Not applicable |

The recovery posture follows from the schema rather than defeating it: with no persistent state, the only thing to lose is the code, and the code is the deployment artefact. This is the same conclusion section 6.1.4 reaches from the availability side, and it is the reason this sub-section has no schedule to document.


### 6.2.3 Data Management

Data management for this system is content management. The only stored artefacts are three source files that the process reads, and every mechanism below — migration, versioning, archival, retrieval, caching — exists either as a Git operation or as a read from the filesystem. The database-shaped versions of those mechanisms are absent by construction, and this sub-section reports both sides.

#### 6.2.3.1 Migration Procedures

There are no migration procedures: no `alembic.ini`, no `migrations/` directory, no SQL migration file, no schema-version table, no `CREATE TABLE` or `ALTER TABLE` anywhere in the tree, and no migration tool in the dependency set. A repository-wide search for `alembic` and `migrat` returns hits only inside the C# sample, where they occur as prose about SQL Server, not as tooling.

Deploying a change is therefore a file replacement, not a schema transition:

| Change type | How it is applied today | Migration needed | Rollback |
|---|---|---|---|
| Page content or markup | Edit `app/templates/index.html`; the running process picks it up on the next request because the template is revalidated per render | None | Restore the previous file from Git; no restart required |
| Styling | Edit `app/static/style.css`; served from disk on the next request | None | Same as above |
| New route, mount or handler | Edit `app/main.py` and restart or redeploy the process | None | Redeploy the previous commit |
| Any change that would introduce storage | Requires a new dependency, a connection configuration source, DDL and a migration tool — none of which exists | Yes, but nothing is in place to run it | Not available; this remains a greenfield decision |

Because the template is revalidated on each render, a content change needs neither a restart nor a cache purge — the properties that make a static site pleasant to operate also mean there is no migration step over which to be careful. The consequence to note is the opposite of the usual one: the running system can be changed without leaving a record, since the file edit is the deployment.

#### 6.2.3.2 Versioning Strategy

Three version surfaces exist, and only one of them describes the system's data:

| Surface | Value | Where | Notes |
|---|---|---|---|
| Application version | `0.1.0` | `pyproject.toml` line 4, `README.md`, and `FastAPI(title="Quote App", version="0.1.0")` at `app/main.py` line 8 | Surfaces as the `info.version` of the served OpenAPI document at `/openapi.json`; nothing enforces that the three copies agree |
| Content version | Git commit identity | Not referenced by the code | The served bytes carry no version, build identifier or comment marker, so a page view cannot be traced to a commit |
| Dependency versions | Lower bounds only | `requirements.txt` lines 1-3, `pyproject.toml` lines 6-10 | `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`; no pins, upper bounds, hashes or lock file |

There is no schema version, no migration ledger and no data-contract version, because there is no schema. Two consequences are worth stating plainly:

- **Builds are not reproducible.** A fresh install during this analysis resolved the same three constraints to `fastapi` 0.168.2, `jinja2` 3.1.6 and `uvicorn` 0.58.0 — all far above their declared floors. A rebuild months later can resolve differently, and the served bytes could change through template-engine behaviour rather than through any edit.
- **Cache busting has no version to use.** Neither asset filename is hashed (`/static/style.css` is a fixed path), so a client holding a cached stylesheet must be revalidated by the `etag` the mount emits; there is no `?v=` parameter, no content hash in the path and no build step that would add one.

For the sample, versioning is moot: no DDL means no schema version to track, and the only version-like artefact is the SQL Server identifier length limit (128 characters) encoded in the fixed file's regular expression at line 23.

#### 6.2.3.3 Archival Policies

Nothing is archived, because nothing accumulates. The application has no record of a request, no history of a render and no row to age out; there is no archival job, no retention sweep, no cold-storage tier and no dump destination, and no storage credential exists to write one.

What remains after the process stops is entirely a function of the platform:

| Artefact | Retention | Controlled by |
|---|---|---|
| Application and content source | Indefinite, as Git history | The repository; no pruning, expiry or rewrite exists |
| Access log lines (method, path, status) | Until the platform rotates or discards them | uvicorn writes them to stderr (`INFO: 127.0.0.1:... "GET / HTTP/1.1" 200 OK`); the application neither writes a log file nor rotates one |
| Rendered responses | Not retained anywhere | Neither the application nor the mount stores a response |
| Sample tenant data | Nothing to retain — no instance exists | Not applicable |

The practical consequence: the only historically queryable record of this system's operation is whatever the surrounding platform captured from stderr, and the only historically queryable record of its content is the commit history. Any retention policy an operator needs must be imposed at that layer, since nothing in the repository expresses one.

#### 6.2.3.4 Data Storage and Retrieval Mechanisms

The storage tier is the filesystem, and it is read, never written. Retrieval happens through two independent paths, both created at import and both anchored to the module's own directory so the process works from any working directory:

```python
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
```

| Path | Read by | Access pattern | Write capability |
|---|---|---|---|
| `app/templates/index.html` | Jinja2 environment (`app/main.py` line 11) | Located, stat-ed and rendered on each `GET /`; 519 bytes on disk, 518 served | None in the application; the file changes only through a deploy or an edit |
| `app/static/style.css` | `StaticFiles` mount (`app/main.py` line 13) | Stat-ed and its bytes streamed on each request under `/static`; 1,046 bytes | None. No route accepts a body, no upload handler exists |
| Any other path | — | Not addressed by the code | None |

Two observations from live requests sharpen how this retrieval behaves:

- **The template file is the live data source.** Appending 11 bytes to `index.html` while the server ran changed the served document from 518 to 529 bytes within about a second, with no restart; reverting the file restored 518 bytes on the next request. Rendering therefore re-reads the source of truth rather than serving a startup snapshot — the closest thing this system has to a database read, and it is a filesystem read.
- **The served document is byte-shorter than the file on disk.** The 519-byte file is returned as 518 bytes because Jinja2's default `keep_trailing_newline=False` drops the final newline; the template contains no expressions, so its output is otherwise identical to the file.

Retrieval is confined to the two directories by construction: `StaticFiles` resolves requested paths inside `BASE_DIR/static` and refuses traversal outside it, and the Jinja2 loader resolves names relative to `BASE_DIR/templates`. Neither path has a fallback, so a missing file surfaces as a `500` on `/` rather than as a default document, and a missing `static/` directory raises at import before the process binds a socket.

#### 6.2.3.5 Caching Policies

No cache tier is configured: no Redis, Memcached, in-process cache library, CDN origin or reverse-proxy cache appears in the repository or the dependency set. What exists are two incidental caches, both inherited from the framework, whose measured behaviour is:

| Response | Validators emitted | Revalidation result | Consequence |
|---|---|---|---|
| `GET /` | None — only `date`, `server`, `content-length: 518`, `content-type` | No `304` path exists | Every view transfers the full 518-byte document, however recently it was fetched |
| `GET /static/style.css` | `etag: "f062d3734e0975867e2292d72cbf68bd"`, `last-modified`, `accept-ranges: bytes` | A matching `If-None-Match` yields `304`; a `Range` request yields `206` | Browser and intermediary caching work as intended without any application code |

In-process, the `Jinja2Templates` object holds one compiled template plus its loader. Because it is constructed with only `directory`, `auto_reload` is enabled and `bytecode_cache` is unset: each render stats the file, and a changed mtime triggers a recompile. That is why the edit-without-restart behaviour above works, and it is also the reason a network-mounted `templates/` directory would slow every page view — the stat happens on the event loop.

The policy gap is therefore one line of code wide: `GET /` emits no `cache-control`, no `etag` and no `last-modified`, so a constant document is re-sent on every view even though it is trivially cacheable. Section 3.5.4 records the same two mechanisms from the storage perspective; this account adds the header-level measurements.


### 6.2.4 Compliance Considerations

Compliance obligations attach to data, and this system stores none. Its compliance posture is therefore unusually easy to state: there is no personal data at rest, no record retention period to enforce, no audit trail to preserve and no credential to protect. The obligations that remain — availability, integrity of the served content, and the security of the deployment host — sit with the operator. The tables below state each area, and the design gap that would appear if the sample's model were ever promoted to a real storage tier.

#### 6.2.4.1 Data Retention Rules

No retention rule is expressed anywhere in the repository: no TTL, no expiry column, no retention configuration key, no deletion job, no data-subject-erasure route. There is nothing to which a retention period could apply, because no request, view, identifier or content byte is recorded.

| Data category | Retained by the system | Where it survives | Retention control |
|---|---|---|---|
| Personal data | None collected. The template contains no form, input, cookie or script, and no handler reads client identity | — | Not applicable |
| Request metadata | Path, method and status, written to stderr in uvicorn's access line | The platform's log sink, if it captures stderr | Platform policy; no rotation or expiry is configured here |
| Content and code | Indefinitely, as Git history | The repository and the deployed image | VCS policy; no pruning exists |
| Sample tenant data | Nothing; no instance exists | — | Not applicable |

The one retention decision an operator does face is log retention for stderr: because the application neither rotates nor ships it, however long the platform keeps those lines becomes the system's effective retention period.

#### 6.2.4.2 Backup and Fault Tolerance Policies

There is no backup policy, because there is no backup (6.2.2.6). Fault tolerance is limited to what statelessness provides: any instance can be replaced at any moment without losing accepted work, since no work outlives the response that carries it. The policies below are the ones the system can actually honour.

| Failure | Data lost | Recovery action | Time to recover |
|---|---|---|---|
| Process crash or host loss | None — nothing was retained | Restart or replace the instance | Interpreted startup; the first successful health response was measured at 329 ms in 6.1.3 |
| Corrupt or absent `index.html` | Served content only; source recoverable from Git | Restore the file; the next request renders from it | Immediate, no restart |
| Absent `static/` directory | Service does not start | Restore the directory and restart | One restart cycle |
| Bad content released | None; the previous bytes are a commit away | Revert the commit and redeploy, or edit in place and let the revalidation pick it up | One request after the revert |
| Loss of the whole deployment | The running instance only | Redeploy from the repository | Dependency install plus start-up |

Read together, these policies amount to a recovery point objective of the last commit and a recovery time objective of one deployment. Nothing needs a restore procedure, a snapshot, a point-in-time recovery or a verified backup; the durable copy is the Git repository and the restore command is a checkout.

#### 6.2.4.3 Privacy Controls

| Privacy surface | State | Evidence |
|---|---|---|
| Data collection | None. No form, no input element, no query parameter read, no header inspected, no client identifier derived | `app/templates/index.html` lines 1-18; `app/main.py` lines 16-23 |
| Client-side storage or tracking | None. No cookie is set (no `Set-Cookie` on any response), no session middleware, no analytics or tag script, no browser storage | Response headers from live requests; `index.html` contains no `<script>` |
| Third-party requests from the page | None from the landing page: its only external reference is `/static/style.css` | `index.html` line 7 |
| Third-party requests from tooling pages | `/docs` and `/redoc` load their UI bundles from a public CDN in the visitor's browser; the server never contacts the CDN and no visitor data is sent by this code | Framework defaults on the same app object |
| Data at rest | None, therefore no encryption-at-rest obligation and no key management | Repository inventory |

The absence of collection is what makes the absence of consent tooling, privacy notices, data-subject-access paths and encryption-at-rest configuration correct rather than negligent. One residual item is worth flagging because it is easy to overlook: the access log written to stderr records client IP addresses by default, so a server-side log sink does hold one class of personal data even though the application collects nothing.

#### 6.2.4.4 Audit Mechanisms

No audit mechanism exists. There is no audit table, no structured event log, no trace or correlation identifier, no write-ahead record of changes, and no retention of who requested what beyond the access line's IP address, path and status.

| Audit question | Answerable today | From where |
|---|---|---|
| Was a specific page served, and with what status? | Yes, if stderr was captured | uvicorn access log: `"GET / HTTP/1.1" 200 OK` |
| Who changed the content? | Yes, indirectly | Git commit history — the file edit is the deployment |
| Which data was modified, by whom? | Not applicable: the system performs no write | — |
| Did a privileged statement execute in the database? | No | Nothing in the sample records the statements it builds; the deliberately vulnerable path would execute injected T-SQL with no trace (see `TenantSchemaRepositoryTests.cs` lines 16, 50) |

That last row is the audit gap of the intent model: a design in which a stored string becomes executed T-SQL has a destructive statement path with no log of the statement text, no row-count record and no change capture. Any promotion of the sample to a real service would need statement-level auditing for dynamic SQL before it could claim an audit trail; nothing in the checkout provides one.

#### 6.2.4.5 Access Controls

| Control | State | Notes |
|---|---|---|
| Authentication and authorisation | None. Every route is anonymous and read-only; `GET /`, `GET /health`, `/static/*` and the OpenAPI pages are all public | No auth dependency, middleware, token validation or role model exists in `app/main.py` |
| Secrets in the repository | None. No password, key, DSN or connection string is committed | The sample accepts its connection string as a constructor argument (`TenantSchemaRepository.cs` lines 20-25) and stores it privately, so even the intent model keeps the credential out of source |
| Database accounts and grants | None exist; no instance is provisioned | — |
| Filesystem and process isolation | The only real control: the deployment user's permissions on the asset directories, and whatever network boundary the platform places in front of the listener | Nothing in the repository restricts or configures it |

One clarification belongs here, because the sample's most prominent security feature is easy to mis-file: the identifier allow-list in the fixed version (`^[A-Za-z_][A-Za-z0-9_]{0,127}$`, applied on write at line 44 and again on read-back at line 81) is an input-validation control that prevents code injection. It is not an access control — it does not decide *who* may read a tenant's rows. In the intent model, tenant separation rests entirely on schema naming plus the single connection string shared by every call, with no row-level security and no per-tenant credential; any code holding that connection string can read every tenant's `Orders` table. A production design of that model would need either per-tenant credentials or database-enforced row-level security, neither of which is present.


### 6.2.5 Performance Optimization

There is no query to optimise, no pool to size and no batch to tune, so this sub-section answers each prompt area with the absent capability and the measured behaviour that takes its place. Where the sample describes a database access pattern, the performance property the code implies is stated, because those properties are the ones a reader would otherwise assume were designed.

#### 6.2.5.1 Query Optimization Patterns

The delivered system issues no queries. Its retrieval work is two filesystem operations per request — a stat/render of `templates/index.html` on `GET /` and a stat/stream of `static/style.css` on the mount — and the only optimisation visible in the code is structural: everything is wired once at import (`app/main.py` lines 8-13), so no request pays for setup.

For the intent model, the two sample versions differ in exactly the dimension that governs plan reuse:

| Pattern | Vulnerable version | Fixed version |
|---|---|---|
| Statement text | Built per call with `string.Format`, so each tenant's schema name produces distinct T-SQL text (`TenantSchemaRepository.cs` lines 69-72) | Constant batch text with the identifier supplied as `@schema` to `sp_executesql` (`TenantSchemaRepository_Fixed.cs` lines 86-94) |
| Plan reuse | None across tenants; every distinct interpolated string is a new compilation | One plan for the shape, reusable across tenants because only the parameter value changes |
| Result shape | `SELECT *` transfers every column of `Orders` regardless of need (line 71) | Same `SELECT *`; the fix addresses injection, not projection |
| Predicate on `Tenants` | Parameterised equality on `TenantId` (line 58), so the lookup is sargable | Identical (line 72) |

So the one performance advantage the remediation buys is incidental to its purpose: a plan-cacheable shape instead of a per-tenant compilation. Neither version has a covering index, a projection list or a row limit, and no statement in the repository could be tuned because no instance exists to accept an index.

#### 6.2.5.2 Caching Strategy

Caching is the only prompt area with mechanisms in place, and it operates entirely within a single request's lifetime and at the HTTP layer:

| Layer | Mechanism | Effect |
|---|---|---|
| In-process template cache | Compiled template held in the `Jinja2Templates` instance; revalidated by mtime because the object is built with only `directory` | Repeated renders skip parsing; each render still stats the file and re-emits the document |
| HTTP validators on static assets | `etag`, `last-modified` and `accept-ranges` from `StaticFiles` | A repeat request can be answered with `304` or a partial `206` without re-transferring the 1,046-byte stylesheet |
| HTTP validators on the page | None emitted | No `304` path exists; each view re-transfers 518 bytes |
| Compression | None | Neither the page nor the stylesheet is compressed, since no GZip middleware is configured |
| Server-side or CDN cache | None | No cache tier, origin shield or proxy cache is defined |

The measured baseline for the uncached path is in 6.1.3: about 6,400 page views/s and 800 static requests/s from a single process on a many-core host, with a 50 MB resident set. The asymmetry in that measurement follows from the mechanisms above — the static path runs on the thread pool and can be revalidated client-side, while the page path renders synchronously on the event loop and can never be revalidated.

Three improvements are available without introducing a data store, and their absence is a choice the repository does not record: emit `cache-control` and an `etag` on `GET /` (the document is constant for a given deployment), enable compression for two small text payloads, and move the render off the event loop. None is implemented.

#### 6.2.5.3 Connection Pooling

No connection pool exists, because there is no connection to pool. The application opens no socket other than its listener: the process's descriptor table during live traffic contains three sockets (the listener and accepted connections), pipes, `/dev/null`, its log redirect and event-loop descriptors, with no datastore handle among them.

For the intent model, pooling would be the default rather than a design decision: `System.Data.SqlClient` pools connections per connection string, so each `using var conn = new SqlConnection(_connectionString)` in the sample (`TenantSchemaRepository.cs` lines 32, 51; `TenantSchemaRepository_Fixed.cs` lines 46, 65) returns its connection to a shared pool at scope exit, and no `MinPoolSize`, `MaxPoolSize`, timeout or lifetime is configured anywhere because there is no configuration file to configure it in. Two properties of that design are worth noting if it were ever built: pooling is keyed by the connection string, so a schema-per-tenant model shares one pool across all tenants rather than partitioning capacity per tenant; and each method holds its connection for the duration of one statement, so pool pressure tracks concurrent requests rather than request duration.

#### 6.2.5.4 Read/Write Splitting

No read/write splitting exists, and the workload gives it nothing to split: 100% of the delivered system's requests are reads, and the application performs zero writes on every code path. The sample, if built, would also defeat naive splitting — both of its methods read and it contains no write to route, but its `RegisterTenant` would be the only writer, and it names a single connection string with no secondary endpoint for reads.

The nearest existing analogue of a read-scaling strategy is replica count: because instances are stateless and serve identical bytes, capacity is added by starting more processes rather than by directing reads to a secondary (6.1.3). There is no primary, so there is no split.

#### 6.2.5.5 Batch Processing Approach

No batch processing exists at any layer: no bulk endpoint, no background worker, no scheduler, no queue, no `asyncio` task created at startup, no retry queue and no chunked import. Every operation is one request for one resource, and the largest unit of work the system performs is a single template render.

| Batch capability | Present | Closest existing mechanism |
|---|---|---|
| Bulk insert or bulk read | No | One `INSERT` per call in the sample (line 35); no table-valued parameter, `SqlBulkCopy` or batching |
| Scheduled or background jobs | No | None; the process does no work outside a request |
| Multi-item retrieval in one call | No | Each request returns one document or one file |
| Streaming or pagination | No | The full 518-byte document or the full stylesheet is returned; `accept-ranges` on the stylesheet is the only partial-transfer capability |

This absence is a property of the workload rather than a limitation: there is nothing to batch when each request is independent and returns a constant document, and no accumulation point exists where batching would reduce cost.


### 6.2.6 Required Diagrams

Three diagrams carry this section's claims: the schema model that exists only as intent, the data flow of the system that actually runs, and the replication picture — which is a picture of content copies rather than of database copies.

| Diagram | Type | Question it answers | Drawn in |
|---|---|---|---|
| D-6.2-01 | ERD | What entities the intent model names, and how a tenant reaches its rows | 6.2.2.1 |
| D-6.2-02 | Data flow | Where the served bytes come from, and where a datastore is absent | 6.2.6 |
| D-6.2-03 | Replication architecture | What is duplicated across instances, and what has no copy at all | 6.2.6 |

### Diagram D-6.2-02 — Data Flow of the Delivered System

The left lane is the only flow that executes: a request reaches a route, the route either renders the template or streams the stylesheet from disk, and the response leaves with no write, no transaction and no datastore in the path. The right lane is the sample's would-be flow, separated because no process, handler or build reaches it.

```mermaid
flowchart LR
  subgraph Delivered["Delivered runtime: every path is a read"]
    InReq["Inbound HTTP request"]
    RouterNode["Router: /, /health, /static"]
    JinjaEnv["Jinja2 environment<br/>compiled-template cache"]
    StaticMount["StaticFiles mount"]
    TplFile[("templates/index.html<br/>519 B on disk")]
    CssFile[("static/style.css<br/>1046 B on disk")]
    PageOut["200 text/html<br/>518 B, no validators"]
    CssOut["200 text/css<br/>etag, last-modified, accept-ranges"]
    HealthOut["200 application/json<br/>status ok"]
  end
  subgraph SampleLane["Documented intent: never executed"]
    RepoClass["TenantSchemaRepository<br/>no project file, not referenced"]
    TenantsTbl[("Tenants<br/>TenantId, SchemaName")]
    OrdersTbl[("per-tenant Orders table")]
  end
  InReq --> RouterNode
  RouterNode -->|"GET /"| JinjaEnv
  RouterNode -->|"/static/*"| StaticMount
  RouterNode -->|"GET /health"| HealthOut
  JinjaEnv -->|"stat and render per request"| TplFile
  StaticMount -->|"stat and stream per request"| CssFile
  JinjaEnv --> PageOut
  StaticMount --> CssOut
  RepoClass -.->|"parameterized INSERT"| TenantsTbl
  TenantsTbl -.->|"SchemaName read back as an identifier"| RepoClass
  RepoClass -.->|"EXEC dynamic SELECT"| OrdersTbl
```

The direction of the arrows in the runtime lane is the section's central finding: bytes flow from the source tree to the response, and nothing flows back. There is no arrow into a store because no write path exists anywhere in `app/main.py`.

### Diagram D-6.2-03 — Replication Architecture

Content is replicated by deployment; data is not replicated at all, because there is none. Every instance holds its own copy of the two asset files inside its image and its own in-process template cache, and no channel connects instances to one another.

```mermaid
flowchart TB
  GitRepo[("Git repository<br/>the only durable copy")]
  Image["Replica image<br/>app package, templates, static"]
  subgraph Pool["Replica pool: shared nothing"]
    R1["Replica 1<br/>own template cache and asset bytes"]
    R2["Replica 2<br/>own template cache and asset bytes"]
  end
  Browser["Browser cache<br/>revalidates style.css by etag"]
  Absent["Absent capability: primary and standby,<br/>log shipping, read replica, snapshot, backup target"]
  GitRepo -->|"checkout: the only promotion step"| Image
  Image -->|"copied into"| R1
  Image -->|"copied into"| R2
  R1 -->|"200 with etag"| Browser
  R2 -->|"200 with etag"| Browser
  GitRepo -.->|"no second copy of the data exists to replicate"| Absent
```

Two properties are worth reading off the diagram. First, the replication topology is a single fan-out from an immutable source, so there is no conflict resolution, no lag to monitor and no consistency model beyond "same bytes, same commit". Second, the only lagging replica in the system is the browser cache, and it is bounded by `etag` revalidation of the stylesheet — which is also the only response on which a stale copy is even detectable.

### Reading the Three Diagrams Together

D-6.2-01 shows the model a team would design against if the sample were promoted into a service: a tenant registry, a schema per tenant, and a per-tenant table reached through a runtime-composed identifier. D-6.2-02 shows that the delivered system's equivalent of that path is a filesystem read, so the only "retrieval" to optimise is a stat and a render. D-6.2-03 shows that what redundancy exists is content redundancy across identical instances, not data redundancy across database nodes.

The consequence for operations is consistent across all three: there is no database to administer — no schema to migrate, no index to rebuild, no replica to fail over, no backup to verify — and the whole of this section's compliance surface reduces to protecting the Git repository and the deployment host.


### 6.2.7 References

- `app/main.py` — the entire executable surface of the system (23 lines): the single ASGI object (line 8), the `BASE_DIR` path anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount (line 13), `GET /` (lines 16-18) and `GET /health` (lines 21-23). Established that no connection, query, session, write or configuration read exists on any code path.
- `app/templates/index.html` — 18-line, 519-byte static document with no template expressions, no form, no script and one external reference (`/static/style.css`, line 7). Established that the page cannot vary by request, that no client data is collected, and that the served body is 518 bytes because Jinja2 drops the trailing newline.
- `app/static/style.css` — 1,046-byte hand-written stylesheet with no imports or external URLs. Established the second filesystem read path and the only response that carries cache validators.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, so no engine or connection is created at startup.
- `pyproject.toml` — `version = "0.1.0"` (line 4) and the three lower-bound dependencies (lines 6-10); established the absence of any driver, ORM, cache client or migration tool, and the non-reproducible dependency resolution described in 6.2.3.2.
- `requirements.txt` — the same three constraints with no pins, upper bounds, hashes or lock file; established both the absence of storage libraries and the absence of a dependency version discipline.
- `README.md` — the FastAPI run instructions and the structure listing, which omits the C# files; established that the documented product is the web application alone.
- `TenantSchemaRepository.cs` — the vulnerable sample: `INSERT INTO Tenants (TenantId, SchemaName)` (line 35), `SELECT SchemaName FROM Tenants WHERE TenantId = @tenantId` (line 58), the `string.Format` splice into `IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = '{0}') EXEC('SELECT * FROM [{0}].Orders')` (lines 69-72) and the `SqlDataAdapter` fill (lines 76-79); established the intent model's tables, its access paths, its missing constraints, and the inverted existence guard noted in 6.2.2.1.
- `TenantSchemaRepository_Fixed.cs` — the remediated sample: the identifier regex `^[A-Za-z_][A-Za-z0-9_]{0,127}$` (line 23), validation on write (line 44) and on read-back (line 81), and `sp_executesql` with `QUOTENAME(@schema)` (lines 86-94); established the only constraint anywhere in the repository, the plan-reuse property in 6.2.5.1, and the non-compiling `{schemaName!r}` interpolation at line 33 that shows the sample was never built.
- `TenantSchemaRepositoryTests.cs` — the payload `dbo'].Orders; DROP TABLE Audit; --` (line 16), the validation theory rows (lines 128-137) and the assertions that check only `Assert.NotNull` (lines 52, 121, 187); established the sample's purpose as a scanner fixture and the absence of any audit trail over the statements it builds.
- `app/`, `app/templates/`, `app/static/` — the complete deployed package and its two asset folders, both resolved from `BASE_DIR` with no fallback; established the extent of the storage tier and the reason every replica must carry both folders.
- `pyproject.toml`, `requirements.txt`, `README.md` and the whole tree, searched for `sqlite`, `sqlalchemy`, `psycopg`, `pymysql`, `postgres`, `redis`, `memcach`, `mongo`, `alembic`, `migrat`, `orm`, `session`, `cache` and `connectionstring` — the search returned hits only inside the three C# files, which is the negative evidence behind 6.2.1.1.
- Git history in this checkout — commits `0ca0b8c` (the C# sample and its own README), `e2d6172` and `bb9e679` ("New Web project", which replaced the README with the FastAPI one); established the sample's provenance and that it predates, and is unreferenced by, the delivered product.
- Live requests to `uvicorn app.main:app` from this checkout — `GET /` returned `200` with `content-length: 518` and no cache validators, `GET /health` returned `{"status":"ok"}`, `GET /static/style.css` returned `200` with `etag`, `last-modified` and `accept-ranges`, and `/openapi.json` listed `['/', '/health']`; 60 requests created and modified no file, the process held no datastore descriptor, and an 11-byte edit to `index.html` changed the served body to 529 bytes without a restart and back to 518 after a revert. These observations established the retrieval, write-absence and caching behaviour recorded in 6.2.2.6, 6.2.3 and 6.2.5.

Related specification sections referenced in this text: 3.5.1 and 3.5.2 (datastore inventory and the same tenant-schema model, which remains authoritative for its objects), 3.5.4 (caching solutions, viewed from the storage side), 6.1.1 (why the architecture is not a distributed system), 6.1.3 (measured throughput, memory and start-up figures reused here) and 6.1.4 (redundancy and recovery posture).

A note on one identifier: the table in 6.2.1.2 refers to the remediated sample under an incorrect alias; the file is `TenantSchemaRepository_Fixed.cs`, as listed above and used throughout 6.2.2 to 6.2.5.


## 6.3 Integration Architecture

## 6.3 Integration Architecture

> **Integration Architecture is not applicable for this system.** `quote-app` initiates no outbound call, consumes no credential, subscribes to no event and depends on no external service at run time. Its one external contract is *inbound* HTTP, and the sub-sections below document that contract — its protocol, its absent auth, its absent throttling, its versioning and its generated documentation — rather than an integration topology that does not exist.

### 6.3.1 Applicability Assessment and Integration Scope

The determination rests on inspection of every executable line in the delivered product and on live traffic against a running instance. `app/main.py` is 23 lines: six imports (`pathlib`, four FastAPI modules), four module-level statements that build the application object, the path anchor, the template environment and the static mount, and two `GET` handlers (`app/main.py` lines 1-23). No import resolves a network client, no handler opens a connection, and the declared dependency set contains nothing that could (`requirements.txt` lines 1-3: `fastapi`, `uvicorn[standard]`, `jinja2`).

| Integration capability | State in this repository | Evidence |
|---|---|---|
| Outbound HTTP, RPC or GraphQL client | None. No `requests`, `httpx`, `aiohttp`, `grpc` or SDK import; no URL is constructed anywhere | `app/main.py` lines 1-6; `requirements.txt` lines 1-3 |
| Message broker producer or consumer | None. No Kafka, AMQP, Redis, SQS or MQTT client; the serving process held exactly three sockets, of which one was a TCP socket: its own `LISTEN` socket | Dependency set; process descriptor table inspected under live traffic |
| Database driver or ORM | None. No connection string, DSN, session or query exists in the Python product | Whole-module inspection; see 6.2 |
| Webhook receiver or callback route | None. All seven route-table entries are `GET`-only for application code; no route accepts a body | Route table from the imported `app` object |
| Identity provider, token validation or session store | None. No JWT, OAuth, cookie or auth middleware; `/openapi.json` declares no `securitySchemes` | `app.user_middleware` is `[]`; generated schema contains no `components` |
| Credential, API key or configuration lookup | None. The module reads no environment variable and opens no configuration file | `app/main.py` lines 1-23 |
| Scheduler, worker or background task | None. No lifespan handler, no cron, no queue drain; the process does work only inside a request | `app.router.lifespan_context` is the framework default; no `asyncio` task is created |
| Gateway, proxy or IaC definition | None. No `Dockerfile`, CI pipeline, Kubernetes manifest, nginx or Terraform file in the checkout | Repository inventory (ten tracked files) |

**Why the omission is structural rather than an oversight.** The application's entire accomplishment is to return two fixed documents: `GET /` renders a template whose output is byte-identical to the file on disk (518 bytes served), and `GET /health` returns the literal `{"status": "ok"}` (15 bytes). Every byte the system sends is derivable from the source tree; nothing it sends depends on another system's state, and nothing it receives is parsed into a value. A call to any external service would introduce the first piece of data the application does not already own — and with it the first timeout, retry, credential and contract this repository would have to hold. None of those exists.

That is also why the section prompt's areas have no subject in the usual sense. The table states how each is treated.

| Prompt area | Treatment in this section | Where |
|---|---|---|
| API design: protocol, authentication, authorization, rate limiting, versioning, documentation | Documented as the real inbound interface of the system, with the absent controls stated explicitly and the framework behaviour that stands in their place measured | 6.3.2 |
| Message processing: events, queues, streams, batch, error handling | Reported absent at every layer, with the closest existing mechanism named for each | 6.3.3 |
| External systems: third-party patterns, legacy interfaces, gateway, service contracts | Documented as four named parties — browser, operator, PyPI, browser-side CDN — plus the one interface the checkout describes but never builds, namely the C# sample's SQL Server access | 6.3.4 |
| External dependencies | Enumerated with the version constraint each is declared under, the version the install resolved, and the role it plays at run time | 6.3.5 |
| Integration flow, API architecture and message flow diagrams, with sequence diagrams for key flows | Drawn at the only granularity the system supports: one listener, two handlers, one asset mount, and one request's round trip | 6.3.6 |

**What would make this section applicable.** A change would have to add, at minimum, an outbound client dependency, a configuration source for its endpoint and credential, timeout and retry policy in code, and a contract test or schema for the payload — four additions, none of which exists. Until then the system's integration properties are those of a static content server: one protocol inbound, nothing outbound, and every external party supplied by the operator or by the layout of the deployment platform. Cross-cutting concerns that would normally sit beside integration — authentication and authorization (5.4.4), error handling (5.4.3), observability (5.4.1) — are analysed in 5.4; the third-party inventory is in 3.4.



### 6.3.2 API Design

The system's only integration contract is the interface it exposes. Two application handlers, one asset mount and four framework routes accept HTTP requests; there is no second direction. The table is the complete surface, observed against a running instance of this checkout.

| Path | Verbs accepted | Response | Documented in `/openapi.json` |
|---|---|---|---|
| `/` | `GET` only | `200 text/html; charset=utf-8`, 518 bytes | Yes, `operationId` `index__get` |
| `/health` | `GET` only | `200 application/json`, 15 bytes `{"status":"ok"}` | Yes, `operationId` `health_health_get` |
| `/static/*` (in practice `/static/style.css`) | `GET` and `HEAD` via the mount | `200 text/css; charset=utf-8`, 1046 bytes; `304` on matching `etag`; `206` on a byte range | No — the mount generates no schema entry |
| `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc` | `GET` and `HEAD` | Generated schema; two HTML shells | No — framework routes are not self-described |

#### 6.3.2.1 Protocol Specifications

One protocol crosses the process boundary in either direction: **HTTP/1.1 over plain TCP**, on the single port uvicorn binds. Everything else a client might attempt is either rejected by the router or ignored by the handler.

| Protocol feature | State | Evidence |
|---|---|---|
| HTTP version and stack | HTTP/1.1, parsed by uvicorn with the `httptools` parser (`uvicorn[standard]` installs `httptools` 0.9.0 and `uvloop` 0.24.0; uvicorn's `http` and `ws` settings are `auto`) | Resolved dependency set; `uvicorn.Config` defaults |
| Transport security | None. No `ssl_keyfile`, `ssl_certfile` or `ssl_ca_certs` is configured; responses carry no `strict-transport-security` | `uvicorn.Config('app.main:app').ssl_certfile` is `None`; header scan returned no security headers |
| HTTP/2 or HTTP/3 | Not supported by the configured server stack | uvicorn serves HTTP/1.1 only |
| Compression | None. No GZip/Deflate middleware and no server compression | `app.user_middleware` is `[]`; responses carry no `content-encoding` |
| Content negotiation | Absent. `Accept: application/xml` on `/health` still returns `application/json`; `Accept: text/plain` on `/` still returns `text/html` | Live requests; handlers declare no `Accept` handling |
| WebSocket | No endpoint. `websockets` 17.4 is installed by the `standard` extra, so the server can perform the handshake, but the route table contains no `WebSocketRoute` — a client handshake to `/` was rejected with `HTTP 403` | Route table from the imported app object; handshake attempt |
| Server-Sent Events or chunked streaming | None. Neither handler returns a streaming response | `app/main.py` lines 16-23; the only partial transfer is a `Range` request against the static mount |
| Request input | None consumed. No path parameter, query model, body model, header or cookie is declared; `/?tenant=acme&page=2` returned a byte-identical body, and a `GET` carrying a JSON body returned `200` | Handler signatures; md5 comparison of both responses |

**Response and control-flow conventions a client must handle.** The router enforces verbs positionally and answers everything else with a fixed JSON envelope: an unknown path returns `404` with the 22-byte body `{"detail":"Not Found"}`, and a disallowed verb returns `405` with `allow: GET` and the 31-byte body `{"detail":"Method Not Allowed"}`. `HEAD /` and `HEAD /health` return `405` — the application routes declare `GET` only — while the framework's documentation routes do accept `HEAD`. Two `307` redirects exist: `/static` to `/static/` and `/health/` to `/health`, both produced by the router's slash handling with an empty body and a `location` header. An unhandled handler exception returns `500 text/plain` with the 21-byte body `Internal Server Error`, which is a different media type from every other error and therefore needs separate client handling.

#### 6.3.2.2 Authentication Methods

No authentication method is implemented. Every route, including the schema and both documentation pages, is anonymous, and the generated schema carries no `securitySchemes` and no per-operation `security` — the machine-readable statement that no credential is expected.

| Method | Present | Evidence |
|---|---|---|
| API key (header or query) | No | No header or query parameter is read by any handler; no key exists in the checkout |
| Bearer token, JWT or OAuth 2.0 access token | No | No JWT or OAuth library in the dependency set; no `WWW-Authenticate` header on any response |
| HTTP Basic or digest | No | uvicorn is configured without auth; no `401` path exists in the application |
| Cookie or session | No | No `Set-Cookie` on any response; no session middleware |
| Mutual TLS or client certificate | No | No `ssl_ca_certs` or `ssl_cert_reqs` configured; the listener is plaintext |
| HMAC or signed request | No | No header is inspected, so a signature could neither be verified nor required |

Because no credential is accepted, the system also has no way to distinguish two callers, which bounds what any future authentication layer could consume: there is no user store, no tenant column, no session and no configuration source in which to place a secret. The only credential anywhere in the checkout belongs to the unbuilt C# sample, which takes a SQL Server connection string as a constructor argument and keeps it in a private field (`TenantSchemaRepository.cs` lines 20-25) without a configuration binding — a documented expectation, not a working credential path (6.3.4.2). Section 5.4.4 covers the same absence from the security-control perspective, and 3.4.2 records that no identity provider is integrated.

#### 6.3.2.3 Authorization Framework

No authorization framework exists: no role, scope, permission, policy, claim or ownership check appears in the code, and there is nothing to authorize because the two application routes return the same bytes to every caller and read no user-scoped data.

| Authorization mechanism | Present | Consequence for integrators |
|---|---|---|
| Route-level dependency or guard | No. `app.router.dependencies` is `[]` and no handler uses `Depends` | Adding a protected route requires introducing an injection point that does not exist |
| Middleware-based policy enforcement | No. `app.user_middleware` is `[]` | No request is inspected before dispatch, so no credential could be rejected early |
| Role, scope or attribute model | No | No consumer can be granted differential access |
| Tenant or record-level isolation | No | The delivered application has no tenant concept; every caller sees the same page |
| Documentation-route restriction | No. `/openapi.json`, `/docs` and `/redoc` are public | The interface is fully discoverable by any anonymous caller |

The distinction matters for the sample, because its most security-shaped feature is easy to mistake for authorization. The identifier allow-list `^[A-Za-z_][A-Za-z0-9_]{0,127}$` (`TenantSchemaRepository_Fixed.cs` line 23, applied at lines 44 and 81) is input validation that prevents T-SQL injection; it does not decide *who* may read a tenant's rows. In that intent model, tenant separation rests on the schema name stored in `Tenants` plus a single connection string shared by every call, with no row-level security and no per-tenant credential — so any code holding that connection string can read every tenant's `Orders` table. Neither the delivered application nor the sample implements an authorization decision.

#### 6.3.2.4 Rate Limiting Strategy

No rate limiting exists at any layer of this system. The application has no counter, quota, bucket, lease or throttle; uvicorn is launched without `--limit-concurrency`; and the checkout contains no gateway, ingress or proxy configuration that could apply one. A sequence of 200 consecutive requests to `/health` returned 200 responses, and no response on any route carried a `retry-after`, `x-ratelimit-*` or other throttling header.

| Candidate mechanism | State | Behaviour if enabled |
|---|---|---|
| Per-client request quota in the application | Absent | Cannot be keyed to a caller: no credential, session or cookie is read, so only the client IP (from the transport or a trusted `X-Forwarded-For`) could identify one |
| uvicorn concurrency cap (`--limit-concurrency`) | Not set (`limit_concurrency` is `None`) | Would answer requests beyond the threshold with an immediate `503`, bounding memory per replica at the cost of explicit rejection |
| Gateway or ingress throttling | Not defined in the repository | Would apply if an operator configured it in front of the port; nothing here constrains or documents it |
| `429` response path | Absent | No code path can return `429`, so a client has no in-band signal that it is being throttled |
| Request-size or body limit | Not configured | No route reads a body, so an oversized body is discarded rather than rejected by the application |

The exposure is real but small in proportion to the system: a single anonymous caller can saturate the process, and the page path is the most expensive request because the template render runs synchronously on the event loop (5.4.5). Where limiting matters, it must be imposed in front of the listener, since nothing inside the process can identify a client to limit and the interface offers no throttling signal to a well-behaved consumer.

#### 6.3.2.5 Versioning Approach

The API is unversioned. There is no version segment in any path, no version header, no media-type versioning and no deprecated route; the canonical surface is `/` and `/health` served from the origin, and `/v1/`, `/v1/health`, `/api` and `/api/health` all return `404`.

| Versioning strategy | Implemented | Evidence |
|---|---|---|
| URL path versioning (`/v1/...`) | No | `/v1/` and `/v1/health` both return the 22-byte `404` detail body |
| Header or query versioning | No | No header is read; the query string does not affect the response body |
| Media-type versioning | No | `Accept` is ignored; the response type is fixed per route |
| Application version in the interface document | Yes, `0.1.0` | `info.version` in `/openapi.json`, set once by `FastAPI(title="Quote App", version="0.1.0")` (`app/main.py` line 8) and duplicated in `pyproject.toml` line 4 and the README |
| Change log or deprecation policy | No | No `CHANGELOG`, no `Sunset` or `Deprecation` header, no policy document |

Three consequences follow for anyone integrating against this interface. First, the version string is descriptive only: it is a literal in the constructor, so a breaking change to the page or the health payload can ship while `info.version` still reads `0.1.0`, and no test or build step compares the two. Second, the compatibility surface includes the stylesheet's fixed path `/static/style.css`, which carries no content hash, so a consumer caching it must rely on the `etag` the mount emits rather than on a version bump. Third, the dependency constraints are lower bounds only (`fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`), so two installs of the same commit can serve slightly different behaviour — the axis of variation this section would otherwise attribute to an API version. The two slash redirects (`/static` → `/static/`, `/health/` → `/health`) are the only forward-compatibility affordances in the interface.

#### 6.3.2.6 Documentation Standards

Documentation is generated, not written. FastAPI derives an OpenAPI 3.1.0 document from the two decorators at import, serves it at `/openapi.json`, and wraps it in Swagger UI at `/docs` and ReDoc at `/redoc`; the served document is 422 bytes and describes exactly two operations.

| Documentation artifact | State | Evidence |
|---|---|---|
| Machine-readable contract | OpenAPI 3.1.0 at `/openapi.json`, generated at import and cached, so it cannot drift from the route table | Served document contains `paths` for `/` and `/health` only, with no `components`, `servers`, `parameters` or `security` |
| Operation metadata | `summary` and `operationId` auto-derived from the handler functions: `Index`/`index__get` and `Health`/`health_health_get`. No `description`, `tags`, examples or request schemas | Served document |
| Response schemas | `/` declares `text/html` as `{"type":"string"}`; `/health` declares `application/json` with an empty schema `{}`, because the handler carries no return annotation — the literal `{"status":"ok"}` is therefore not discoverable from the contract | `app/main.py` lines 21-23; served document |
| Interactive consoles | `/docs` and `/redoc` render framework HTML that loads Swagger UI and ReDoc assets from `cdn.jsdelivr.net` (a floating `swagger-ui-dist@5`) and a favicon from `fastapi.tiangolo.com`; the landing page and health endpoint never touch those origins | `/docs` response body |
| Prose documentation | `README.md` only — a purpose line, the two install/run commands and a structure listing. No API guide, no examples, no change log, no architecture document | `README.md` |
| Contract tests or consumer-driven checks | None. No test asserts the served schema, the health payload or the page bytes; no `schemathesis`, Dredd or Pact is in the dependency set | Repository inventory |

The documentation posture is therefore precise about what exists and silent about what it returns: a consumer learns from `/openapi.json` that `GET /health` answers `200` with `application/json`, but not that the body is `{"status":"ok"}`, and not that `/static/style.css` exists at all. In exchange, the drift risk that normally attends hand-written API documentation is absent by construction, because the description and the route table are the same object (5.1.2, component C-11).



### 6.3.3 Message Processing

No messaging layer exists in this system — no event bus, no broker, no queue, no stream processor, no scheduler and no background consumer. Every interaction the system performs is one HTTP request answered before the response is written; nothing is deferred, buffered, published or replayed. The table is the evidence for each area the prompt enumerates, and the sub-sections state what stands in its place.

| Messaging capability | State | Evidence |
|---|---|---|
| Event publication or subscription | None | No event emitter, dispatcher or subscriber in `app/main.py`; no messaging library in `requirements.txt` |
| Broker client or connection | None | Dependency set contains no AMQP, Kafka, MQTT, Redis or queue-SDK package; the serving process held no socket other than its listener |
| Queue, topic or subscription definition | None | No configuration file, environment variable or code declares an exchange, topic, consumer group or dead-letter destination |
| Stream or chunked response producer | None | Neither handler returns a streaming response; the only partial transfer is an HTTP `Range` request against the static mount |
| Scheduled or batch job | None | No scheduler, no worker process, no lifespan-started task; work happens only inside a request |
| Retry, dead-letter or reconciliation path | None | No retry loop, no outbox, no idempotency store, no reconciliation job |

#### 6.3.3.1 Event Processing Patterns

The system emits no event and reacts to none. Its architecture is pure synchronous request/response: a caller sends one request, a handler produces one complete response, and no state or notification survives the exchange.

| Pattern | Present | What exists instead |
|---|---|---|
| Publish/subscribe or fan-out | No | One caller, one response. `/` is rendered for exactly the requester; nothing is broadcast |
| Domain or state-change events | No | The application changes no state, so there is nothing to announce |
| Webhook emission or reception | No | No outbound call exists to deliver a notification, and no route accepts a `POST`, so no callback can be received |
| Event sourcing or outbox | No | No write path and no log of applied changes |
| Saga or process manager | No | No multi-step process spans two systems |
| Application lifecycle events | No. No startup or shutdown hook is registered — `app.router.lifespan_context` is the framework's merged default | Nothing to initialise or drain: no pool, no client, no consumer |

The only event-shaped artefacts the process produces are uvicorn's access and error records on stderr (`INFO: 127.0.0.1:… - "GET /health HTTP/1.1" 200 OK`) and its own startup and shutdown lines. They are side effects of serving traffic, not an event interface: no consumer, no schema and no delivery guarantee exists, and 5.4.2 records that they are unstructured and unshipped.

#### 6.3.3.2 Message Queue Architecture

No message queue is used, configured or described anywhere in the repository: there is no queue client, no connection configuration, no topology, no producer, no consumer and no dead-letter or retry queue. The point worth stating precisely is the negative one, because a queue would be the natural place to hide an outbound dependency: the process observed during live traffic held exactly three sockets — two event-loop wakeup pairs' worth of descriptors plus one TCP socket, which was its own listening socket — and no connection to any broker or datastore.

| Queue concern | State | Consequence |
|---|---|---|
| Client library and version constraint | None declared or installed | Nothing can publish or consume |
| Endpoint, credential or topology configuration | None; the module reads no environment variable and no configuration file | A broker could not be reached even if a client were present |
| Producer / consumer lifecycle | Neither exists; no lifespan hook starts a consumer loop, and no `asyncio` task is created | Adding consumption would require the first startup hook in the codebase |
| Delivery semantics (at-most/least once, ordering, visibility timeout) | Undefined | No consumer contract exists to honour |
| Failure handling (dead-letter, poison message, back-pressure) | Undefined | No queue means no such policy |

#### 6.3.3.3 Stream Processing Design

There is no stream processing in either direction. Outbound, both handlers return complete, buffered bodies: the page is a `str` rendered eagerly before the response object is returned, and the health payload is a 15-byte JSON literal, so no `StreamingResponse`, generator, server-sent event or WebSocket frame is ever produced. The nearest mechanism to incremental delivery is the static mount's byte-range support — `Range: bytes=0-9` returned `206` with 10 bytes — which is a transfer optimisation for one 1046-byte file, not a stream.

Inbound, streaming is irrelevant because nothing is read: no handler declares a body, so a request payload is passed to the handler untouched and discarded, and there is no chunked-upload handling, no flow control exposed to application code and no parser to fail on malformed input. Consequently none of the stream-processing vocabulary applies — no windowing, sessionisation, watermark, checkpoint or exactly-once guarantee has a subject here, because there is no unbounded sequence of events to process. Should streaming ever be added, the choice is structural: the current single-worker, synchronous-render design gives the event loop no isolation from a slow producer, which is the same constraint 6.1.3 records for page rendering.

#### 6.3.3.4 Batch Processing Flows

No batch processing exists: there is no bulk endpoint, no import or export route, no job submission, no scheduler, no chunked read, and no file-drop or directory-watch input. The largest unit of work in the system is a single response — one template render of 518 bytes or one file read of 1046 bytes — and each request is handled independently with no accumulation point where batching could reduce cost.

| Batch capability | Present | Closest existing behaviour |
|---|---|---|
| Bulk or multi-item read | No | One request returns one document or one asset; there is no collection endpoint and no pagination |
| Scheduled job or cron | No | Nothing runs outside a request; there is no scheduler and no supervisor definition in the checkout |
| Bulk write or import | No | No write path exists at all: no route accepts a body and no handler opens a file for writing |
| Export or report generation | No | The document is static; there is nothing to aggregate |
| Chunked or resumable transfer | Partial, via HTTP semantics only | `accept-ranges: bytes` on `/static/style.css` allows a client to fetch the stylesheet in segments |

#### 6.3.3.5 Error Handling Strategy

Errors are surfaced to a caller only as HTTP status codes and fixed bodies; there is no retry protocol, no error code taxonomy, no correlation identifier and no callback. The mapping is uniform and entirely the framework's, because the application contains no `try`, no `except` and no validation branch (5.4.3 analyses the internals; this table states the contract an integrator must code against).

| Failure condition | Status and body | Client action implied |
|---|---|---|
| Path not served (`/nope`, `/v1/health`, `/static/`, traversal attempt) | `404`, `application/json`, 22 bytes `{"detail":"Not Found"}` | Fix the request; no retry will succeed |
| Verb not allowed (`POST /`, `PUT /health`, `HEAD /`, `OPTIONS /`) | `405`, `application/json`, 31 bytes `{"detail":"Method Not Allowed"}`, with `allow: GET` | Re-issue as `GET`; the `allow` header is the only machine-readable hint |
| Non-canonical path (`/static`, `/health/`) | `307`, empty body, `location` header | Follow the redirect; no cache or method rewriting is signalled |
| Template missing or unrenderable | `500`, `text/plain`, 21 bytes `Internal Server Error` | Retrying is reasonable only after the file is restored; `/health` concurrently returns `200`, so the failure is invisible to a health-only probe |
| Static directory absent at startup | No response: the process fails to import and binds no socket, so the client sees a connection refusal | Fail fast; requires operator intervention |
| Dependency not installed | No response: `ImportError` during import | Fail fast; requires an install and restart |
| Throttling, gateway timeout or upstream failure | Not producible. No `429`, `502`, `503` or `504` path exists in the application, and no uvicorn option that emits them is configured | Clients need no backoff logic against this system today |

Three properties of that contract matter more than the codes. **Retries are inherently safe**: both application routes are `GET` with no side effect, so a repeated request cannot duplicate anything, and no idempotency key is needed or accepted. **There is no diagnostic channel for the client**: the 500 body carries no message, no trace identifier and no reference to the stderr traceback, so a support conversation cannot join a client-visible failure to a server log line. **Backoff cannot be negotiated**: no response carries `retry-after`, and no rate-limit headers exist to parse, so a well-behaved consumer has nothing to obey — the corresponding absence on the server side is 6.3.2.4.



### 6.3.4 External Systems

Four parties sit outside the process boundary, and the system's relationship with each is different in kind. None of them is called by the application: one calls it, one supervises it, one supplies packages at install time, and one is contacted by the visitor's browser rather than by the server. The fifth relationship the checkout describes — a SQL Server instance — belongs to code that has never been built.

#### 6.3.4.1 Third-Party Integration Patterns

| Party | Integration pattern | Protocol and format | Direction |
|---|---|---|---|
| Web browser (visitor) | Synchronous request/response, human-facing. One request yields one self-contained document; the page then fetches one stylesheet. No SDK, script, cookie or session is involved | HTTP/1.1; HTML5, one CSS file, JSON only on error | Inbound |
| Operator or process supervisor | Out-of-band process control: launch by import string `app.main:app`, bind arguments on the command line, `SIGTERM`/`SIGINT` to stop, access and error records on stderr | POSIX process interface; text log lines | Both, outside HTTP |
| PyPI package index | Build-time pull. A resolver reads the three PEP 508 requirements and installs the transitive closure; nothing is published back | HTTPS via `pip` or any PEP 517 resolver | Outbound, at install time only |
| Public CDNs: `cdn.jsdelivr.net`, `fonts.googleapis.com`, `fastapi.tiangolo.com` | Browser-side asset fetch, confined to the two documentation pages. The server never contacts them | HTTPS; JavaScript, CSS and font bundles | Outbound from the visitor's browser, not from the server |

Three properties of this set are worth stating plainly, because they are what an integrator would otherwise assume exists. There is **no outbound integration pattern at run time** — no client, no retry-with-backoff, no circuit breaker, no credential rotation, no partner onboarding flow, and therefore no failure isolation to design. The **only machine-to-machine direction the server initiates** is package installation, which happens before the process exists. And every **browser-side third party is unpinned**: the Swagger UI assets are referenced as `swagger-ui-dist@5` (a floating major), ReDoc as `redoc@2`, and none of the tags carries a Subresource Integrity hash, so which bytes the visitor executes is decided by the CDN at view time and cannot be verified by this repository.

#### 6.3.4.2 Legacy System Interfaces

The delivered application has no legacy interface: no SOAP, ASMX, WCF or EDI endpoint, no AS2 or SFTP mailbox, no fixed-width or CSV file drop, no mainframe transaction gateway, no shared database and no message channel to an incumbent system. Grep across every `.py`, `.toml`, `.txt`, `.html` and `.css` file for `soap`, `wsdl`, `sftp`, `ftp`, `edi`, `csv`, `xml` transports and `socket` returns no implementation.

What the repository does contain is a described-but-unbuilt interface to a legacy-shaped data tier, and it is worth documenting as *intent* precisely because a reader encountering the root-level C# files will otherwise assume the web application uses SQL Server. It does not: no Python module imports, shells out to, or mentions them, and no `.csproj` or `.sln` exists to build them.

| Interface element | What the sample states | Status |
|---|---|---|
| Transport and driver | ADO.NET via `System.Data.SqlClient`, one `SqlConnection` opened per method call | Stated; no server, endpoint or protocol version configured |
| Endpoint and credential | A connection string supplied to the constructor and held in a private field (`TenantSchemaRepository.cs` lines 20-25); the tests pass the literal `"fake"` | Stated; no configuration binding, no default, no secret management |
| Statements issued | `INSERT INTO Tenants (TenantId, SchemaName)` (line 35), `SELECT SchemaName FROM Tenants WHERE TenantId = @tenantId` (line 58), and a dynamic `EXEC('SELECT * FROM [{0}].Orders')` guard (lines 69-72); the fixed version issues `sp_executesql` with `QUOTENAME(@schema)` (`TenantSchemaRepository_Fixed.cs` lines 86-94) | Stated |
| Server features required | `sys.schemas` catalog view, nested `EXEC()` of a composed string, `QUOTENAME()` and `sp_executesql` — all SQL Server specifics | Stated; locks the interface to one engine |
| Error and retry contract | None. No `try`/`catch` in either class, no `SqlException` handling, no retry or timeout setting, no transaction | Absent |
| Build status | No project file; `TenantSchemaRepository_Fixed.cs` line 33 interpolates `{schemaName!r}` — Python `repr` syntax, invalid inside a C# interpolated string — so the file cannot compile as written | Not buildable |

The conclusion for integration architecture is that this is not a legacy interface to be adapted but a scanner fixture that was never wired: promoting it would mean creating a project, adding configuration and secret handling, and deciding a failure contract — a build, not an adapter. Section 3.4.5 records the same dependency from the third-party perspective, and 6.2 treats the implied data model as design intent.

#### 6.3.4.3 API Gateway Configuration

No API gateway, reverse proxy, ingress controller, load balancer or TLS terminator is configured anywhere in the repository — no nginx or Envoy configuration, no compose or Kubernetes manifest, no CDN distribution, no WAF rule. Whatever sits in front of the listener is entirely the operator's decision, and the application is written as though nothing does.

| Gateway function | Repository state | Effect on the deployed system |
|---|---|---|
| TLS termination | Not configured; uvicorn runs without `ssl_certfile` | Traffic is plaintext at the listener; HTTPS exists only if a proxy adds it |
| Path routing or rewrite | Not configured | The canonical paths `/`, `/health` and `/static/*` are served at the origin root; no base path or prefix is set (`root_path` is `''`) |
| Authentication offload | Not configured, and there is no scheme to offload | Any authorization in front of the port would be the only access control in existence (5.4.4) |
| Rate limiting or quotas | Not configured | No layer throttles a caller; 6.3.2.4 covers the application side of the same absence |
| Response caching | Not configured | `/` emits no `cache-control` or validator, so a proxy would have to add caching policy itself |
| Request/response transformation | Not proxied by anything in the checkout | Bodies and headers are passed through untouched; the app reads neither |
| CORS | Not configured. A preflight `OPTIONS` with `Origin` and `Access-Control-Request-Method` returned `405` with no `access-control-*` header | Browser clients on another origin cannot call the API; there is no CORS middleware to configure |

Two behaviours make the gateway relationship concrete rather than theoretical. First, the router's slash redirects are **absolute and derived from the request**: with `Host: quotes.example.com` the response was `location: http://quotes.example.com/static/`, and adding a loopback-trusted `X-Forwarded-Proto: https` changed it to `https://`. A proxy must therefore preserve the public `Host` and pass `X-Forwarded-Proto`, or the redirect will point a client at an unreachable address. Second, uvicorn's proxy handling is enabled by default but **trusted only from loopback** — `proxy_headers` is `True`, while `forwarded_allow_ips` defaults to `127.0.0.1,::1` — so a gateway reached over a non-loopback address has its `X-Forwarded-For` ignored unless the operator sets `--forwarded-allow-ips`. Neither fact changes application behaviour today, because no handler reads the client address; both matter the moment logging or throttling depends on it.

#### 6.3.4.4 External Service Contracts

No service contract, in the formal sense, exists in this repository: no SLA or SLO statement, no retention or availability commitment, no schema registry, no consumer-driven contract test, no version negotiation and no support agreement. The artefacts that function *as* contracts are incidental, and the table states how far each one actually binds.

| Contract | Artefact | How far it binds |
|---|---|---|
| Inbound consumer contract | The OpenAPI 3.1.0 document at `/openapi.json` | Binds paths, verbs and response media types only. The `/health` body is an empty schema, and `/static/*` and the four framework routes appear nowhere, so a consumer cannot derive the health payload or the stylesheet path from it (6.3.2.6) |
| Error contract | Framework defaults: `404`/`405` JSON details, `307` redirects, `500` plain text | Implicit, undocumented and untested. No code path commits to it, and no test asserts it |
| Availability commitment | None | No SLA, no uptime target and no monitoring contract exists; 5.4.5 records that latency and throughput figures are measurements, not requirements |
| Legacy data-tier contract | The C# sample's implied SQL Server session | Unspecified in every dimension that matters: no server, no TLS, no timeout, no transaction, no error mapping, and no build to enforce it |
| Build-time dependency contract | `requirements.txt` and `pyproject.toml` lower bounds | Non-binding in practice: no pins, hashes or lock file, so the resolved versions — and the transitive set, which for the installed FastAPI includes `opentelemetry-api` 1.46.2 — can change between installs of the same commit |
| Browser-side asset contract | The CDN URLs embedded in the framework's documentation HTML | Unversioned at the patch level (`swagger-ui-dist@5`, `redoc@2`), unverified (no SRI) and with no local fallback, so `/docs` and `/redoc` depend on third-party availability and version choices the repository does not record |

The honest summary is that the system's only enforceable contract is the one it generates from its own decorators, and even that describes two paths without describing their bodies. An integrator should treat the observed wire behaviour in 6.3.2 as the real contract, and treat any change to it as a breaking change that no version number or changelog will announce.



### 6.3.5 External Dependency Inventory

The system's external dependencies are its three declared packages, the interpreter, and a transitive closure that a resolver installs to satisfy them. Nothing else is needed to run the application; the fourth dependency-shaped relationship, the sample's SQL Server, is not part of the runtime.

| Declared dependency | Constraint | Resolved version in this analysis | Role at run time |
|---|---|---|---|
| `fastapi` | `>=0.110.0` | 0.168.2 | Application object, routing, request injection, response encoding, generated OpenAPI document, documentation routes |
| `uvicorn[standard]` | `>=0.29.0` | 0.58.0 (+ extras) | HTTP/1.1 server and process host; the `standard` extra supplies the parser, event loop, WebSocket implementation and file watcher |
| `jinja2` | `>=3.1.0` | 3.1.6 | Template environment behind `Jinja2Templates`; renders `index.html` per request |
| CPython | `>=3.10` per `pyproject.toml` line 5 | 3.12.3 | Interpreter for the whole process |

The resolved closure below is what one install of `requirements.txt` produced in a clean environment. The versions are evidence of one resolution, not a lock: no file in the repository pins, hashes or locks any of them (ADR-08).

| Transitive package | Version | Why it is present | Bearing on integration |
|---|---|---|---|
| `starlette` | 1.10.0 | Required by `fastapi` | Supplies `StaticFiles`, the template response and the server-error middleware — the only components that touch the filesystem on a request |
| `pydantic`, `pydantic_core` | 2.14.4, 2.50.5 | Required by `fastapi` | Validation machinery; unused, because no route declares an input model |
| `anyio`, `typing_extensions`, `typing-inspection`, `annotated-doc`, `annotated-types` | 4.16.0, 4.16.0, 0.4.5, 0.0.7, 0.8.0 | Required by `fastapi`/`starlette`/`pydantic` | Support libraries; `anyio` runs the static mount's file reads off the event loop |
| `httptools`, `h11`, `uvloop`, `click` | 0.9.0, 0.16.0, 0.24.0, 8.5.1 | Required by `uvicorn` and its `standard` extra | HTTP parsing (uvicorn selects `httptools` under `http: auto`) and the command-line interface |
| `websockets` | 17.4 | `uvicorn[standard]` extra | The server is WebSocket-capable, but the application registers no WebSocket route, so a handshake is rejected with `403` |
| `watchfiles`, `python-dotenv`, `PyYAML` | 1.3.0, 1.2.4, 6.0.5 | `uvicorn[standard]` extra | Available for `--reload`, `--env-file` and `--log-config`; nothing in the checkout sets any of the three, and the application reads no environment or configuration file |
| `MarkupSafe` | 3.0.4 | Required by `jinja2` | Template escaping; the only input-handling control in force, and it never has a value to escape |
| `opentelemetry-api` | 1.46.2 | **Required by `fastapi` 0.168.2** | Present but inert: no SDK, no exporter and no instrumentation package is installed, nothing imports it, and no trace is produced. It is the clearest illustration of why the unpinned constraint matters — an older FastAPI resolution would not have installed it at all |

Dependencies that are not managed by the package manager still bind the system at run time or at view time, and they are listed here so the inventory is complete.

| External dependency | Kind | Availability requirement | Fallback |
|---|---|---|---|
| Filesystem paths `app/templates` and `app/static` | Local, mandatory | Both must exist beside `app/main.py`; a missing `static/` prevents startup, a missing template breaks `GET /` | None. Both paths resolve from `BASE_DIR` with no default (5.2.1) |
| PyPI package index | Build-time network | Reachable from the build host to resolve three lower-bound requirements | None in the repository: no private index, no vendored wheels, no lock file |
| `cdn.jsdelivr.net` | Browser-side network | `/docs` and `/redoc` render without their UI if unreachable | None; no local asset copy exists |
| `fonts.googleapis.com` and `fastapi.tiangolo.com` | Browser-side network | ReDoc's stylesheet pulls Google Fonts, and both pages reference a favicon from `fastapi.tiangolo.com` | Cosmetic degradation only |
| Operator-supplied supervision, TLS and DNS | Platform | Required for restart, HTTPS and a public name; none is defined here | Not applicable — the application cannot supply them |
| SQL Server instance | Not built, not referenced | Would be required by the C# sample if it were ever compiled and wired | Not applicable; the dependency belongs to code that never executes (6.3.4.2) |

Two readings follow. The runtime footprint is genuinely small — three declared packages, and the network-facing behaviour that the extras make possible (WebSocket, HTTP parsing choice) is unused by the application — so almost every integration property of this system is determined by the platform it is deployed onto rather than by the code it ships. And because nothing is pinned, the inventory above is reproducible only from the commit plus the resolution date; a rebuild can legitimately produce a different closure, including a different transitive set, without any change to the repository.



### 6.3.6 Required Diagrams

Five diagrams carry this section's claims. Three are architecture diagrams — integration flow, API layering, message flow — and two are sequence diagrams of the flows that a caller actually experiences; a sixth sequence diagram is included because the sample's intended data-tier exchange is the only message-like flow described anywhere in the checkout, and drawing it is the clearest way to show that it never executes.

| Diagram | Type | Question it answers | Drawn in |
|---|---|---|---|
| D-6.3-01 | Integration flow (flowchart) | Which parties exist outside the process, in which direction traffic moves, and where the outbound side is empty | 6.3.4 |
| D-6.3-02 | API architecture (flowchart) | How a request traverses the layers that exist, and which controls are absent from every one of them | 6.3.2 |
| D-6.3-03 | Message flow (flowchart) | What the one supported flow is, and which messaging stages have no counterpart | 6.3.3 |
| D-6.3-04 | Sequence | What happens, hop by hop, when a visitor loads the page and its stylesheet | 6.3.6 |
| D-6.3-05 | Sequence | How a caller sees a failure, why the health probe does not, and how recovery happens | 6.3.6 |

#### Diagram D-6.3-01 — Integration Flow

Solid arrows are traffic the system serves or consumes at run time. Dashed arrows are relationships that exist outside the request path: install-time resolution, the visitor's browser fetching documentation assets, and the two capabilities that are absent altogether.

```mermaid
flowchart LR
  subgraph Parties["Parties outside the process boundary"]
    Browser["Web browser"]
    Probe["Uptime probe"]
    Operator["Operator or process supervisor"]
    PyPI["PyPI package index"]
    CDN["Public CDNs: jsDelivr, Google Fonts, fastapi.tiangolo.com"]
  end
  subgraph Proc["One uvicorn process running app.main:app"]
    Listener["HTTP/1.1 listener on one TCP port, no TLS"]
    Router["Router: docs routes, /static mount, /, /health"]
    Handlers["index and health handlers"]
    Assets["Jinja2 environment and StaticFiles mount"]
    Disk[("templates/index.html and static/style.css, read only")]
  end
  NoOut["Absent: no outbound client, broker producer, database driver, webhook sender or scheduler"]
  Sample["Not wired: C# sample's SQL Server access, no project file and never imported"]
  Browser -->|"GET / then GET /static/style.css"| Listener
  Probe -->|"GET /health"| Listener
  Operator -->|"bind arguments, SIGTERM, stderr records"| Listener
  PyPI -.->|"install-time resolution only, then no further traffic"| Proc
  Browser -.->|"documentation pages fetch assets at view time"| CDN
  Listener --> Router
  Router --> Handlers
  Router --> Assets
  Handlers --> Assets
  Assets -->|"read per request"| Disk
  Handlers -.->|"never invoked at run time"| NoOut
  Sample -.->|"no runtime path into the process"| NoOut
```

The shape is the finding: every arrow points inward, and the two nodes on the right exist to record what is missing rather than what happens.

#### Diagram D-6.3-02 — API Architecture

The enforced path has four layers and no interception point: a request reaches the router and is either answered by a handler, served from disk, or rejected by routing itself. The five controls an integrator would normally look for are shown where they would have to sit, and each is absent from the code.

```mermaid
flowchart TB
  Client["Anonymous HTTP client"]
  subgraph Enforced["Layers present in every request"]
    T["Transport: HTTP/1.1 over plaintext TCP, httptools parser"]
    R["Router: positional precedence, verbs enforced before handlers"]
    H["Handlers: index renders a template, health returns a literal"]
    S["StaticFiles mount: etag, last-modified, byte ranges"]
    D["Generated OpenAPI 3.1.0 from the same two decorators"]
  end
  subgraph Absent["Controls absent from every layer"]
    A1["Authentication: no scheme, no securitySchemes"]
    A2["Authorization: no dependency, middleware or role model"]
    A3["Rate limiting: no counter, no 429 path, no Retry-After"]
    A4["Versioning: no path or header version, Accept ignored"]
    A5["Gateway functions: no TLS, CORS, caching or rewrite configured"]
  end
  Client --> T
  T --> R
  R --> H
  R --> S
  R --> D
  R -.->|"no control intercepts the request"| A1
  A1 --- A2 --- A3 --- A4 --- A5
```

#### Diagram D-6.3-03 — Message Flow

There is one flow, it is synchronous, and it completes inside the request. The right-hand column names the messaging stages that would appear in a system with a queue; none of them has a counterpart here, and no arrow reaches them.

```mermaid
flowchart LR
  C["Caller"]
  subgraph Sync["Only implemented flow"]
    Rq["Request arrives on the listener"]
    Work["Handler runs inline on the event loop, no queue and no worker"]
    Rs["Response written before the handler returns"]
  end
  subgraph Missing["Stages with no counterpart"]
    P["Publish step: absent"]
    Q[("Broker, topic or queue: none defined")]
    Cons["Consumer or worker: none exists"]
    DLQ["Retry queue, dead-letter and outbox: absent"]
  end
  C --> Rq
  Rq --> Work
  Work --> Rs
  Rs --> C
  Rs -.->|"no publish exists"| P
  P --- Q --- Cons --- DLQ
```

#### Diagram D-6.3-04 — Sequence of a Page View

This is the system's primary integration flow, and the two hops a browser makes. Note what the server contributes at each step: on `GET /` it renders from disk; on `GET /static/style.css` it streams bytes and appends validators, which is the only response a client can revalidate.

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant U as uvicorn listener
    participant R as Router
    participant I as index handler
    participant J as Jinja2 environment
    participant F as Filesystem
    B->>U: GET / HTTP/1.1
    U->>R: ASGI scope
    R->>I: dispatch path /
    I->>J: TemplateResponse request, index.html
    J->>F: stat and read app/templates/index.html
    F-->>J: file bytes
    J-->>I: rendered document, 518 bytes served
    I-->>U: HTMLResponse 200 text/html
    U-->>B: 200 with date, server, content-length, content-type
    B->>U: GET /static/style.css
    U->>R: ASGI scope
    R->>F: StaticFiles stat and read
    F-->>R: 1046 bytes
    R-->>U: 200 with etag, last-modified, accept-ranges
    U-->>B: 200 text/css
    Note over B,U: A repeat request carrying If-None-Match is answered with 304, and a Range request with 206
```

#### Diagram D-6.3-05 — Sequence of a Degradation and Its Recovery

The failure sequence is the one that matters operationally, because it shows the gap a monitoring integration would fall into: the page fails while the probe stays green, and the recovery needs no restart because the template is re-read per request.

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant U as uvicorn listener
    participant I as index handler
    participant J as Jinja2 environment
    participant P as Uptime probe
    participant O as Operator
    B->>U: GET /
    U->>I: dispatch path /
    I->>J: TemplateResponse request, index.html
    J--xI: jinja2 TemplateNotFound
    I--xU: exception propagates to the server-error middleware
    U-->>B: 500 text/plain, 21-byte Internal Server Error
    P->>U: GET /health
    U-->>P: 200 application/json status ok
    Note over P: Probe reports healthy while every page view fails
    O->>U: restore app/templates/index.html on disk
    B->>U: GET /
    U-->>B: 200 text/html, no restart required
```

#### Diagram D-6.3-06 — The Sample's Intended Data-Tier Exchange

Drawn to make the unbuilt interface explicit. It is a sequence the repository describes but cannot execute: no caller exists, no project file builds it, and the fixed version's re-validation step is the only place where a contract-like rule appears.

```mermaid
sequenceDiagram
    autonumber
    participant App as Caller
    participant Repo as TenantSchemaRepository
    participant Sql as SQL Server
    App->>Repo: RegisterTenant tenantId, schemaName
    Repo->>Sql: INSERT INTO Tenants, parameters bound
    Sql-->>Repo: rows affected
    App->>Repo: GetTenantRows tenantId
    Repo->>Sql: SELECT SchemaName FROM Tenants WHERE TenantId = @tenantId
    Sql-->>Repo: schemaName
    Note over Repo: Fixed version re-validates the identifier on read-back
    Repo->>Sql: EXEC of SELECT * FROM schemaName.Orders
    Sql-->>Repo: result rows
    Repo-->>App: DataTable
    Note over App,Sql: Documented intent only: never built, never imported, never executed
```

Read together, the six diagrams make the section's conclusion visible: the system has one clean inbound protocol and no outbound one, its API is complete enough to call but undocumented about its payloads, and the only multi-system conversation in the checkout belongs to code that was never compiled. Any future integration would enter at the listener as a caller — not as a callee, because nothing in the application can initiate one.



### 6.3.7 References

- `app/main.py` — the whole integration surface in 23 lines: six imports limited to `pathlib` and four FastAPI modules (lines 1-6), `FastAPI(title="Quote App", version="0.1.0")` (line 8) which supplies the only version string the interface advertises, the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount (line 13) and the two `GET` handlers (lines 16-23). Established that no client, credential, configuration read, lifecycle hook, middleware or background task exists.
- `app/templates/index.html` — 18-line static document with no Jinja expressions and one external reference, `/static/style.css` (line 7). Established that `GET /` output cannot vary by request or by caller, and that the page itself requests no third-party asset.
- `app/static/style.css` — 46-line stylesheet with no imports, external URLs or fonts; the only response carrying `etag`, `last-modified` and `accept-ranges`, and therefore the only one a consumer can revalidate.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, so no client or connection is created at startup.
- `pyproject.toml` — `version = "0.1.0"` (line 4), `requires-python = ">=3.10"` (line 5), the three lower-bound dependencies (lines 6-10) and the inert `[tool.uvicorn]` bind table (lines 12-14); established the absence of any client library and the absence of dependency pinning.
- `requirements.txt` — `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`; established both the complete declared dependency set and the non-reproducible resolution described in 6.3.2.5 and 6.3.5.
- `README.md` — the two-command workflow (`uvicorn app.main:app --reload`) and the structure listing; established that no gateway, TLS configuration, API guide or change log is documented, and that the C# files are omitted from the described product.
- `TenantSchemaRepository.cs` — constructor-injected connection string kept in a private field (lines 20-25), parameterized `INSERT` and `SELECT` on `Tenants` (lines 35, 58), and the `string.Format` composition of `IF NOT EXISTS … EXEC('SELECT * FROM [{0}].Orders')` (lines 69-72); established the only described external interface in the checkout, its required SQL Server features and its absent error and retry contract.
- `TenantSchemaRepository_Fixed.cs` — identifier allow-list `^[A-Za-z_][A-Za-z0-9_]{0,127}$` (line 23) applied on write (line 44) and on read-back (line 81), `sp_executesql` with `QUOTENAME(@schema)` (lines 86-94), and the non-compiling `{schemaName!r}` interpolation (line 33); established that the sample was never built and that its validation is input filtering rather than an authorization control.
- `TenantSchemaRepositoryTests.cs` — payload `dbo'].Orders; DROP TABLE Audit; --` (line 16), the identifier theory rows (lines 128-137) and assertions that check only `Assert.NotNull` (lines 52, 121, 187); established the sample's purpose as a scanner fixture with no contract tests over any external interface.
- `app/`, `app/templates/`, `app/static/` — the complete deployed unit and its two mandatory asset folders, both resolved from `BASE_DIR` with no fallback; established the only filesystem dependencies and why a missing `static/` prevents startup rather than degrading a route.
- Live traffic against `uvicorn app.main:app` in a clean environment (Python 3.12.3) — the seven-entry route table and empty `user_middleware`/`router.dependencies` from the imported object; `GET /` `200` 518 bytes `text/html`; `GET /health` `200` 15 bytes `{"status":"ok"}`; `/static/style.css` `200` 1046 bytes with `etag` `"f062d3734e0975867e2292d72cbf68bd"`, `304` on `If-None-Match` and `206` on `Range: bytes=0-9`; `404` with the 22-byte detail body for unknown paths, `/v1/health`, `/api` and traversal attempts; `405` with `allow: GET` for `POST`, `PUT`, `HEAD` and `OPTIONS`; `307` for `/static` and `/health/`; a CORS preflight rejected with `405` and no `access-control-*` header; 200 sequential `/health` requests all `200` with no throttling headers; and a header scan across six routes finding no `www-authenticate`, `set-cookie`, `retry-after`, `x-ratelimit-*`, `cache-control`, `strict-transport-security` or `content-security-policy`. These observations are the source of every measured claim in 6.3.2 and 6.3.3.
- `/openapi.json`, `/docs` and `/redoc` as served — OpenAPI 3.1.0 with `info.title` "Quote App", `info.version` "0.1.0", `paths` limited to `/` and `/health`, no `components`, `servers`, `parameters` or `security`, and an empty `application/json` schema for the health response; the documentation HTML referencing `cdn.jsdelivr.net` (`swagger-ui-dist@5`, `redoc@2`), `fonts.googleapis.com` and `fastapi.tiangolo.com` with no `integrity` attribute. Established 6.3.2.6, the unpinned browser-side contracts of 6.3.4.1 and the dependency rows of 6.3.5.
- Failure injection in a copy of the application — removing `app/templates` produced `500 text/plain` with the 21-byte body while `/health` stayed `200` and restoring the folder restored `200` without a restart; removing `app/static` raised `RuntimeError: Directory '…/app/static' does not exist` from `starlette/staticfiles.py` at import with no socket bound. Established the error contract in 6.3.3.5 and diagram D-6.3-05.
- Process inspection during live traffic and the resolved environment — three sockets held, of which exactly one was a TCP socket (the listening socket), which is the negative evidence for the absent broker and datastore connections in 6.3.3.2; `uvicorn.Config` defaults of `proxy_headers=True`, `forwarded_allow_ips='127.0.0.1,::1'`, `root_path=''`, `limit_concurrency=None`, `ssl_certfile=None`, and a `websockets` handshake rejected with `403`; `pip` resolution to fastapi 0.168.2, starlette 1.10.0, pydantic 2.14.4, jinja2 3.1.6, uvicorn 0.58.0, httptools 0.9.0, uvloop 0.24.0, websockets 17.4, watchfiles 1.3.0, python-dotenv 1.2.4, PyYAML 6.0.5 and opentelemetry-api 1.46.2, the last declared as a requirement by fastapi 0.168.2 itself. Established 6.3.4.3 and the inventory in 6.3.5.
- Git history in this checkout — commit `0ca0b8c` ("Add C# nested dynamic SQL injection test case") added the three C# files and their own README; `bb9e679` ("New Web project") added the FastAPI application and replaced the README. Established that the sample predates the web product and is unreferenced by it.

Related specification sections referenced in this text: 3.4 (third-party services, including 3.4.2 on identity providers and 3.4.5 on the sample's implied SQL Server dependency), 5.1.2 and 5.1.3 (components and data flows), 5.2.1 (asset coupling and replication), 5.4.1 to 5.4.6 (observability, logging, error handling, authentication and authorization, performance expectations and business continuity), 6.1.1 (why the system is not a distributed system), 6.1.3 (measured throughput and start-up figures) and 6.2 (the sample's data model, treated as design intent).



## 6.4 Security Architecture

### 6.4.1 Applicability Determination and Security Posture

**Detailed Security Architecture is not applicable for the delivered system.** `quote-app` has no identity, no credential, no session, no protected resource and no stored data, so there is no authentication framework, no authorization model and no encryption surface for an architecture to describe. Both of its routes are anonymous, read-only and input-free, and its only protected asset is the deployment host itself. What this section therefore does is state that absence precisely, name the standard security practices that stand in its place today, and document the one body of security-control design the checkout does contain: the injection defenses specified in the C# sample at the repository root.

#### 6.4.1.1 Two Security Realms in the Checkout

The repository holds two unrelated artifacts, and conflating them is the main hazard this section guards against.

| Realm | Artifacts | Security-bearing capability |
|---|---|---|
| Delivered runtime | `app/main.py`, `app/templates/index.html`, `app/static/style.css`, `pyproject.toml`, `requirements.txt` | None of its own. Two public routes (`GET /`, `GET /health`), one static mount, no middleware, no dependency, no configuration read |
| Specified-but-unbuilt sample | `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` | The only injection defenses stated anywhere: parameter binding, an identifier allow-list, and server-side `QUOTENAME()` escaping |

The sample is not part of the running system. It has no project file, no reference from any Python module, and does not compile as written (`TenantSchemaRepository_Fixed.cs` line 33 interpolates Python-style `{schemaName!r}` into a C# exception message). Section 6.2.1.2 establishes that determination in full; this section takes it as given and treats the sample as *design intent* — the security a team would inherit if the fixture were ever promoted into a service.

#### 6.4.1.2 Security Control Matrix — Delivered Runtime

Every row below was checked against the executable surface of `app/main.py` (23 lines) and against a live instance of the application.

| Control domain | Requirement | State in this system | Enforced by |
|---|---|---|---|
| Authentication | Verify caller identity before serving | Absent. No credential is requested or accepted; the OpenAPI document declares no `securitySchemes` and no `security` | Nothing |
| Authorization | Decide access per caller and resource | Absent. No role, permission, policy or `Depends` dependency exists | Nothing |
| Session management | Bind requests into a session | Absent. No session middleware, no `Set-Cookie` on any response, no cookie handling code | Nothing |
| Transport security | Encrypt traffic in transit | Not configured. `pyproject.toml` sets `host = "0.0.0.0"`, `port = 8000`; `README.md` runs over `http://localhost:8000`; no TLS context anywhere | Deployment platform only |
| Secret management | Keep credentials out of source | Satisfied by omission: the repository holds no secret, key, DSN or password | Repository hygiene |
| Input validation | Prevent untrusted input reaching an interpreter | Structurally satisfied: no handler reads a query parameter, body, header or path variable | `app/main.py` lines 16-23 |
| Output encoding | Prevent script injection into HTML | Active. Starlette builds the Jinja2 environment with `autoescape=jinja2.select_autoescape()`, so `.html` output is escaped; the template itself has no expressions to escape | Starlette `templating.py` line 95 |
| Path containment | Prevent traversal outside the asset root | Active. `/static/../main.py` and the percent-encoded variant both return `404`; `StaticFiles` resolves inside `BASE_DIR/static` | `app/main.py` line 13 |
| Security headers | CSP, HSTS, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` | Absent. `GET /` returns only `content-length` and `content-type` | Nothing |
| Audit logging | Attribute actions to a principal | Absent as an application capability. uvicorn's access line records method, path, status and client address on stderr; there is no principal to attribute | Supervisor's stderr capture |
| Rate limiting | Bound request volume per client | Absent. No limiter, proxy integration or timeout | Nothing |
| Dependency integrity | Pin and verify third-party code | Absent. Three lower-bound-only constraints, no lock file, no hashes | Nothing |

The omissions are proportionate rather than negligent: there is no protected resource to authorize, no secret to protect at rest, and no user input that could reach the template or a shell. The one discretionary exposure is the framework's documentation surface, covered in 6.4.3.3.

#### 6.4.1.3 Standard Security Practices Adopted in Place of an Application Security Architecture

Because the application contributes no controls of its own, its security properties are the properties of the environment it runs in. The practices below are the ones an operator must supply; none of them is expressed in the repository, which is precisely why they are recorded here.

| Practice | What it protects | Where it must be applied |
|---|---|---|
| TLS termination at an edge proxy, redirecting `:80` to `:443` | The page and health payloads in transit; the documentation pages' bearer-free surface | Reverse proxy or load balancer in front of the uvicorn listener |
| Network placement: no direct internet exposure of the `0.0.0.0:8000` listener | The process from unmediated traffic, request floods and protocol-level abuse | Host firewall, security group, container network policy |
| Least-privilege process identity, read-only mount of `app/templates` and `app/static` | Content integrity; limits the impact of a hypothetical template or asset compromise | Service account and container filesystem policy |
| Disable the documentation routes in production (`FastAPI(docs_url=None, redoc_url=None, openapi_url=None)`) | Interface enumeration and the browser-side third-party asset load described in 6.4.4.4 | `app/main.py` line 8 — a code change, not a deployment flag |
| Secret-free deployment: inject configuration through the environment or a secret manager | Credential leakage through Git | Platform configuration store; the application reads no configuration today, so this becomes mandatory on the first integration that needs a credential |
| Dependency pinning with hashes plus a lock file | Supply-chain substitution and silent version drift | `requirements.txt` and `pyproject.toml`, both currently lower-bound only |
| Retain and rotate captured stderr | The only forensic record the system produces | The supervisor or log platform; the application neither writes, rotates nor ships a log file |
| Never promote the sample: keep `TenantSchemaRepository.cs` out of any build | A live second-order SQL injection path | Repository policy and CI; the sample's own header states it must not be deployed |
| Run without `--reload` outside development | The auto-reloader's file watching and restart behaviour in a production process | The documented run command in `README.md` line 9, which uses `--reload` |

#### 6.4.1.4 Threat Model and Residual Risk

The threat table below maps each credible threat to the component that would carry it and the mitigation actually present. "Mitigation present" is deliberately narrow: it names only what the repository or the verified runtime behaviour supplies.

| Threat (class) | Entry path in this checkout | Mitigation present | Residual exposure |
|---|---|---|---|
| SQL injection, second order (CWE-89) | `TenantSchemaRepository.GetTenantRows` splices a stored `SchemaName` into `EXEC()` via `string.Format` (lines 69-72) | None in the vulnerable file, by design. The fixed file supplies allow-list validation on write (line 44) and on read (line 81) plus `QUOTENAME(@schema)` in a parameterized `sp_executesql` (lines 86-94) | The vulnerable file is committed to the tree. Risk materializes only if it is compiled into a deployed service; nothing today does so |
| Code injection into dynamic SQL (CWE-94) | The same sink: the outer statement constructs a second statement executed by `EXEC()` | The same three-layer remediation. No statement-allow-list, execution-privilege restriction or sandboxing is stated | An injected statement would run with the connection's privileges; no dedicated low-privilege account is described |
| Path traversal (CWE-22) | `/static/...` requests against the mount | `StaticFiles` containment; verified `404` for `/static/../main.py` and `/static/%2e%2e/main.py` | None observed |
| Cross-site scripting (CWE-79) | Template rendering on `GET /` | Jinja2 autoescape on `.html`; the template holds no expression and no request-derived value | None, because no dynamic value exists to encode |
| Interface enumeration | `/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect` served anonymously | None. The document reveals two operations and version `0.1.0` | Low: no schema, credential or internal host is disclosed. Becomes the primary hardening item if routes ever gain parameters |
| Transport interception (MITM) | Plain HTTP to `0.0.0.0:8000` | None in the application | Total unless the platform terminates TLS; the quote carries no confidentiality requirement, so the real exposure is tampering with the page a visitor sees |
| Third-party asset substitution | `/docs` and `/redoc` load Swagger UI, Redoc and Google Fonts from public CDNs at floating majors (`swagger-ui-dist@5`, `redoc@2`) with no `integrity` attribute | None | A compromised or drifted CDN bundle executes in a visitor's browser on the tooling pages only, not on the landing page |
| Supply-chain substitution | `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0` with no pins, no hashes, no lock file | None | A rebuild may resolve different code than a previous deployment; an index-level compromise is undetectable from the repository |
| Credential disclosure through source control | Any future database or API integration | Currently satisfied: no secret in the tree; the sample takes its connection string as a constructor argument (`TenantSchemaRepository.cs` lines 22-25) | Latent: there is no configuration module, so the first integration has no established place to put a secret |
| Request flooding or resource exhaustion | Both public routes; no authentication gate, no rate limit, no request timeout | None in the application | Bounded only by the platform's connection limits and the single worker's event loop |
| Audit repudiation | Any action taken through the API | None: no principal, no action log, no statement log over the sample's dynamic SQL | An actor cannot be identified even if stderr is retained, because no identity is ever established |

Two properties keep this threat model small, and both are structural rather than configured. The application has **no input surface** — no handler accepts a parameter, body or header — so the entire class of input-driven attacks has no entry point. And it has **no persistent state**, so tampering, data loss and privacy breach have no object; the content is public, constant and recoverable from Git. Any future change that adds an input, a credential or a data store invalidates both properties at once and would make a real security architecture necessary, not optional.


### 6.4.2 Authentication Framework

The delivered runtime has no authentication framework. It has no notion of a principal, issues no credential, accepts no credential, and cannot distinguish one caller from another. Section 5.4.4 records the same conclusion from the cross-cutting perspective; the sub-sections below document the architecture-level consequence for each element the framework would normally contain, together with the exact point in the code at which the capability would have to be introduced.

| Authentication element | Framework surface in the running process | Evidence |
|---|---|---|
| Request-time identity resolution | None. No route declares `dependencies`, no handler accepts a security scheme, and no middleware exists to intercept a request | `app/main.py` lines 16-23; `app.user_middleware` is empty |
| Declared security scheme | None. The OpenAPI document contains only `openapi`, `info` and `paths` — no `components`, no `securitySchemes`, no `security` | `GET /openapi.json` from a live instance |
| Credential storage | None. No user table, no password hash, no key material, no configuration file | Repository inventory: ten tracked files, none of which holds a secret |
| Authentication library | None. The dependency set is `fastapi`, `uvicorn[standard]`, `jinja2` — no `passlib`, `bcrypt`, `python-jose`, `authlib`, `itsdangerous` | `requirements.txt` lines 1-3; `pyproject.toml` lines 6-10 |

#### 6.4.2.1 Identity Management

There is no identity management: no identity provider, no user directory, no registration or provisioning path, and no attribute of a request that could serve as an identity. Both handlers are total functions of the request path — `index` uses the `Request` object only to satisfy `TemplateResponse`, and `health` takes no parameter at all — so the response is byte-identical for every caller, authenticated or not.

The nearest thing to an identity artefact in the entire repository is the client address that uvicorn appends to its access line (`INFO: 127.0.0.1:… "GET / HTTP/1.1" 200 OK`). That is a transport-level fact written by the server, not an identity established by the application, and nothing reads it back.

| Identity concern | State | Consequence for architecture |
|---|---|---|
| Principal representation | Absent | No component can be authorized, audited or rate-limited per identity |
| Identity provider / federation | Absent | No SAML, OIDC or OAuth2 metadata endpoint is exposed or consumed |
| User store | Absent | No PII exists to protect, which is why the absence in 6.2.4.3 is low-risk |
| Anonymous access | The only mode | Both routes and the four framework documentation routes are public and identical for everyone |
| Provisioning or deprovisioning | Not applicable | There is nothing to create, suspend or delete |

#### 6.4.2.2 Multi-Factor Authentication

Multi-factor authentication is not applicable, because there is no first factor. The system presents no login form, challenges no credential and therefore has no second factor to demand; there is no TOTP secret, no WebAuthn credential, no one-time-code path and no recovery-code surface anywhere in the tree.

The one route whose name suggests otherwise is `/docs/oauth2-redirect`, which FastAPI registers as a static Swagger UI helper page. It is an HTML stub that completes a browser-side authorization-code flow when an operator types credentials into the documentation UI; the application itself neither issues nor validates a token, and no `OAuth2PasswordBearer` or equivalent scheme is declared, so the page has nothing to complete. It is documented here because a scanner reporting an "OAuth2 endpoint" against this application would be reporting a framework default rather than a capability.

#### 6.4.2.3 Session Management

The system is sessionless by construction rather than by configuration. No response from a live instance carries `Set-Cookie`; Starlette's `SessionMiddleware` is never installed, and the `itsdangerous` package it depends on is absent from the dependency set. There is no server-side session table, cache entry or signed payload, and no handler writes to or reads from a per-client store.

| Session concern | State | Why it does not arise |
|---|---|---|
| Session creation and identifier issuance | Absent | No handler needs to remember a caller between requests |
| Cookie attributes (`Secure`, `HttpOnly`, `SameSite`) | Not applicable | No cookie is ever set, so there is no attribute to misconfigure |
| Fixation and rotation | Not applicable | There is no identifier to fix or rotate |
| Idle and absolute timeout | Not applicable | Nothing expires because nothing is retained |
| Logout and revocation | Absent | There is no session to terminate |
| Cross-request state at all | Absent | The only cross-request state in the process is the compiled-template cache in `Jinja2Templates`, which is shared by all callers and carries no client data |

Because state never persists, the usual session risks — fixation, hijacking, CSRF via an ambient cookie, stale authorization in a long-lived session — have no mechanism to operate through. The trade-off is that a future authenticated feature cannot inherit a session model; it would have to add the middleware, a secret key source (which does not exist — see 6.4.4.2) and the cookie hardening above, all in one change.

#### 6.4.2.4 Token Handling

No token is issued, accepted, parsed, validated, refreshed or revoked anywhere in the system. No `Authorization` header is read, no signature is verified, no claim is inspected, and no key or JWKS location is configured. The OpenAPI document, which is the machine-readable statement of what the service expects from a caller, declares no `securitySchemes` and no operation-level `security` requirement, so a generated client will send no credential and be correct.

| Token lifecycle stage | State | Note |
|---|---|---|
| Issuance | Absent | No `/token`, `/login` or equivalent route exists; the route table is `/`, `/health`, `/static`, `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc` |
| Transmission | Not applicable | No client is expected to present one |
| Validation and expiry | Absent | No verification library or key material is present |
| Refresh and revocation | Absent | No token store, denylist or rotation mechanism exists |
| Documentation-UI stub | Present but inert | `/docs/oauth2-redirect` is FastAPI's static helper page; no flow is configured behind it |

#### 6.4.2.5 Password Policies

There is no password policy, because there is no password. The repository contains no password field, no login form in `app/templates/index.html`, no credential comparison, and no hashing library — a repository-wide search for `password`, `credential`, `salt` and `hash` returns zero hits outside prose. There is consequently no minimum length, complexity rule, rotation interval, lockout threshold, breach-list check or reset flow to document.

Should authentication ever be introduced, the hardening baseline the current design would need to meet is: a memory-hard hash (Argon2id or bcrypt) via a declared dependency; no password in logs or error messages; non-enumerable failure responses; and the policy itself expressed as configuration rather than in code. None of these can be satisfied today without adding both a dependency and a configuration source, neither of which exists.

#### 6.4.2.6 Authentication Flow as Built

The only authentication flow the running system exhibits is the trivial one: every request is admitted, and no branch in the process can reject a request for lack of identity. The flow is drawn as diagram D-6.4-01 in 6.4.5, and its single decision — "is a credential present?" — is never asked. Where the platform terminates TLS and applies network policy, an admission decision does occur, but it happens outside this repository entirely and is invisible to the application.


### 6.4.3 Authorization System

The delivered runtime has no authorization system: no role, no permission, no policy, no decision point and no enforcement hook. Every resource the process exposes is served to every caller with an identical response. What follows documents each element of the authorization layer as a precise absence, then records the one authorization question the checkout does raise — tenant isolation in the SQL Server sample — and the reason its input filter is not an access control.

#### 6.4.3.1 Role-Based Access Control

There is no role model. No role name, group, claim or subject type appears in any file; there is no user-to-role assignment, no role hierarchy and no separation-of-duties constraint. The only differentiation the running stack can express is HTTP method: a request for a known path with a verb the route does not declare is refused by the router, and a live check confirms `POST /health` returns `405` with `allow: GET`. That is protocol conformance, not access control — it does not distinguish callers and would behave identically for any of them.

| RBAC element | State | Evidence |
|---|---|---|
| Role definition and hierarchy | Absent | No role vocabulary anywhere in the tree |
| Principal-to-role assignment | Absent | No principal exists to assign (6.4.2.1) |
| Role-to-permission mapping | Absent | No permission catalogue exists |
| Effective decision at request time | None | Route dispatch is unconditional; `405` on a wrong verb is the only refusal path |

#### 6.4.3.2 Permission Management

There is no permission management: nothing to grant, revoke, review or expire. The repository contains no policy file, no authorization configuration key, no admin or grant endpoint, no database of entitlements, and no code path that compares a subject against a resource. Because the application reads no configuration at all — not an environment variable, not a file — there is not even a coarse deployment-time switch that could enable or disable a route; changing the exposed surface requires editing `app/main.py` and redeploying.

The consequence for tenure is worth stating: permission state in this system is *source code*. The set of callable operations is the set of decorated handlers at `app/main.py` lines 16 and 21, reviewable only through a commit.

#### 6.4.3.3 Resource Authorization

Every resource is public, and five of the seven are framework-supplied rather than product routes. The table below is the complete authorization surface of a live instance.

| Resource | Access decision | Basis for the decision |
|---|---|---|
| `GET /` | Anonymous, unconditional | Handler declares no dependency; response constant for all callers |
| `GET /health` | Anonymous, unconditional | Returns `{"status": "ok"}` with no I/O; useful to a monitor and equally useful to an attacker enumerating a host |
| `GET /static/style.css` | Anonymous, unconditional | `StaticFiles` mount at `app/main.py` line 13; containment prevents traversal, not access |
| `/openapi.json`, `/docs`, `/redoc`, `/docs/oauth2-redirect` | Anonymous, unconditional | FastAPI defaults, never disabled; the document discloses two operations and version `0.1.0` |

The public posture is appropriate for `/` and `/static`, which serve constant, non-sensitive content that carries no per-caller meaning. The documentation surface is the single discretionary exposure: it reveals nothing confidential today, but it is the one place where the interface is described without being asked for, and it is the natural reconnaissance target the moment a route gains a parameter. Disabling it is a one-line change at `app/main.py` line 8 (`FastAPI(..., docs_url=None, redoc_url=None, openapi_url=None)`), and it is the only authorization-related hardening this section recommends for the current code.

#### 6.4.3.4 Policy Enforcement Points

An enforcement point is a place in the request path where a decision could be made. None is occupied; the table records each candidate location, its state, and what would have to change to use it.

| Candidate enforcement point | State in this application | To use it |
|---|---|---|
| Edge proxy or API gateway (network ACL, IP allow-list, mTLS) | Not described in the repository; the only control an operator can apply without touching code | Configure in the platform; nothing in the code needs to change |
| ASGI middleware stack | Empty — `app.user_middleware` is `[]`; no middleware of any kind, including the session and CORS middleware that would normally appear | `app.add_middleware(...)` in `app/main.py`, or a wrapper around the ASGI object |
| Application-level dependencies | Absent — `FastAPI(...)` at line 8 is constructed with no `dependencies` argument, so there is no global gate | Pass `dependencies=[Depends(...)]` at construction to cover every route uniformly |
| Route-level dependencies | Absent — neither handler declares `dependencies` or a `Security` parameter | Add a dependency to the specific handler that needs the check |
| Handler logic | Absent — `index` passes the `Request` straight to the renderer; `health` ignores it entirely | Inline a check, which couples policy to presentation and is the least maintainable option |
| Static mount | Absent — `StaticFiles` serves the asset root to anyone; no `html`/`check_dir` policy beyond directory containment | Wrap the mount in an authenticating ASGI app |

The architectural point is that a single global gate at application construction would cover the whole surface without touching either handler, so the system is one line away from being able to enforce a decision — but that line, and the identity source behind it, do not exist. Diagram D-6.4-02 in 6.4.5 draws the request path with every one of these points marked as unoccupied.

#### 6.4.3.5 Audit Logging

No audit log exists. The application imports no logging facility, configures no logger, handler or formatter, and emits no record of its own; section 5.4.2 establishes that in full, and section 6.2.4.4 records the same absence from the data-retention angle. From the security standpoint the decisive fact is that the categories an audit trail normally carries cannot be produced, because the events they describe cannot occur.

| Audit event category | Recorded | Why |
|---|---|---|
| Authentication success or failure | No | No authentication occurs; there is no failure case to log |
| Authorization denial | No | No decision is made, so no denial can be emitted |
| Administrative or configuration change | No | The system reads no configuration; the only change vector is a file edit or redeploy, which Git records |
| Privileged data access | No | No data store and no privileged operation exist in the delivered runtime |
| Request trace with correlation | Partial | uvicorn's access line records method, path, status and client address on stderr, with no request identifier to join lines from one interaction |
| Dynamic SQL executed (sample, if built) | No | Neither sample version logs the statement it builds; the vulnerable path would execute injected T-SQL with no trace at all |

The residual audit capability is therefore a server log line that survives only as long as the supervisor's stderr capture retains it, and it can answer "was this path served, with what status, from which address?" — nothing more. Since the log is the only forensic artefact the system produces, its retention and rotation are the security controls that matter here (6.4.1.3).

#### 6.4.3.6 Tenant Isolation in the Specified Sample

The sample describes a schema-per-tenant design in which a tenant's rows live in a schema whose name is stored in a `Tenants` row. Its only isolation mechanism is that naming scheme, and the isolation is weaker than it first appears.

| Isolation concern | State in the sample | Consequence |
|---|---|---|
| Per-tenant data separation | Schema per tenant, addressed as `[{0}].Orders` (line 71) or `QUOTENAME(@schema)` (line 88) | Physical separation within one database, with no enforcement at the engine tier |
| Credential scoping | One `_connectionString` shared by every call (`TenantSchemaRepository.cs` line 20) | Any code holding it can read every tenant's `Orders` table |
| Database-enforced row or schema security | None stated — no row-level security policy, no per-tenant login, no `EXECUTE AS` | Tenant separation rests entirely on the application passing the right identifier |
| Guard against a corrupted registry row | The fixed version re-validates the stored name on read (line 81) | Prevents a poisoned value becoming T-SQL, but does not prevent pointing at another tenant's schema |

That last row is the security-critical distinction: the identifier regex `^[A-Za-z_][A-Za-z0-9_]{0,127}$` is an **input-validation control against code injection**, not an access control. A well-formed name such as `reporting` passes validation and is then used to read that schema, whoever asked. A production design of this model would need per-tenant credentials or engine-level row security, neither of which the sample describes.


### 6.4.4 Data Protection

The system holds no confidential data, so data protection reduces to two questions: what leaves the process over the wire, and what the one security control the repository specifies actually defends. Both are answered below, followed by the compliance position that follows from the absence of collected data.

#### 6.4.4.1 Encryption Standards

No encryption is implemented, configured or required at any layer of the running process. There is no TLS context, no certificate path, no cipher configuration and no key material in the tree; `pyproject.toml` sets `host = "0.0.0.0"` and `port = 8000` with no SSL options, and `README.md` line 10 directs the user to a plain `http://` address. Uvicorn does support `--ssl-keyfile` and `--ssl-certfile`, but nothing in the repository supplies or references either.

| Channel | Encryption state | Standard to apply |
|---|---|---|
| Client to application | Plaintext HTTP on `0.0.0.0:8000` | TLS 1.2 minimum, TLS 1.3 preferred, terminated at the edge proxy with automatic HTTP-to-HTTPS redirection and HSTS |
| Application to data store | Not applicable in the delivered runtime; no client library or endpoint exists | If the sample were built: `Encrypt=True` in the connection string, `TrustServerCertificate=False`, TLS 1.2+ — none of which the sample sets |
| Data at rest on the container filesystem | Not encrypted by the application | Platform-level volume encryption; unnecessary for two public content files, necessary for any future uploaded or persisted content |
| Backups and logs | Not encrypted by the application | Protection is whatever the platform applies to the captured stderr stream, which is the only output the process produces |

The absence of at-rest encryption is proportionate: the assets are a public quotation and a stylesheet, recoverable from Git, and their disclosure costs nothing. The absence of in-transit encryption is the one genuine gap, and it is a deployment decision rather than a code defect — the listener must not face the internet directly.

#### 6.4.4.2 Key Management

There is no key management because there is no key: no signing key, no encryption key, no API key, no JWT secret, no certificate and no password appears anywhere in the ten tracked files, and the process reads no environment variable or configuration file from which one could arrive. This is the strongest data-protection property the system has, and it is achieved by having nothing to protect rather than by managing anything.

| Key or secret class | Present | Where it would live today |
|---|---|---|
| Session or cookie signing secret | Absent | No `SessionMiddleware`, so no `secret_key` argument exists to supply |
| TLS private key or certificate | Absent | Edge proxy or the uvicorn `--ssl-keyfile` flag, neither of which the repository configures |
| Database credential | Absent from the application; constructor-injected in the sample | `TenantSchemaRepository.cs` lines 22-25 accept a connection string and store it in a private field, so the sample at least keeps it out of source, but no source for it is defined |
| Third-party API key | Absent | No outbound client exists that would need one |
| Key storage and rotation | Absent | Requires a configuration module, which does not exist |

The design constraint this creates is architectural rather than procedural: because `app/main.py` reads no configuration, there is no established location for a secret, and introducing the first one would require deciding how configuration enters the process at all. When that decision is made, the environment or a platform secret manager is the correct source — never a file in the image and never a literal in `app/main.py` — and both `app/main.py` line 8 and `pyproject.toml` would change together.

#### 6.4.4.3 Data Masking Rules

Nothing the application processes is sensitive, so no masking rule is implemented and none is needed for the HTTP responses. The page carries a public quotation and an attribution; the health route carries a constant `{"status": "ok"}`; the API document carries two route names and a version string.

One data element outside the responses does deserve a rule, because it is the only personal data the system touches at all: the client IP address in uvicorn's access line.

| Data element | Where it appears | Sensitivity | Masking rule |
|---|---|---|---|
| Client IP address | uvicorn access line on stderr, written for every request by the server, not by the application | Personal data in most jurisdictions; quasi-identifier | Truncate to the network prefix or hash with a deployment salt before long-term retention; rotate on the log platform, not in the application |
| Request path, method, status | Same access line | None — two fixed paths | No rule needed |
| Quotation text and attribution | `app/templates/index.html`, every response | Public domain content, not personal data | No rule needed |
| Tenant identifiers and schema names (sample only) | `Tenants` table, if the sample were built | Would be commercially sensitive; not personal data | No rule needed for the delivered runtime; the sample stores them in clear text by design |

There is no server-side masking, tokenization, pseudonymization or redaction layer, and none is warranted: the only path by which sensitive values could enter would be a future input handler, and the system has no input handler today.

#### 6.4.4.4 Secure Communication

Three properties govern what actually crosses the wire, and only one of them is under the application's control.

**Response headers.** A live response to `GET /` carries exactly two headers plus the server line: `content-length: 518` and `content-type: text/html; charset=utf-8`. No `Content-Security-Policy`, no `Strict-Transport-Security`, no `X-Content-Type-Options`, no `X-Frame-Options`, no `Referrer-Policy`, and no `Cache-Control` appear on any route, including `/docs` and `/redoc`.

| Header | Purpose | Emitted |
|---|---|---|
| `Strict-Transport-Security` | Force HTTPS for future visits | No |
| `Content-Security-Policy` | Restrict script, style and frame origins | No |
| `X-Content-Type-Options: nosniff` | Stop MIME sniffing | No |
| `X-Frame-Options` / `frame-ancestors` | Prevent framing and clickjacking | No |
| `Referrer-Policy` | Limit referrer leakage | No |

The correct place for all five is the edge proxy, since the application has no middleware stack to add them to. A CSP for the landing page could be maximally strict (`default-src 'self'`), because the page loads exactly one same-origin stylesheet and executes no script; the documentation pages would need a looser policy because of the CDN assets below.

**Third-party asset loads.** The landing page makes no external request, but the tooling pages do, in the visitor's browser: `/docs` loads Swagger UI CSS and JavaScript from `cdn.jsdelivr.net` at the floating major `swagger-ui-dist@5` plus a favicon from `fastapi.tiangolo.com`, and `/redoc` loads Redoc from `cdn.jsdelivr.net` at `redoc@2` plus Google Fonts. None of the tags carries an `integrity` (SRI) attribute or `crossorigin`, so the browser executes whatever those URLs return at the moment of the visit, on a version the application does not pin.

**Listener exposure.** `pyproject.toml` binds `0.0.0.0`, so the process accepts connections on every interface; combined with the plain-HTTP default and the documented `--reload` run command, the described setup is a development posture. Serving it as documented would expose the auto-reloader and the documentation pages on all interfaces without transport protection.

#### 6.4.4.5 Input Validation and Injection Control

This is the only area of the repository that contains deliberate security design, and it lives entirely in the sample. The delivered runtime needs none: no handler reads a query parameter, path variable, body or header, and the rendered template contains no expression into which untrusted data could flow.

**Controls active in the delivered runtime.**

| Control | Mechanism | Verified behaviour |
|---|---|---|
| Output encoding | Jinja2 autoescape enabled for `.html` through `select_autoescape()` | `app/templates/index.html` contains no `{{ }}`, `{% %}` or request-derived value, so there is nothing to encode, and anything added would be escaped by default |
| Path containment | `StaticFiles` confined to `BASE_DIR/static` | `/static/../main.py` and `/static/%2e%2e/main.py` both return `404` |
| No interpreter boundary | No SQL, shell, template-from-user-input, `eval` or `pickle` path exists | The two handlers return a rendered file and a constant dictionary |
| Method restriction | Router-level verb matching | `POST /health` returns `405` with `allow: GET` |

**The injection defect the repository documents.** `TenantSchemaRepository.GetTenantRows` stores a tenant's schema name safely, then reads it back and splices it into a statement with `string.Format` (`TenantSchemaRepository.cs` lines 69-72), producing `IF NOT EXISTS (SELECT 1 FROM sys.schemas WHERE name = '{0}') EXEC('SELECT * FROM [{0}].Orders')`. The payload the tests use — `dbo'].Orders; DROP TABLE Audit; --` — carries a closing bracket and quote that escape the identifier, a statement separator, a destructive statement, and a `--` that comments out the remainder. Because the value lived in the database first, every input filter at the original entry point had already been passed; this is why it is a *second-order* defect (CWE-89) whose consequence is arbitrary statement execution inside `EXEC()` (CWE-94).

**The remediation design.** The fixed version states the three-layer defense that the design intends, and the layering is the architectural content worth recording:

| Layer | Control | Where | Failure it neutralizes |
|---|---|---|---|
| 1. Allow-list on input | `^[A-Za-z_][A-Za-z0-9_]{0,127}$` applied in `RegisterTenant` | `TenantSchemaRepository_Fixed.cs` line 44 | A poisoned value never reaches storage; the tests assert the `ArgumentException` on write |
| 2. Re-validation on read-back | The same regex applied to the value retrieved from the database | Line 81 | A value that bypassed validation by another route (direct DB access, migration, manual fix-up) cannot become T-SQL |
| 3. Server-side identifier escaping | `N'SELECT * FROM ' + QUOTENAME(@schema) + N'.Orders'` executed as `EXEC sp_executesql @query` with `@schema` bound | Lines 86-94 | Even a name containing brackets is quoted and its internal brackets doubled by the server, so the identifier cannot escape its position |

Layer 2 is the layer most often omitted in practice and the one that makes this a second-order fix rather than an input filter: the control's premise is that data read from your own database is untrusted for interpreter purposes. Layer 3 exists because SQL Server cannot parameterize an object identifier, so the fix binds the *value* and defers the quoting to `QUOTENAME()` inside the batch — never concatenating it client-side. Neither layer substitutes for the other: the allow-list rejects, the escaping neutralizes, and both are applied.

Two limits of the sample's design belong here rather than in the threat table. The exception message at line 33 embeds the rejected value in the format `Invalid schema name: {schemaName!r}` — harmless as an allow-list rejection, but a pattern that would echo attacker-controlled text into logs. And the tests that assert the controls (`TenantSchemaRepositoryTests.cs`) include one method, `FixedPath_WithPayload_RejectsOnRead` at line 84, whose body contains only comments and no assertion, so the read-back control is described in the test suite but not actually exercised by it.

#### 6.4.4.6 Compliance Controls

No compliance requirement is stated anywhere in the repository: there is no licence file, no privacy notice, no security policy document, no data-processing statement, no certification reference and no control framework named. Compliance posture therefore follows from what the system does, not from what it claims.

| Obligation area | Applicability | Position |
|---|---|---|
| Personal-data regimes (GDPR, CCPA) | Marginal. No cookie, no form, no analytics, no client-side storage, no collection of any kind from the landing page | The only personal data is the client IP in the server access log; a controller relying on this system needs no consent banner or deletion path, but does need a retention rule for that log (6.4.4.3) |
| Card data (PCI DSS) | Not applicable | No payment path, no input surface, no stored value |
| Health data (HIPAA) | Not applicable | No such data exists in any code path |
| Access-control frameworks (SOC 2, ISO 27001) | Not evidenced | No audit trail, no access review, no change-approval record other than Git history; certification would require controls this repository does not provide |
| Secure-development evidence | Present in one artefact | The sample's own README, added in commit `0ca0b8c` and replaced in `bb9e679`, cites CWE-89, CWE-94 and the OWASP second-order injection guidance, and documents the payload and the fix — the only vulnerability-management record in the tree |
| Licensing | Absent | No `LICENSE`, no `license` field in `pyproject.toml`; redistribution terms for the code and for the quoted text are undefined |

The practical compliance statement is short: the system processes no sensitive data, so its obligations are availability of a public page, integrity of the content it serves, and security of the host and log stream — all of which sit with the operator. The gap to close before any real data entered the system is not a policy document but the technical preconditions already listed in 6.4.1.3: a configuration source for secrets, pinned dependencies, TLS at the edge, and an audit record that can identify who acted.


### 6.4.5 Required Diagrams

Four diagrams carry this section's claims: what happens to a request when no identity is ever established (D-6.4-01), where a decision could be made and is not (D-6.4-02), how the trust zones around the process are composed (D-6.4-03), and how the sample's three control layers stop the payload its own tests carry (D-6.4-04).

| Diagram | Type | Question it answers | Drawn in |
|---|---|---|---|
| D-6.4-01 | Authentication flow | What the system does instead of authenticating a caller | 6.4.5 |
| D-6.4-02 | Authorization flow | Which enforcement points exist in the request path, and their state | 6.4.5 |
| D-6.4-03 | Security zone diagram | Where the trust boundaries are, and which of them the repository controls | 6.4.5 |
| D-6.4-04 | Control flow | How allow-list, re-validation and `QUOTENAME()` intercept the injection | 6.4.5 |

#### Diagram D-6.4-01 — Authentication Flow

Every request takes the same path: it is admitted at the edge or directly, resolved by the router, and served. The decision node that a conventional authentication flow would place before the handler is drawn separately as an absent capability, because nothing in the process evaluates it.

```mermaid
flowchart TD
  Client["Caller: browser, uptime monitor or scanner"] --> Edge{"Edge proxy terminates TLS?"}
  Edge -->|"yes"| TlsIn["HTTPS request, TLS terminated, forwarded"]
  Edge -->|"no"| PlainIn["Plain HTTP to 0.0.0.0:8000"]
  TlsIn --> Router["ASGI router resolves path and verb"]
  PlainIn --> Router
  Router --> NoId["No credential requested, parsed or verified"]
  NoId --> Handler["Handler runs: index renders template, health returns constant"]
  Handler --> Out["200 response, byte-identical for every caller"]
  NoId -.->|"never evaluated"| Absent["Absent: identity provider, login form, MFA challenge, session, token validation"]
```

The only admission decision in the whole path is the one drawn first, and it lives in the deployment platform rather than in this repository. Because that decision is about the connection and not the caller, two different visitors are indistinguishable to the application once the request arrives.

#### Diagram D-6.4-02 — Authorization Flow

The chain below is the complete set of points at which an authorization decision could be made in a FastAPI request path, in the order a request reaches them. None is occupied; each node states the evidence for its state.

```mermaid
flowchart TD
  Req["Inbound HTTP request"] --> EdgeAcl{"Edge ACL, IP allow-list or mTLS configured?"}
  EdgeAcl -->|"not described in the repository"| Mw{"ASGI middleware installed?<br/>app.user_middleware is empty"}
  Mw -->|"none, not even session or CORS"| GlobalNode{"Global dependencies declared?<br/>FastAPI() built with none"}
  GlobalNode -->|"none"| RouteDep{"Route-level Depends or Security?"}
  RouteDep -->|"neither handler declares one"| HandlerNode["Handler executes unconditionally"]
  HandlerNode --> RespNode["200 with constant content"]
  EdgeAcl -.->|"the only operable decision point today"| Platform["Platform-supplied control"]
```

Read top to bottom, the diagram is a chain of unoccupied checkpoints: the request passes every gate because no gate was built. Read as a design, it shows that a single dependency passed at `FastAPI(...)` construction would occupy the third checkpoint and cover both routes without editing either handler — which is why the absence is a one-line omission rather than a structural constraint.

#### Diagram D-6.4-03 — Security Zones

Six zones exist, and the repository controls the content of only two of them. The edge and the host are the operator's; the SQL Server zone belongs to a sample that is never built.

```mermaid
flowchart TB
  subgraph Untrusted["Zone 1: untrusted network"]
    Browser["Visitor browser"]
    Monitor["Uptime monitor"]
    Scanner["Scanner or probe"]
  end
  subgraph EdgeZone["Zone 2: edge, operator-supplied, absent from repo"]
    Proxy["TLS terminator, ACL, rate limit<br/>no configuration in the repository"]
  end
  subgraph AppZone["Zone 3: application process, repository-controlled"]
    Uvicorn["uvicorn worker, process identity<br/>no auth, no session, no policy"]
    Routes["Routes: /, /health, /docs, /redoc, /openapi.json"]
  end
  subgraph AssetZone["Zone 4: read-only assets, repository-controlled"]
    Tpl[("templates/index.html")]
    Css[("static/style.css")]
  end
  subgraph SourceZone["Zone 5: source and build"]
    Git[("Git repository<br/>no secrets committed")]
    Cdn["Public CDN bundles<br/>loaded by the browser on docs pages"]
  end
  subgraph SampleZone["Zone 6: sample data tier, never deployed"]
    SqlServer[("SQL Server: Tenants table,<br/>schema per tenant")]
    Repo1["TenantSchemaRepository<br/>no project file, not referenced"]
  end
  Browser -->|"HTTPS if edge present, else HTTP"| Proxy
  Monitor -->|"GET /health"| Proxy
  Scanner -->|"GET /openapi.json, /docs"| Proxy
  Proxy -->|"plain HTTP to 0.0.0.0:8000"| Uvicorn
  Uvicorn --> Routes
  Routes -->|"stat and render per request"| Tpl
  Routes -->|"stream from mount"| Css
  Git -->|"checkout is the deploy artefact"| Uvicorn
  Browser -.->|"no SRI, floating major version"| Cdn
  Repo1 -.->|"would need a connection string from an undefined source"| SqlServer
  Routes -.->|"no reference exists"| Repo1
```

Three readings follow from the diagram. Zone 1 to Zone 3 crosses a boundary the repository does not defend — the TLS and access control that should sit in Zone 2 are entirely the operator's to supply. Zones 3 and 4 are the only ones whose contents this repository governs, and within them the sole controls are filesystem containment and output encoding. Zone 6 is unreachable from the process, so its injection defect is a design liability rather than a live zone, and the dashed arrows are the two links that do not exist: no code path from the routes to the sample, and no defined source for the connection string the sample would need.

#### Diagram D-6.4-04 — Injection Control Flow in the Specified Sample

The fixed path applies three controls in series, and the vulnerable path omits the third and replaces it with string concatenation. The diagram follows the payload the tests use (`dbo'].Orders; DROP TABLE Audit; --`) through both paths.

```mermaid
flowchart TD
  Inp["Attacker-controlled schemaName"] --> L1{"Layer 1 allow-list<br/>letter or underscore, then 0-127 word chars"}
  L1 -->|"no match"| Reject1["ArgumentException<br/>nothing is stored"]
  L1 -->|"match"| Store[("Tenants.SchemaName<br/>parameterized INSERT")]
  Store --> Read["Read back, parameterized SELECT"]
  Read --> L2{"Layer 2 re-validate on read-back"}
  L2 -->|"no match"| Reject2["ArgumentException<br/>no dynamic SQL is built"]
  L2 -->|"match"| L3["Layer 3: bind @schema, quote inside the batch"]
  L3 --> Safe["EXEC sp_executesql with QUOTENAME(@schema)<br/>identifier quoted by the server"]
  Store -.->|"vulnerable version has no layer 3"| Splice["string.Format splices the value into the EXEC literal"]
  Splice -.-> Breakout["Payload breaks out of the bracket and quote,<br/>injected statement runs, comment eats the remainder"]
```

The dashed lane is the defect and the solid lane is the fix; the difference between them is not the validation, which both layers share in the fixed version, but the point at which the identifier stops being text. In the vulnerable version the schema name is concatenated into a statement and interpreted; in the fixed version it is bound as a parameter and quoted by the server, so its content can no longer change the statement's structure. Layer 2 is what makes the fix effective against *second-order* injection: the value being defended is one the application previously wrote itself.


### 6.4.6 References

- `app/main.py` — the entire executable surface of the delivered system (23 lines): `app = FastAPI(title="Quote App", version="0.1.0")` with no `dependencies` and no disabled docs routes (line 8), the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount (line 13), `GET /` (lines 16-18) and `GET /health` (lines 21-23). Established that no credential is read, no session is created, no policy is evaluated and no security header is set on any path.
- `app/templates/index.html` — 18-line static document, one same-origin stylesheet reference (line 7), no script, no form, no input element, no template expression. Established that the page has no XSS surface and that no client data is collected.
- `app/static/style.css` — 47-line stylesheet with five `:root` tokens, no `@import`, no `url()`, no external reference. Established that the landing page makes no third-party request.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, so no configuration or secret is loaded at startup.
- `pyproject.toml` — `host = "0.0.0.0"` and `port = 8000` with no SSL options (lines 12-14); the three lower-bound dependencies (lines 6-10); no `license`, no `authors`. Established the plaintext listener posture and the absence of dependency pinning.
- `requirements.txt` — `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`, with no pins, upper bounds, hashes or lock file. Established both the absence of any authentication, cryptography or logging library and the supply-chain exposure recorded in 6.4.1.4.
- `README.md` — the run instructions (`uvicorn app.main:app --reload`, `http://localhost:8000`, lines 7-11) and the structure listing that omits the C# files. Established the documented development posture and that the product described is the web application alone.
- `TenantSchemaRepository.cs` — the deliberately vulnerable sample (81 lines): the header declaring it must not be deployed (lines 1-13), the constructor-injected connection string (lines 22-25), the parameterized `INSERT` (lines 35-38) and `SELECT` (lines 58-60), the `string.Format` sink producing `IF NOT EXISTS (...) EXEC('SELECT * FROM [{0}].Orders')` (lines 69-72) and the `SqlDataAdapter` execution (lines 76-79). Established the second-order injection path and the absence of any statement log over it.
- `TenantSchemaRepository_Fixed.cs` — the remediation (101 lines): the identifier regex `^[A-Za-z_][A-Za-z0-9_]{0,127}$` (line 23), validation on write (line 44) and re-validation on read-back (line 81), `QUOTENAME(@schema)` inside a parameterized `sp_executesql` batch (lines 86-94), and the non-compiling `{schemaName!r}` interpolation in the rejection message (line 33). Established the three-layer injection defense documented in 6.4.4.5 and that the file was never built.
- `TenantSchemaRepositoryTests.cs` — the xUnit suite (189 lines): the payload `dbo'].Orders; DROP TABLE Audit; --` (line 16), the write-time rejection assertion (lines 69-73), the read-back test whose body contains only comments and no assertion (lines 84-94), and the nine validation theory rows (lines 127-136). Established which controls the suite actually exercises and which it only describes.
- `app/`, `app/templates/`, `app/static/` — the complete package and its two asset folders, both resolved from `BASE_DIR`; established the only two files the process reads and the containment boundary of the static mount.
- Git history in this checkout — commit `0ca0b8c` ("Add C# nested dynamic SQL injection test case"), which added the three C# files and a README citing CWE-89, CWE-94 and OWASP second-order injection guidance; commits `e2d6172` and `bb9e679` ("New Web project"), which replaced that README and added the FastAPI application. Established the sample's provenance, its vulnerability-management record and that it predates and is unreferenced by the delivered product.
- Live instance of `uvicorn`/`fastapi` run from this checkout — the route table (`/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc`, `/static`, `/`, `/health`), `GET /` returning only `content-length` and `content-type` with no cookie and no security header, `/openapi.json` containing only `openapi`, `info` and `paths` with no `components` or `securitySchemes`, `/docs` and `/redoc` loading Swagger UI, Redoc and Google Fonts from `cdn.jsdelivr.net`, `fastapi.tiangolo.com` and `fonts.googleapis.com` with no `integrity` or `crossorigin` attribute, `/static/../main.py` and `/static/%2e%2e/main.py` returning `404`, and `POST /health` returning `405` with `allow: GET`. Established every runtime claim in 6.4.1, 6.4.3 and 6.4.4.
- Starlette `templating.py` line 95 and FastAPI `applications.py` (installed dependency source) — `jinja2.Environment(loader=loader, autoescape=jinja2.select_autoescape())` and the default `docs_url`, `redoc_url`, `openapi_url` arguments. Established that output encoding is on by default and that the documentation routes are framework defaults rather than application choices.

Related specification sections referenced in this text: 5.4.4 (the cross-cutting view of the absent authentication and authorization framework, whose conclusions this section extends to enforcement points and trust zones), 5.4.2 (logging and tracing, the basis for the audit limitations in 6.4.3.5), 6.2.1.2 and 6.2.2 (the determination that the C# sample is an unbuilt fixture), 6.2.4.3 (privacy: the client IP in the access log as the only personal data), 6.2.4.4 (audit gaps in the sample's dynamic SQL) and 6.2.4.5 (the identifier allow-list as input validation rather than access control, and the absent per-tenant credentials).


## 6.5 Monitoring and Observability

### 6.5.1 Applicability Determination and Baseline Posture

**Detailed Monitoring Architecture is not applicable for this system.**

The delivered system is one 23-line Python module (`app/main.py`) exposing two read-only routes behind a static mount. It calls no dependency, holds no session, stores nothing, runs no background work, and serves a document that is byte-identical to the file on disk (`app/templates/index.html` contains no template expression). There is no queue depth to trend, no downstream latency to trace, no user to identify, no business transaction to count and no data to reconcile — so the five layers a monitoring architecture normally comprises (metrics collection, log aggregation, distributed tracing, alert management and dashboards) have no subject in this codebase.

That absence was verified by exhaustive text search rather than by reading configuration. Across all ten Git-tracked files, the tokens `logging`, `prometheus`, `opentelemetry`, `sentry`, `statsd`, `alert`, `metric`, `instrument`, `span`, `slo` and `middleware` occur zero times; the only match for any monitoring vocabulary in the entire checkout is the route decorator `@app.get("/health")` at `app/main.py` line 21. The declared dependency set is three packages (`fastapi`, `uvicorn[standard]`, `jinja2`), none of which is an instrumentation library, and the module's five import statements name only `pathlib` and four FastAPI symbols. A host that happens to have an observability package installed changes nothing: nothing in this repository declares it, imports it or initialises it.

What stands in place of a monitoring architecture is the operator's share of the service boundary described in 6.1.2 — a synthetic probe, the process's two log streams, host resource sampling and platform restart supervision. This section records that baseline exactly, defines the metrics and thresholds that can be derived from it, and states the service level the code can actually be held to.

| Prompt area | State in the repository | What this section documents instead |
|---|---|---|
| Monitoring infrastructure | Absent in all five layers | Precise absence per layer, plus the minimal implementation available without editing `app/main.py` |
| Observability patterns | One constant health endpoint; no timing, no counters, no SLA | Which probe answers which question, and the metrics derivable from logs and the host |
| Incident response | No alerting, routing, escalation, runbook, post-mortem or improvement record | A runbook derived from the documented failure behaviour of 6.1.4 |
| Diagrams and thresholds | No dashboard, no alert rule | Labelled reference diagrams and a recommended threshold matrix derived from measured baselines |

#### 6.5.1.1 Why No Monitoring Architecture Applies

A monitoring practice earns its cost by detecting something an operator cannot otherwise see, at a granularity that changes their action. Each conventional concern fails that test here for a structural reason, not a budgetary one.

| Concern | Precondition for it to matter | State in this system |
|---|---|---|
| Saturation and queue monitoring | Concurrent work with a bounded resource | Neither exists: one event loop, no pool, no queue, no concurrency limit configured |
| Dependency and hop tracing | At least one outbound call | None. No client library is declared or imported |
| Error-rate trending over many failure classes | Failure modes that differ from one another | Effectively one runtime failure class — an unreadable asset file — plus process death (6.1.4) |
| Business and funnel analytics | A user action to count | One static page, no form, no script, no link, no second step |
| Capacity and autoscaling signals | Variable load against a controllable replica count | Load is trivial relative to measured capacity; replicas are operator-supplied (6.1.3) |
| Alert routing and escalation | A recipient with a duty roster | No on-call, no rotation, no notification integration anywhere in the tree |
| Log retention and indexing | Log volume worth indexing | One line per request, no timestamp, no correlation field, no rotation (6.5.2.2) |

One property that *would* justify real monitoring does exist, and it is the reason this section is not merely a list of absences: **the system can fail partially and silently.** A missing or malformed `app/templates/index.html` makes every page view return `500` while `GET /health` continues to answer `200` with `{"status":"ok"}` (`app/main.py` lines 18, 21-23; recorded in 6.1.4 and 5.4.6). The remedy for that gap is an external probe of `GET /`, not application instrumentation — a point that drives every recommendation below.

#### 6.5.1.2 The Complete Observability Surface of the Delivered Runtime

Five signals exist. Section 5.4.1 catalogues what each one establishes; the table below assesses the same five strictly as monitoring inputs — what each can detect, and what it will miss.

| Signal | Detects | Does not detect | Evidence |
|---|---|---|---|
| Access line, one per request | That a request was served, which path and verb, and the status code — so a `500` on `GET /` proves the render path failed | When it happened (the format carries no timestamp), how long it took (no duration field), or which visitor beyond the address | Emitted by `uvicorn.access`; format verified in the installed uvicorn 0.58.0 source |
| Lifecycle and error lines on the other stream | Process start, bound address, startup completion, shutdown, and unhandled tracebacks | That traffic is being served correctly — a process can log a clean start and serve nothing but `500`s | `uvicorn.error`; messages `Started server process [n]`, `Uvicorn running on …`, `Shutting down`, `Finished server process [n]` |
| `GET /health` | That the process is alive and its event loop answers HTTP | Any failure of the serving path; it returns `200` through a total landing-page outage | `app/main.py` lines 21-23 |
| Process exit and restart count | That the process died or was replaced | Why — the cause exists only in stderr, which nothing retains beyond the supervisor's buffer | No supervisor configuration in the checkout (3.6.3, 6.1.4) |
| `/openapi.json` | The asserted route inventory: exactly `/` and `/health`, with media types | Observed traffic, and any drift between the declared interface and real behaviour | FastAPI default, generated at import (`app/main.py` line 8) |

Two omissions are worth stating explicitly because they shape everything that follows. There is **no timestamp in the access line** and **no duration in any line**, so an operator cannot reconstruct a timeline or a latency distribution from the application's own output alone; the collecting platform must stamp arrival time, and latency must be measured synthetically from outside.

#### 6.5.1.3 Basic Monitoring Practices Adopted in Place of a Monitoring Architecture

Six practices are the whole of the monitoring posture available to this system. None is implemented or configured in the repository; each is named with the failure it catches, so that an operator can see which ones are load-bearing.

| Practice | Detects what nothing else can | Applied at | Repository support |
|---|---|---|---|
| Synthetic probe of `GET /` every 60 s | The silent render failure — a `500` served while the health endpoint reports `200` | External prober against the address the process actually binds | None. No probe manifest exists, and the documented command binds loopback only (6.1.2), so an off-host prober cannot reach it as written |
| Liveness probe of `GET /health` | Process death and event-loop wedging | Supervisor or container healthcheck | Endpoint exists (`app/main.py` lines 21-23); no `HEALTHCHECK` directive is defined anywhere, because no container definition exists (3.6.3) |
| Capture of both output streams, timestamped at collection | The only forensic record the system produces: bind address, tracebacks, status codes | Supervisor log driver or sidecar | No handler, no rotation, no shipper, no log file; default streams only (6.5.2.2) |
| Host sampling of CPU, resident memory and restart count per replica | Restart loops and resource drift, neither of which the process reports about itself | Platform monitoring agent | No `/metrics` endpoint; the process exposes nothing numeric |
| Post-deploy smoke check: `/health`, then `/`, then `/static/style.css` | A deployment that starts cleanly but carries no renderable template | Deploy step or release checklist | No pipeline exists to host it (3.6.4); today the check is manual |
| The Git commit as change record | What changed, when, and by whom — the only attributable event in the system | Repository | Three commits on `main`; no incident, toggle or change-approval record references them |

The ordering is deliberate. The first practice is the only one that can see the failure mode this system actually has, and the second is the one an operator reaches for by default; a monitor built solely on `/health` would report green through a total landing-page outage, which is exactly the outcome 6.1.4 documents. The remaining four supply context once a probe has already failed — who restarted, from which address, with what traceback, against which commit.


### 6.5.2 Monitoring Infrastructure

None of the five monitoring infrastructure layers exists in this repository. There is no exporter, no agent, no collector, no rule evaluator and no rendering tier; the only numeric data the process produces is a status code inside a text line. Each sub-section below states the absence precisely, names the closest thing that is present, and identifies the smallest change that would create the layer — most of which fall outside `app/main.py` entirely.

| Layer | Conventional component | State here | Smallest enabling change |
|---|---|---|---|
| Metrics collection | In-process registry plus a scrape or push endpoint | Absent. No instrumentation library, no `/metrics` route, no counter, timer or gauge | Add a dependency and a route to `app/main.py` |
| Log aggregation | Handler, formatter, shipper, index, retention | Partially present: framework access and error lines to the default streams, unstructured, untimestamped | Supply a YAML formatter through `--log-config` (no new dependency) and a collector |
| Distributed tracing | Instrumentation, context propagation, exporter, backend | Absent and structurally inapplicable — one hop, no outbound call | Add ASGI middleware plus an exporter |
| Alert management | Rule store, evaluator, deduplication, notifier | Absent. No threshold is defined or evaluated anywhere | External evaluator over the probe and the log stream |
| Dashboards | Time-series store plus panel definitions | Absent. No dashboard file, no status page, no admin route | External rendering over the metrics above |

#### 6.5.2.1 Metrics Collection

No metric is collected, and no mechanism to collect one is present. The live route table is `/`, `/health`, `/static`, `/openapi.json`, `/docs`, `/docs/oauth2-redirect` and `/redoc` (recorded in 6.4.3.3) — there is no `/metrics`, and the declared dependencies contain no client for any metrics system. The application code contains no counter increment, no timer, no decorator that records a duration, and no aggregation structure; the two handlers are straight-line functions returning a rendered template and a dictionary literal.

Metrics are therefore **derivable** rather than collected: every figure an operator can obtain is computed after the fact from the access-line stream and from host sampling. That derivation is lossy in three specific ways — the access format collapses query strings into the request line, carries no status text and no duration, and records no response size.

| Derivable metric | Derivation from available data | Resolution | Delay |
|---|---|---|---|
| Page request rate | Count access lines whose path is `/`, per interval | One line per request; interval set by the collector | Collector flush interval |
| Page error count | Count access lines whose path is `/` and status is `5xx` | Exact per request | Collector flush interval |
| Health availability | Count probe results for `GET /health` over a window | One sample per probe interval | Probe interval |
| Static cache efficiency | Ratio of `304` to `200` on `/static/style.css` | Exact per request | Collector flush interval |
| Request volume by source | Group access lines by client address | Exact per connection peer; meaningless behind a proxy that does not forward the client | Collector flush interval |

Two consequences follow. First, because the application emits no timing, a latency metric cannot be produced from its own output at any resolution — it must come from a synthetic client that measures round-trip time. Second, the derivation is only as good as the collector's parsing; the format is a fixed text pattern with a stable prefix, which is why parsing works at all, but it is a log format rather than a metric contract and nothing in the repository commits to keeping it stable.

#### 6.5.2.2 Log Aggregation

The application itself logs nothing. `app/main.py` imports no logging facility, configures no logger, handler or formatter, and emits no record; the file contains not one comment or docstring, and a search of every tracked file for `logging`, `logger` and `log_level` returns no match. Everything written to the process's output streams comes from the server framework.

Because nothing overrides uvicorn's defaults, the shipped configuration applies verbatim. In the uvicorn 0.58.0 release installed alongside this code, that configuration defines two loggers, two formatters and two stream handlers:

| Logger | Destination | Format | Retained by |
|---|---|---|---|
| `uvicorn.access` | Standard output | `%(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s` | The supervisor or container runtime that captures stdout |
| `uvicorn.error` | Standard error | `%(levelprefix)s %(message)s` | The supervisor or container runtime that captures stderr |

```text
INFO:     127.0.0.1:52144 - "GET / HTTP/1.1" 200
INFO:     Application startup complete.
```

The error logger carries the lifecycle record — `Started server process [n]`, `Waiting for application startup.`, `Application startup complete.`, `Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)`, `Shutting down`, `Waiting for connections to close.`, `Finished server process [n]` — and, on an unhandled handler exception, the traceback for the failing request. That traceback is the only artefact that names the cause of a `500`.

One correction is needed for operational accuracy. Section 5.4.2 records both loggers as writing to stderr; in the 0.58.0 default configuration the **access** handler targets `sys.stdout` while the **error** handler targets `sys.stderr`. The difference matters because a supervisor that captures only one stream loses either the traffic record or the failure cause. Both must be captured.

| Aggregation capability | State | What it would take |
|---|---|---|
| Timestamps on events | Absent. Neither format includes an asctime field, so the collector must stamp arrival time | Collector-side stamping; no code change |
| Structured (JSON) records | Absent. Both formats are text with a fixed prefix | A custom formatter class plus `--log-config`, which is a code change |
| File output and rotation | Absent. Both handlers are `StreamHandler` instances on the default streams | `--log-config` with a rotating file handler; no new dependency, since `PyYAML` ships with the `uvicorn[standard]` extra (3.2.2) |
| Level control | Absent. `--log-level` and `--log-config` are never passed; the documented command supplies only `--reload` (`README.md` line 9) | A launch-command change |
| Shipment and indexing | Absent | A collector in front of the captured streams |
| Request correlation | Absent. No request identifier is generated, read from a header or written, and no middleware exists to attach one | An ASGI middleware plus a formatter change |
| Retention policy | Absent. Nothing in the checkout declares how long either stream is kept | Platform configuration; 6.4.4.3 additionally requires masking the client address before long-term retention |

#### 6.5.2.3 Distributed Tracing

Distributed tracing is structurally inapplicable rather than merely unimplemented. A trace exists to correlate spans across process and network boundaries; this application makes no outbound call on any code path — it imports no HTTP client, no driver and no broker client — so a trace begun at the listener would consist of a single span terminating at the handler. There is nothing to propagate and nothing to join.

| Tracing element | State | Precondition for it to become applicable |
|---|---|---|
| Span creation around request handling | Absent | None today; would only add duration data an external probe already provides |
| Trace context extraction and injection | Absent. No `traceparent` or equivalent header is read or written | A second service to call |
| Instrumentation library and exporter | Absent. No tracing package is declared or imported | An outbound dependency to instrument |
| Trace backend and sampling policy | Absent | Any spans to store |
| Request identifier for log correlation | Absent, and the nearer-term gap. A single identifier per request would let an operator join the access line, the traceback and the client that caused them | An ASGI middleware and an additional log field, both in `app/main.py` |

The practical substitute for tracing in this system is the access line correlated by client address and time of arrival at the collector — adequate for one hop, and inadequate the moment a second component appears.

#### 6.5.2.4 Alert Management

No alert exists in any form: no rule file, no threshold, no expression, no notification integration, no deduplication, no silence and no severity vocabulary anywhere in the checkout. No component is even a candidate to evaluate a rule — the process exposes no numeric surface, and `uvicorn.run()` is never called from the code (the module only defines the `app` object), so even the server's own notification callback hook is unreachable without changing the launch path.

| Alert mechanism | Present | Evaluated by | Notification path |
|---|---|---|---|
| Probe failure on `GET /` | No | An external prober, which the repository does not define | Configured in the prober or the paging tool, not here |
| `5xx` count on the access stream | No | A log pipeline, which does not exist | None; a rule would have to be authored downstream |
| Process death or restart loop | No | The supervisor or container runtime | Platform-native, if the platform is configured to notify at all |
| Resource threshold on CPU or memory | No | A host monitoring agent | Platform-native |
| Startup failure (no listener bound) | No | The supervisor, from the exit status of the import | Platform-native; the cause is only in stderr |

The consequence is that alerting for this system is entirely a downstream construction: the application's only contribution is to fail in a way that a probe or a log parser can observe. The threshold matrix in 6.5.5.2 specifies what such a construction should evaluate; none of it is implemented here.

#### 6.5.2.5 Dashboard Design

No dashboard exists. There is no Grafana JSON, no dashboard-as-code file, no status page, no admin route and no HTML view other than the landing page; the static mount serves one stylesheet only, and the framework's `/docs` page documents the two routes without reporting anything about them.

Any dashboard for this system is therefore an external rendering over three inputs: probe results, parsed access lines and host samples. Two design constraints follow directly from the signal inventory in 6.5.1.2. Availability fidelity cannot be finer than the probe interval, so a 60-second probe yields at most 1,440 samples per day and an outage is localisable only to that resolution. And no latency panel can be populated from the application itself, because no line carries a duration — a latency panel must plot the synthetic client's own timings, which also makes it a measure of the network path as much as of the handler the moment the prober is not co-located.

| Panel class | Data source | Achievable resolution | Available today |
|---|---|---|---|
| Availability and error budget | Probe of `GET /` | One sample per probe interval | Yes, with an external prober |
| Traffic and status split | Parsed access lines | Per request, aggregated by collector | Yes, with a log pipeline |
| Latency | Synthetic client timings only | Per probe | Only synthetically; nothing from the application |
| Process resources and restarts | Host sampler and supervisor events | Per sampling interval | Yes, from the platform |
| Content integrity | Probe of `GET /` and of `/static/style.css` | One sample per probe interval | Yes, with an external prober |

The layouts for the two dashboards this inventory supports are drawn in 6.5.6 (D-6.5-03 and D-6.5-04).


### 6.5.3 Observability Patterns

The observability patterns this system supports are few and sharply delimited: one health endpoint whose semantics are narrower than its name suggests, no performance instrumentation at all, no business counter, no service level objective and no capacity signal emitted by the application. Each pattern below is documented as it exists, together with the measurement recipe an operator would have to build to make it usable.

#### 6.5.3.1 Health Checks

The system has exactly one health surface, declared in three lines:

```python
@app.get("/health")
async def health():
    return {"status": "ok"}
```

Its contract is a `200` response with `application/json` media type and the 15-byte body `{"status": "ok"}` (`app/main.py` lines 21-23; payload size recorded in 5.4.5). The handler takes no parameter, performs no I/O, reads no environment, consults no file and touches no dependency. That makes it a **liveness** signal in the strict sense: it proves the process exists and its event loop can accept and answer an HTTP request. It proves nothing else.

| Probe purpose | Correct target | Behaviour | Evidence |
|---|---|---|---|
| Liveness — is the process alive and is the loop responsive? | `GET /health` | `200` with the constant body while the loop schedules the coroutine; a wedged loop produces no response at all | `app/main.py` lines 21-23 |
| Readiness — can this instance actually serve pages? | `GET /` | `200` only when the template loads and renders; `500` otherwise | `app/main.py` lines 16-18; 6.1.4 |
| Startup — has the listener bound? | `GET /health`, first attempt within about 0.35 s | Cold start to the first successful health response measured at roughly 0.32–0.33 s (5.4.5, 6.1.3) | 6.1.3 |
| Content integrity — is the asset tree intact? | `GET /` and `GET /static/style.css` | `200` for both on a complete deployment; `/static` missing prevents the process from starting at all, because the mount validates at import | `app/main.py` line 13 |

Four properties of the health payload limit what a monitor can conclude from it, and all four follow from the code rather than from configuration:

- **It carries no discriminating data.** No version, build identifier, uptime, start time, dependency status or timestamp. Two replicas running different template content return byte-identical health bodies, so the payload cannot be used to detect a stale deployment or a partial rollout.
- **It cannot fail while the process lives.** The only failure it can express is the absence of a response (6.1.4), which makes it useless as a readiness gate and actively misleading as a customer-facing availability measure.
- **It is not distinguished from visitor traffic.** Because the reliable availability signal is `GET /`, and `GET /` is the page itself, a synthetic probe adds to the page-view count it is meant to observe (see 6.5.3.3).
- **It is anonymously reachable.** The endpoint is public and unconditional (6.4.3.3), so it also answers host enumeration — acceptable for the information it discloses, but worth knowing when deciding whether to expose the port.

No probe configuration exists in the repository to use any of this: there is no container definition and therefore no `HEALTHCHECK` directive, no Kubernetes manifest, no supervisor unit and no prober definition (3.6.3, 6.1.2). The mapping above is what an operator must implement, not a description of something implemented.

#### 6.5.3.2 Performance Metrics

No performance metric is produced by the application. There is no middleware to time a request, no duration field in either log format, no histogram and no sampled timer; the only performance figures available for this system come from external measurement, and they are recorded here as baselines rather than as monitored values.

| Dimension | Measured baseline | How it was measured | Instrumented in code |
|---|---|---|---|
| `GET /` latency | median 0.0006 s, p95 0.0008 s, max 0.0030 s | 30 sequential requests over a loopback client (5.4.5) | No |
| `GET /health` latency | median 0.0005 s, p95 0.0006 s | Same method (5.4.5) | No |
| `GET /static/style.css` latency | median 0.0012 s, p95 0.0015 s | Same method (5.4.5) | No |
| Cold start to first health response | approximately 0.32–0.33 s | Process launch to first successful probe (5.4.5, 6.1.3) | No |
| Throughput, one process | about 6,400 page req/s, 800 static req/s, 7,000 health req/s | 32 concurrent connections, 3 s samples on a many-core host (6.1.3) | No |
| Resident memory | 50,164 KB at startup, 51,464 KB after 400 mixed requests | Process inspection (6.1.3) | No |

The structural fact behind these numbers is that both handlers share one event loop, and the page path renders the template synchronously inside its coroutine (6.1.3). That yields the one genuinely useful derived metric this system offers: **probe latency on `GET /health` is a proxy for event-loop saturation.** The health payload is constant and performs no I/O, so any rise in the time to answer it is queueing delay on the loop — the same delay that will slow every page view. A monitor that records only the status of the health probe discards the more informative half of the same sample.

#### 6.5.3.3 Business Metrics

No business metric is collected or collectable at source. `app/templates/index.html` is 18 lines of static HTML with one stylesheet link, no `<script>` element, no form, no image, no outbound link and no beacon; the application sets no cookie and stores no visit record. There is no analytics integration among the three dependencies and no counter in the code.

| Business question | Derivable metric | Source | Limitation |
|---|---|---|---|
| How many pages were served? | Count of access lines for `/` with status `200` | Parsed access log | Includes bots, retries and the availability probe itself |
| How many distinct visitors? | Not derivable | — | No cookie, no session, no identifier; client address is the only proxy and must be masked before retention (6.4.4.3) |
| Which assets are requested most? | Count of access lines by path | Parsed access log | Only three paths exist, so the answer is fixed by design |
| Did new content reach users? | Partially: the stylesheet carries `etag` and `last-modified`, so its version is observable; the page carries no validators, so its content cannot be version-identified from a response | Response headers | A stale page and a fresh one are indistinguishable to the monitor |
| Did any visitor convert, engage or return? | Not applicable | — | There is no second step, no interaction and no client-side code to measure |

The measurement hygiene point is the probe collision noted above: at a 60-second interval a synthetic check of `GET /` adds 1,440 requests per day to the very count it is monitoring, which for a landing page can exceed organic traffic. A probe that must target the page should therefore be identifiable — a fixed source address, a reserved `User-Agent` or a monitoring-specific hostname — so the log pipeline can exclude it, and its exclusion rule belongs with the pipeline rather than in the application.

#### 6.5.3.4 SLA Monitoring

No service level agreement, objective, indicator or error budget is stated anywhere in the repository: there is no measurement definition, no target, no window, no reporting recipient and no statement in `README.md` (5.4.5). Nothing in the process computes availability, and nothing exports what a computation would need.

What can be monitored is narrower than what is usually meant by SLA monitoring, and the choices matter:

| Service level indicator | Measurement | Data source | Blind spot |
|---|---|---|---|
| Page availability | Successful probes of `GET /` divided by total probes in the window | External prober | Failures shorter than the probe interval are invisible; one vantage point cannot distinguish a regional fault from a total one |
| Page error ratio | Lines with path `/` and status `5xx` divided by all page lines | Parsed access log | Depends entirely on a log pipeline that does not exist yet; unavailable if the collector is down, which correlates with the incident |
| Health availability | Successful probes of `GET /health` | External prober | Cannot detect render failure; suitable only as a liveness indicator, never as the customer-facing availability number |
| Response time | Probe round-trip time | External prober | Includes the network path; changes when the prober moves |

Two rules follow, and both are consequences of the code rather than of preference. **`/health` must not be the availability SLI** — it returns `200` straight through a total page outage (6.1.4), so an SLA computed from it would measure the wrong thing and would report the outage as compliance. And **the only trustworthy indicator is an external one**: because the application holds no state and reports nothing, every number in a service level report originates outside the process, which also means the reporting is only as reliable as the prober's own availability. 6.5.5.3 states the objectives this measurement could be held to and the error-budget arithmetic that follows from them.

#### 6.5.3.5 Capacity Tracking

No capacity signal is emitted by the application: no queue depth, no in-flight request count, no concurrency limit, no worker count and no resource reporting. Capacity is therefore tracked entirely from the host and the platform, against the planning figures established in 6.1.3.

| Capacity dimension | How it can be tracked | Planning figure | Evidence |
|---|---|---|---|
| Replica count | Platform inventory | Minimum two for any availability expectation; one replica is a single point of failure | 6.1.3 |
| CPU per replica | Host sampler | One core per process; the page path is CPU-bound, so additional cores help only with additional processes | 6.1.3 |
| Resident memory | Host sampler | About 50 MB observed; 64 MB per replica is a realistic floor | 6.1.3 |
| Page request rate | Parsed access log | 1,000–2,000 req/s per replica as a conservative working range against a measured ~6,400 | 6.1.3 |
| Event-loop saturation | Probe latency on `GET /health` | No defined threshold exists; it must be set from a measured baseline | Derived in 6.5.3.2 |
| Threads and descriptors | Not reported by the process | 5 threads and 14 open descriptors at idle | 6.1.3 |

Two qualifications belong with this table. The single memory-growth observation — 50,164 KB to 51,464 KB across 400 requests, about 2.6% — is one sample, not a trend; it is consistent with allocator behaviour and is not evidence of a leak, so a leak would only be detected by watching resident memory over days on the host sampler. And capacity is not the binding constraint for this workload: replica count is a decision about availability and rolling replacement, not about absorbing load, because one process serves thousands of page views per second on a document that changes only when its file changes (6.1.3).


### 6.5.4 Incident Response

No incident response capability exists in this repository. There is no alerting integration, no routing rule, no escalation policy, no on-call definition, no runbook, no post-mortem template and no improvement register; the checkout contains nothing but source, two asset files, a manifest and a README. What follows states that absence, then derives the minimum incident procedure from the failure behaviour the code actually exhibits (6.1.4, 5.4.3) so that the section is usable rather than merely descriptive. Every derived element is labelled as such.

#### 6.5.4.1 Alert Routing

No alert is routed anywhere. There is no email, chat, pager or webhook target, no severity-to-recipient mapping, no deduplication or grouping rule and no silence mechanism. The system produces three observable event types, and each would have to be routed by a component outside the repository.

| Signal to route | Routeable today | Component that would route it | Note |
|---|---|---|---|
| Failed probe of `GET /` or `GET /health` | No | The prober or the paging platform it feeds | The only signal that can see silent render failure, so it carries the highest value |
| `5xx` burst on the access stream | No | Log pipeline plus its rule engine | Requires the collector described in 6.5.2.2; no such collector is defined |
| Process exit or restart loop | No | Supervisor or container runtime | Platform-native, and silent unless the platform is configured to notify |
| Startup failure with no listener bound | No | Supervisor, from the exit status of the import | The cause appears only on stderr, so the route must carry the captured log |

#### 6.5.4.2 Escalation Procedures

There is no escalation procedure: no tier structure, no contact roster, no acknowledgement window, no time-based escalation and no service ownership statement. The repository does not even name an operator. The severity model below is therefore derived — it is the smallest scheme that distinguishes the conditions the system can actually be in, and each row is defined by an observation an operator can make with the signals in 6.5.2 rather than by a judgement about impact.

| Severity | Definition from observable state | First action | Recommended response target |
|---|---|---|---|
| Critical | `GET /` fails or returns `5xx` while the process answers at all — the landing page is unusable | Fetch `GET /` and the captured stderr traceback, then apply the matching runbook row in 6.5.4.3 | Acknowledge within minutes; the failure is total for every visitor |
| Critical | No response on either route — the process is dead or the port is closed | Confirm from the supervisor that the process exited; restart, then verify both routes | Same as above |
| Major | `GET /` succeeds but `/static/style.css` returns `404` — the page renders unstyled | Restore the stylesheet, which is inside the deployed tree | Repair at the next opportunity; visitors see a broken layout rather than an error |
| Minor | Probe latency on `GET /health` rises well above its baseline while statuses stay healthy | Check host CPU and replica count against 6.5.3.5; confirm the event loop is not saturated | Investigate before it becomes a Critical |
| Informational | A restart occurred with no probe failure recorded | Read the stderr tail for the shutdown and startup sequence | Trend it; repeats indicate an unstable deployment |

#### 6.5.4.3 Runbooks

No runbook file, wiki page or documented recovery procedure exists in the repository. The steps below are derived from the failure paths established in 6.1.4 and 5.4.3, and each row names the verification that distinguishes it from its neighbours — which matters here, because three different faults present as the same symptom from a probe's perspective.

| Symptom | Verification | Action | Expected outcome |
|---|---|---|---|
| `GET /` returns `500`, `GET /health` still `200` | Read the stderr traceback; it names the failing template path | Restore `app/templates/index.html` to the deployed tree | The next request renders correctly with no restart, because the template is re-read per request |
| Both routes refuse the connection | Supervisor reports the process exited; stderr shows a `RuntimeError` at import | Restore the missing `app/static` directory, then restart the process | The mount validates at import, so this fault cannot be repaired in place |
| Both routes refuse the connection, stderr shows `ImportError` | Identify the missing package from the traceback | Reinstall from `requirements.txt`, then start the process | Listening again; note the resolved versions may differ from the previous deployment, because constraints are lower bounds only (3.6.2) |
| `GET /` returns `200` but the page is unstyled | Request `/static/style.css` directly; `404` confirms the file is absent | Restore the stylesheet | Immediate; no restart needed |
| Page and health both succeed but responses are slow | Sample `GET /health` latency and host CPU per replica | Add replicas, or investigate a slow or network-mounted `templates/` directory | Latency returns to baseline; a slow template directory degrades every request on that worker, not only the rendering one |
| A probe reports failure and then recovers on its own | Check the supervisor's restart count and the stderr tail | No action if the restart is explained by a deployment; otherwise treat as a restart loop | Stabilise the deployment before closing the incident |

Two properties of this table are worth carrying into any written runbook. The template fault is the **only** self-healing path in the system and the only one that must not trigger a restart; and the missing-stylesheet fault is invisible to both the page probe and the health probe on status code alone, so an operator who monitors only statuses will learn about it from a visitor.

#### 6.5.4.4 Post-Mortem Processes

No post-mortem process exists: no template, no severity threshold for holding one, no incident log, no timeline artefact and no review cadence. Equally important is what a post-mortem could conclude from the evidence the system retains, which is close to the minimum.

| Post-mortem question | Answerable today | Basis |
|---|---|---|
| What failed? | Partially | A `5xx` line if the access stream was retained, or the absence of any response from a probe |
| When did it start and end? | Only with collector-side timestamps | Neither log format carries a time field, so an uncollected stream cannot be placed on a timeline |
| How long did it last? | To within one probe interval | A 60-second probe localises an outage only to that resolution |
| Who was affected? | No | No identity, no session, no per-visitor record (6.4.2.1) |
| Why did it fail? | Yes, if stderr was retained | The framework writes the traceback for the failing request to stderr |
| What changed? | Yes | Git history — three commits, no deployment record, no correlation between a commit and an incident |

The practical consequence is that a post-mortem requires prior investment: the timeline and duration sections can only be filled if the collector stamps arrival times and retains the stream, and the impact section can never be filled quantitatively. This is a limitation of the observability surface, not of the process.

#### 6.5.4.5 Improvement Tracking

No improvement is tracked anywhere. There is no issue tracker reference, no action-item list, no known-issue register, no risk log and no follow-up mechanism; the Python source contains no comments at all, so there is not even an inline `TODO` or `FIXME` marker to serve as a latent backlog.

| Improvement artefact | Present in repository | Where the equivalent lives today |
|---|---|---|
| Action items from an incident | No | Nowhere. They exist only in whatever channel the responders used |
| Known-issue or risk register | No | Nowhere. The gaps in this section and in 6.4 are recorded in the specification, not in the codebase |
| Change record with rationale | No on-repository record | Git commit messages — three of them, none referencing an incident or a review |
| Regression protection for a fixed fault | No | No tests, no linter, no pipeline (3.6.2, 3.6.4), so a fix cannot be verified automatically |
| Verification that a prevention worked | No | A manual re-probe of the affected route after the next deployment |

The improvement process this system can actually support is one line long: record the incident against the commit, add the missing probe or threshold to the external monitor that should have caught it, and verify the new check fires during the next planned deployment rather than during the next outage.


### 6.5.5 Metrics Definitions, Alert Thresholds and Service Level Requirements

This sub-section states the measurement vocabulary for the system: the metrics that can exist, the thresholds a monitor should evaluate, and the service level the code can actually be held to. None of it is implemented in the repository — there is no metric definition file, no rule file and no objective document — so each item is marked with the component an operator must supply before it becomes real. Threshold values are derived from the measured baselines recorded in 6.5.3.2 and 6.1.3 rather than chosen arbitrarily, so that each number has a stated rationale.

#### 6.5.5.1 Metric Definitions

| ID and metric | Definition | Source and unit | Status today |
|---|---|---|---|
| MET-01 page request rate | Access lines with path `/` in the interval, excluding the prober's own requests | Parsed access log; requests per minute | Needs a log pipeline |
| MET-02 page availability | Successful probes of `GET /` divided by total probes in the window | External prober; ratio | Needs a prober |
| MET-03 page error ratio | Access lines with path `/` and status `5xx` divided by all page lines in the window | Parsed access log; ratio | Needs a log pipeline |
| MET-04 health availability | Successful probes of `GET /health` divided by total probes | External prober; ratio | Needs a prober |
| MET-05 health probe latency | Round-trip time of `GET /health`; the only available proxy for event-loop saturation | External prober; seconds | Needs a prober |
| MET-06 page probe latency | Round-trip time of `GET /`; includes the network path to the prober | External prober; seconds | Needs a prober |
| MET-07 resident memory | Resident set size of the replica process | Host or container agent; kilobytes | Needs a host agent |
| MET-08 CPU utilisation | CPU consumed per replica against its allocated core | Host or container agent; cores or percent | Needs a host agent |
| MET-09 replica count | Number of serving processes behind whatever fronts them | Platform inventory; count | Needs a platform integration |
| MET-10 restart count | Process exits observed by the supervisor, cumulative | Supervisor or container runtime; count | Needs platform notification |
| MET-11 cold start duration | Time from process launch to the first successful `GET /health` | Prober or supervisor; seconds | Needs a prober |
| MET-12 asset availability | Successful probes of `GET /static/style.css` divided by total probes | External prober; ratio | Needs a prober |
| MET-13 traceback count | Error-log records matching the traceback pattern, which correspond one-to-one with `500` responses on `/` | Parsed error stream; count | Needs a log pipeline |

Two metrics that a conventional catalogue would contain are deliberately absent because they cannot be produced at any resolution: request duration distribution (no duration field exists in either log format and the code times nothing) and queue or concurrency depth (no pool, queue or concurrency limit is configured). Both are recorded as unmeasurable in 6.5.2.1 and 6.5.3.2 rather than approximated.

#### 6.5.5.2 Alert Threshold Matrix

The matrix below is a recommended construction: no rule in this table is defined, stored or evaluated anywhere in the repository, which contains no alerting artefact of any kind. Each threshold is anchored to an observed baseline so that the alert fires on a condition an operator would act on, not on measurement noise.

| Alert | Trigger condition and evaluation window | Threshold | Severity and route |
|---|---|---|---|
| ALT-01 page unavailable | Probe of `GET /` returns `5xx` or no response; consecutive probe intervals | 3 consecutive failures at 60 s, so at least 3 minutes of outage | Critical — page the operator immediately |
| ALT-02 page render error ratio | Share of `5xx` among page lines; rolling window over at least 20 requests | Above 1 % over 5 minutes | Critical — log rule routed to the operator |
| ALT-03 health probe failing | Probe of `GET /health` returns non-`200` or no response; consecutive intervals | 3 consecutive failures at 60 s | Critical — platform-native route |
| ALT-04 event-loop saturation | p95 of MET-05 over a rolling window, against the 0.0006 s baseline | Above 0.5 s for 5 minutes | Major — investigate before it degrades pages |
| ALT-05 page latency regression | p95 of MET-06 over a rolling window, against the 0.0008 s baseline | Above 1 s for 15 minutes | Major — check replica count and CPU |
| ALT-06 restart loop | Restart count from MET-10 | More than 2 in 30 minutes | Major — pull the captured stderr tail |
| ALT-07 memory growth | MET-07 against the 50 MB observed baseline and the 64 MB planning floor | Above 100 MB sustained for 1 hour | Minor — trend for a leak; no leak is evidenced today |
| ALT-08 asset unavailable | Probe of `GET /static/style.css` returns `404`; consecutive intervals | 2 consecutive failures | Major — the page renders unstyled, silently |
| ALT-09 cold start regression | MET-11 against the 0.32–0.33 s baseline | Above 5 s to first successful health response | Minor — likely dependency drift from unpinned resolution |
| ALT-10 traceback observed | MET-13 within a rolling window | One or more in 10 minutes | Informational — open a ticket; ALT-02 governs paging |

Three design notes make the matrix operable. ALT-01 exists because ALT-03 cannot see a render failure, and it must probe `GET /` rather than `/health` for exactly that reason (6.5.3.1). ALT-04 is the leading indicator — loop saturation appears there before it appears as page latency or errors. And no alert may be built on a request-rate threshold: volume on this system carries no availability meaning, and a legitimate traffic spike would page an operator for a system behaving perfectly.

#### 6.5.5.3 Service Level Requirements

No service level agreement is stated in the repository — no target, no window, no measurement method and no reporting recipient (5.4.5). Two distinct things can nevertheless be documented: the interface commitments the code does make, which are verifiable today, and the objectives an operator could reasonably adopt, which are not in the codebase at all.

**Commitments the code already makes.** These are not aspirations; each is a property of the current implementation and any deviation is a defect.

| Interface | Committed behaviour | Verified by | Evidence |
|---|---|---|---|
| `GET /health` | `200`, `application/json`, body exactly `{"status": "ok"}`, no I/O on the path | Any probe; contract is constant | `app/main.py` lines 21-23 |
| `GET /` | `200`, `text/html; charset=utf-8`, 518-byte body reflecting the deployed template | Any probe of the page route | `app/main.py` lines 16-18; 5.4.5 |
| `GET /static/style.css` | `200` with `etag`, `last-modified` and `accept-ranges`; `304` on a matching validator; `206` for a byte range | Conditional and range requests | `app/main.py` line 13; 6.1.3 |
| Unknown path | `404` with the JSON detail body | Any request to a non-existent path | 5.4.3 |
| Disallowed verb on a known path | `405` with an `allow` header naming `GET` | `POST /health`, for example | 5.4.3, 6.4.3.1 |
| Non-canonical path form | `307` redirect to the canonical path | A request with a duplicated trailing slash | 5.4.3 |

**Recommended objectives.** The figures below are a recommendation derived from the measured baselines and from the probe resolution available; they are not commitments made by this repository, and any externally published SLA must be negotiated and measured by the operator.

| Objective | Recommended target | Measured by | Basis |
|---|---|---|---|
| Page availability | 99.9 % per calendar month, measured on `GET /` | MET-02 | Allows 43 min 12 s of downtime in a 30-day month — about 43 consecutive failed samples at a 60-second interval, so the target is verifiable at the probe resolution that exists |
| Page error ratio | Below 0.1 % of page requests | MET-03 | Complements availability inside the probe interval, so sub-minute failures still count against the budget |
| Page p95 response time | Below 300 ms at the edge | MET-06 | The internal baseline is 0.0008 s (5.4.5), so this is two orders of magnitude of headroom and functions as a saturation guard rather than a tuning target |
| Cold start | Below 2 s to the first successful health response | MET-11 | Baseline is 0.32–0.33 s (6.1.3); the margin exists to absorb slower hosts and initial dependency import |
| Asset availability | 100 %, treated as a defect when missed | MET-12 | The stylesheet is a shipped file with no runtime variable; a miss means the deployed tree is incomplete |

The error-budget arithmetic is worth stating explicitly because it drives the probe design: 99.9 % of a 30-day month is 43 min 12 s of permitted unavailability, and a 60-second probe can resolve an outage no more finely than one minute, so a single short incident consumes budget in one-minute increments. A 30-second probe halves that granularity at the cost of doubling probe traffic — which, since the probe targets the same path as the page, also doubles its contribution to the page-view count discussed in 6.5.3.3.


### 6.5.6 Required Diagrams

Four diagrams carry this section's claims: the monitoring architecture as the two zones that actually own the signals (D-6.5-01), the path an alert takes from probe to human and the triage branch that distinguishes the three faults presenting as one symptom (D-6.5-02), and the two dashboard layouts the available data can populate (D-6.5-03, D-6.5-04). The dashed absence in the first diagram is the architectural fact: nothing in the repository collects, evaluates or displays anything.

| Diagram | Label | Question it answers | Referenced from |
|---|---|---|---|
| Monitoring architecture | D-6.5-01 | Which zone produces each signal, and which zone must consume it | 6.5.2.1 to 6.5.2.4 |
| Alert flow | D-6.5-02 | What fires, on what condition, and how the operator triages it | 6.5.4.1 to 6.5.4.3 |
| Dashboard layout, availability | D-6.5-03 | What an operator watches for the customer-facing state | 6.5.2.5 |
| Dashboard layout, process and capacity | D-6.5-04 | What an operator watches for the instance behind it | 6.5.2.5, 6.5.3.5 |

#### Diagram D-6.5-01 — Monitoring Architecture

The repository controls the left zone and the process produces every signal in it; the right zone exists nowhere in the checkout. The coupling is one-directional and thin — a status code on a text line, a traceback, and a constant JSON body — which is why every element of the consuming side must be supplied by the operator.

```mermaid
flowchart TB
  subgraph RepoZone["Repository-controlled signals"]
    App["uvicorn app.main:app<br/>one process, one event loop"]
    HealthH["GET /health handler<br/>constant body, no I/O"]
    IndexH["GET / handler<br/>renders the template per request"]
    AccessStream["uvicorn.access to stdout<br/>one line per request, no timestamp"]
    ErrorStream["uvicorn.error to stderr<br/>lifecycle events and tracebacks"]
  end
  subgraph PlatformZone["Operator-supplied, absent from the repository"]
    Prober["Synthetic prober<br/>GET / and GET /health every 60 s"]
    LogPipe["Log collector<br/>stamps arrival time, parses status"]
    HostAgent["Host agent<br/>CPU, resident memory, restarts"]
    RuleEngine["Threshold evaluation<br/>ALT-01 to ALT-10"]
    Dash["Dashboards<br/>D-6.5-03 and D-6.5-04"]
    RouteTarget["Notification route<br/>pager or chat"]
  end
  Operator["On-call operator"]
  App --> HealthH
  App --> IndexH
  HealthH -->|"200 status ok, 15 bytes"| Prober
  IndexH -->|"200, or 500 when the template cannot load"| Prober
  App -->|"stdout"| AccessStream
  App -->|"stderr"| ErrorStream
  AccessStream -->|"path, method, status"| LogPipe
  ErrorStream -->|"traceback text"| LogPipe
  Prober --> RuleEngine
  LogPipe --> RuleEngine
  HostAgent --> RuleEngine
  RuleEngine --> RouteTarget
  RouteTarget --> Operator
  Prober --> Dash
  LogPipe --> Dash
  HostAgent --> Dash
  Dash --> Operator
```

The two arrows from the prober are the load-bearing ones: the arrow from `GET /health` proves liveness, and only the arrow from `GET /` can observe a render failure. An architecture that drew only the first would be green through every outage described in 6.1.4.

#### Diagram D-6.5-02 — Alert Flow

The flow is drawn as it must be built, since nothing in the repository implements any part of it. Its structural point is the triage branch: "page returns `500`" and "page does not answer" reach an operator as one symptom, and the second probe separates them into the two runbook paths of 6.5.4.3.

```mermaid
flowchart TD
  Tick["Probe interval elapses, 60 s"] --> Req["GET / against the bound address"]
  Req --> Outcome{"Response received within the timeout?"}
  Outcome -->|"no: refused or timed out"| A1["ALT-01 page unavailable, critical"]
  Outcome -->|"yes, status 5xx"| A2["ALT-02 page render error, critical"]
  Outcome -->|"yes, status 200"| Healthy["Record success, no alert"]
  Healthy --> Budget["Recompute MET-02 against the 99.9 % budget"]
  A1 --> Page["Notify the on-call operator"]
  A2 --> Page
  Page --> Triage{"Does GET /health answer?"}
  Triage -->|"no"| Dead["Process is down or the loop is wedged"]
  Triage -->|"yes"| Alive["Process is alive, the serving path is broken"]
  Dead --> Restart["Restart the process, then verify both routes"]
  Alive --> Tpl{"Is index.html present and readable?"}
  Tpl -->|"no"| Restore["Restore the template; the next request self-heals"]
  Tpl -->|"yes"| Trace["Read the stderr traceback"]
  Restart --> Verify["Verify GET / and GET /static/style.css return 200"]
  Restore --> Verify
  Trace --> Verify
  Verify --> Close["Close the incident and record the timeline"]
```

#### Diagram D-6.5-03 — Dashboard Layout: Availability

Page one answers one question — is the site up, and how much budget is left — and every panel on it is populated from the prober or the log stream. No panel on this page can show a request-duration distribution, because nothing in the system records one.

```mermaid
flowchart TB
  subgraph PageOne["Dashboard page 1: availability"]
    subgraph RowOne["Row 1, headline"]
      H1["Current page state<br/>MET-02 probe of GET /"]
      H2["30-day availability<br/>against the 99.9 % objective"]
      H3["Error budget remaining<br/>minutes of the 43 min 12 s allowance"]
    end
    subgraph RowTwo["Row 2, traffic from the access stream"]
      T1["Page requests per minute<br/>MET-01, prober traffic excluded"]
      T2["Status class split<br/>2xx, 3xx, 4xx, 5xx"]
      T3["Asset outcomes<br/>200, 304, 206 and 404 on the stylesheet"]
    end
    subgraph RowThree["Row 3, latency from synthetic probes only"]
      L1["Health probe latency p95<br/>MET-05, loop saturation proxy"]
      L2["Page probe latency p95<br/>MET-06"]
      L3["Cold start of the last restart<br/>MET-11"]
    end
  end
```

Row 3 is the panel set that would be empty in a naive implementation: the application reports no timing, so both latency panels plot the prober's own measurements and are only as trustworthy as the prober's vantage point.

#### Diagram D-6.5-04 — Dashboard Layout: Process and Capacity

Page two answers whether the instance behind the availability number is healthy and how much room it has. Two of its nine panels cannot be populated from this system at all — the process reports neither its thread count nor its descriptor count — and the third panel of row 3 exists because the client address is the only visitor identifier the system has.

```mermaid
flowchart TB
  subgraph PageTwo["Dashboard page 2: process health and capacity"]
    subgraph RowFour["Row 1, process"]
      P1["Replica count<br/>MET-09"]
      P2["Restarts in the last hour<br/>MET-10 against ALT-06"]
      P3["Cold start duration trend<br/>MET-11 against ALT-09"]
    end
    subgraph RowFive["Row 2, resources per replica"]
      R1["CPU against one core<br/>MET-08"]
      R2["Resident memory against the 64 MB floor<br/>MET-07"]
      R3["Threads and descriptors<br/>not reported by the process"]
    end
    subgraph RowSix["Row 3, diagnostics from the error stream"]
      D1["Tracebacks per hour<br/>MET-13"]
      D2["404 and 405 counts<br/>scanner and client noise"]
      D3["Top source addresses, masked<br/>per the retention rule in 6.4.4.3"]
    end
  end
```

Read together, the four diagrams describe a monitoring architecture that is entirely external: the process contributes a status code, a traceback and a constant body, and everything an operator looks at is built from those three things by components the repository does not contain.


### 6.5.7 References

- `app/main.py` — the complete executable surface (23 lines): the five imports (lines 1-6), `app = FastAPI(title="Quote App", version="0.1.0")` (line 8), the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount that validates at import (line 13), `index` on `GET /` (lines 16-18) and `health` on `GET /health` returning the constant `{"status": "ok"}` (lines 21-23). Established that the only monitoring artefact in the product is the health endpoint, that no logging call, metric, timer, counter or middleware exists, that `uvicorn.run()` is never invoked from code, and that the module contains no comment or docstring anywhere.
- `app/templates/index.html` — 18-line static document with one same-origin stylesheet link and no `<script>`, form, image or outbound link. Established that no client-side measurement is possible, that no business action exists to count, and that the render path reads the file per request.
- `app/static/style.css` — 47-line hand-written stylesheet with five `:root` tokens and no external reference. Established that the only asset whose availability can be probed independently of the page is a single file, and that a missing stylesheet degrades silently rather than returning `5xx`.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, so no collector, exporter or logging configuration is loaded at startup.
- `pyproject.toml` — `requires-python >=3.10` (line 5), the three lower-bound dependencies (lines 6-10) and the `[tool.uvicorn]` table with `host = "0.0.0.0"` and `port = 8000` (lines 12-14). Established that no instrumentation package is declared, that no log level or log configuration is specified, and that the declared bind address is inert, so a prober must be pointed at the address the process actually binds.
- `requirements.txt` — `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0` with no pins, hashes or lock file. Established that no metrics, tracing, alerting or structured-logging library is available to the application, and that a rebuild can resolve different versions — the mechanism behind the cold-start regression case in ALT-09.
- `README.md` — the documented two-command workflow, `pip install -r requirements.txt` then `uvicorn app.main:app --reload` (lines 7-11). Established that the launch path passes no `--log-level`, `--log-config`, `--workers` or probe-related option, and that the documented command binds loopback only, which an off-host prober cannot reach.
- `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` — the namespace-less C# SQL-injection sample and its xUnit suite. Inspected and excluded: no project file, no reference from any Python module, and no logging, telemetry or instrumentation call in any of the three (verified by text search for `logging`, `logger`, `metric`, `trace`, `Console`, `ILogger`). They contribute no runtime path and therefore no monitoring signal.
- `app/`, `app/templates/`, `app/static/` — the package and its two asset folders, both resolved from `BASE_DIR`. Established the three paths a content-integrity probe must cover and the reason a missing `static/` directory prevents startup rather than degrading a route.
- Git history in this checkout — three commits on `main`. Established that the commit record is the only attributable event the system produces, and that no commit message references an incident, a review or a monitoring change.
- Installed uvicorn 0.58.0 package source (dependency, outside the checkout): `uvicorn/config.py` default `LOGGING_CONFIG` — `uvicorn.access` on an `AccessFormatter` writing to `sys.stdout` with format `%(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s`, `uvicorn.error` on a `DefaultFormatter` writing to `sys.stderr`, both at `INFO`, plus `access_log=True` and `server_header`/`date_header` defaults; `uvicorn/server.py` lifecycle messages `Started server process [%d]`, `Uvicorn running on … (Press CTRL+C to quit)`, `Shutting down`, `Finished server process [%d]`; `uvicorn/protocols/http/h11_impl.py` line 494, the access call `'%s - "%s %s HTTP/%s" %d'` with client address, method, path with query, HTTP version and status. Established the exact log content, its destination per stream, and the absence of any timestamp, duration or response-size field.
- Environment inspection of the documentation host — CPython 3.12.3, uvicorn 0.58.0, Starlette 1.10.0 and Jinja2 3.1.6 installed; FastAPI not resolvable. Established the version whose default logging configuration applies, and confirmed that the monitoring claims in this section rest on the declared dependency set rather than on whatever happens to be installed.

Related specification sections referenced in this text: 3.2.2 (the `uvicorn[standard]` extra, which supplies `PyYAML` for `--log-config` and `python-dotenv` for `--env-file`), 3.6.3 and 3.6.4 (no container definition and no pipeline, hence no probe or healthcheck configuration and no automated smoke check), 5.4.1 (the four-signal inventory these adequacy assessments extend), 5.4.2 (logging and tracing, including the stderr attribution corrected in 6.5.2.2), 5.4.3 (error behaviour, the basis for the derived runbook), 5.4.5 (measured payload sizes and latencies used as baselines), 5.4.6 and 6.1.4 (the silent-degradation property that drives every availability recommendation), 6.1.2 and 6.1.3 (the service boundary, the inert bind configuration, throughput and capacity figures), 6.4.3.3 and 6.4.3.5 (the anonymous health route and the absent audit log), and 6.4.4.3 (the client address as the only personal data, which requires masking before log retention).


## 6.6 Testing Strategy

### 6.6.1 Applicability Determination and Current Test State

**Detailed Testing Strategy is not applicable for this system.**

The delivered system is one 23-line Python module (`app/main.py`) with two read-only routes behind a static mount, serving a document that is byte-identical to the file on disk. It opens no database connection, holds no session, calls no external service, runs no background work and keeps no state between requests. There is no service boundary to stub, no schema to migrate, no user journey with more than one step and no concurrency to bound — so the layers a testing strategy normally organises (a unit suite over business logic, an integration harness across service seams, an end-to-end browser flow, a load profile, a coverage gate and a pipeline that runs them) have almost no subject here.

That conclusion rests on exhaustive search rather than on inference. Across all ten Git-tracked files, the tokens `pytest`, `unittest`, `TestClient`, `httpx`, `coverage`, `mock`, `fixture`, `tox` and `nox` return zero matches in every Python, TOML, text, HTML, CSS and Markdown file; the only matches for any testing vocabulary in the entire checkout are inside `TenantSchemaRepositoryTests.cs`. `requirements.txt` declares three runtime packages (`fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`) and `pyproject.toml` declares no `[project.optional-dependencies]`, no `[dependency-groups]`, no `[build-system]` and no `[tool.pytest.ini_options]`. A filesystem scan for `conftest.py`, `pytest.ini`, `setup.cfg`, `tox.ini`, `noxfile.py`, `*.csproj`, `*.sln`, `Directory.Build.props`, `Dockerfile*`, `Makefile` and any `*.yml`/`*.yaml` returns no results, and no `.github/` directory exists — so there is no Python test configuration, no .NET project file, no container definition and no pipeline.

What the repository does contain is one test file for a non-runtime C# sample, and a codebase whose failure behaviour is unusual enough to be worth asserting. This section therefore records the test state exactly, documents the one test asset and the five reasons it cannot execute, gives the testability profile that any future suite has to work within, and then specifies a proportionate strategy — a small `pytest` suite, a documented quality gate and an honest account of what is not tested because there is nothing to test.

| Prompt area | State in the repository | What this section documents instead |
|---|---|---|
| Unit testing | No framework, no configuration, no test dependency, no test file for the Python product | The framework and layout that fit the two handlers, with mocked-nothing fixtures and verified examples |
| Integration testing | No harness; also no second component to integrate with | The one real seam — application ↔ filesystem assets, application ↔ framework — and how to assert it in process |
| End-to-end and UI | No browser automation, no client-side code, no interactive element | The eight page-level scenarios that exist, the CSS-risk case that would justify a browser, and the non-goals |
| Automation and metrics | No CI, no coverage tool, no threshold, no gate, no test documentation | A recommended pipeline, coverage floor, threshold matrix and gate list, each anchored to a measured baseline |

#### 6.6.1.1 Why Each Conventional Layer Does Not Apply

A testing practice earns its cost by catching a defect class that would otherwise reach a user. Each conventional layer fails that test here for a structural reason, not a budgetary one.

| Layer | Precondition for it to matter | State in this system |
|---|---|---|
| Unit suite over business logic | Domain rules, calculations, validation or branching beyond request dispatch | Neither handler contains a branch. `index` renders a template with no variables; `health` returns a literal dictionary (`app/main.py` lines 16-23) |
| Service integration harness | A second deployed component, a protocol boundary or a message contract | None. The module imports `pathlib` and four FastAPI symbols and nothing else; it makes no outbound call on any path |
| Database integration testing | A datastore, a schema, migrations or seeded fixtures | None in the running app (see 6.2). The only schema in the checkout belongs to the unbuilt C# sample |
| End-to-end browser automation | User input, a multi-step journey, client-side state or rendering that cannot be asserted over HTTP | One static page, no `<script>`, no form, no link, no cookie. Every DOM property is fixed in `app/templates/index.html` |
| Load and performance testing | Variable traffic, a budget, a saturation point to find | No SLA, SLO, timeout or performance target is stated anywhere; capacity was measured once (6.1.3) and is not a constraint |
| Coverage and quality gates | A suite whose coverage means something, and a pipeline to enforce it | No suite, no coverage tool, no pipeline (3.6.4). A percentage over 23 lines measures completeness, not quality |
| Security test tooling | Attack surface inside the application | The only untrusted input path is a static file read; the deliberate vulnerability in the tree is the C# sample, whose stated purpose is scanner exercise |

Two properties nevertheless make testing worth doing, and they are the reason this section is not merely a list of absences.

**The system can fail silently.** A missing or unreadable `app/templates/index.html` makes every page view return `500` while `GET /health` keeps answering `200` with `{"status":"ok"}` (6.1.4, 5.4.6). A suite that asserts both routes independently catches that class in one test, and it is the highest-value assertion available.

**The page path is perfectly deterministic.** No clock, no randomness, no network, no state, no user input: `GET /` returned the same 518-byte body on every request in verification, and `GET /health` returned the same 15-byte body. Determinism is what makes a small suite a reliable regression gate instead of a flake generator.

#### 6.6.1.2 The Only Test Asset: the xUnit Suite for the C# Sample

`TenantSchemaRepositoryTests.cs` (189 lines) is the single test artefact in the repository. It declares one class, `TenantSchemaRepositoryTests` (line 14), with five `[Fact]` methods (lines 31, 62, 83, 102, 163) and one `[Theory]` (line 127) carrying nine `[InlineData]` rows (lines 128-136). Its payload constant is `"dbo'].Orders; DROP TABLE Audit; --"` (line 16), it names `Xunit` in its usings (line 12), and its header instructs `// Run: dotnet test` (line 7).

| Test (attribute) | Lines | Assertion made | Behaviour if the suite could build |
|---|---|---|---|
| `VulnerablePath_WithPayload_BuildsInjectedExec` `[Fact]` | 31-54 | `Assert.NotNull(result)` only | Faults: the first call reaches `SqlConnection.Open()` with the literal `"fake"`, so no SQL is ever recorded or inspected |
| `FixedPath_WithPayload_RejectsOnStore` `[Fact]` | 62-74 | `Assert.Throws<ArgumentException>` and message contains `"Invalid schema name"` | Would pass: `ValidateSchemaName` throws before any connection is opened (fixed version line 44) |
| `FixedPath_WithPayload_RejectsOnRead` `[Fact]` | 83-94 | **None — no executable statement** | Passes vacuously. The re-validation-on-read path (fixed line 81) is never exercised |
| `FixedPath_WithValidSchema_UsesQuoteName` `[Fact]` | 102-122 | `Assert.NotNull(result)` only | Faults at `Open()`. The `QUOTENAME`/`sp_executesql` text the test names is described in comments only |
| `ValidateSchemaName_Theory` `[Theory]` + 9 rows | 127-152 | Throw for 6 invalid rows; no throw for 3 valid rows | 6 rows fail fast in validation; the 3 valid rows (`dbo`, `_temp`, `schema123`) fault at `Open()` |
| `Documentation_TwoStageInjection` `[Fact]` | 163-188 | `Assert.NotNull(result)` only | Faults at `Open()`; the two-stage narrative exists only in comments |

Five independent facts prevent that file from running, and each has a repository-level cause rather than a machine-level one.

| Blocker | Evidence | Effect |
|---|---|---|
| No project file anywhere | `find` for `*.csproj`, `*.sln`, `*.props`, `*.targets`, `packages.config` returns nothing; commit `0ca0b8c` added four files and no project | `dotnet test` has nothing to restore or build; no `TargetFramework`, no `Xunit` package reference |
| No .NET toolchain in the environment | `which dotnet` and `which msbuild` return nothing | The suite cannot be compiled or executed in the environment used for this analysis |
| A referenced type does not compile | `TenantSchemaRepository_Fixed.cs` line 33 throws `new ArgumentException($"Invalid schema name: {schemaName!r}")`; `!r` is Python's repr conversion, invalid C# | A build would fail before any test is discovered, so all five facts and the theory would report as unbuilt |
| The test double the header promises does not exist | Header lines 4-5 claim "a fake SqlCommand implementation to record the exact SQL"; the repo declares exactly three classes and none is a fake | Every test constructs its subject with the literal connection string `"fake"` (lines 34, 65, 86, 105, 139, 168), which flows into real ADO.NET and faults at `Open()` (vulnerable lines 32-33) |
| Assertions never examine the SQL | The only assertion forms are `NotNull` (52, 121, 187) and `Throws`/`Contains` (69/73, 147/150) | Even with a live database the suite would not distinguish the injected `EXEC()` string from a safe one |

The documented history confirms the intent and the gap. The commit that introduced these files also added a README containing a `## Run Tests` section with `dotnet test` plus CWE-89, CWE-94 and OWASP references; that README was replaced in commit `bb9e679` (`New Web project`), and the current `README.md` mentions tests, `dotnet` and coverage zero times. The pattern the C# header describes does exist in the repository's history, on the never-merged `origin/python-cve` branch, where `test_second_order_injection.py` (93 lines) defines a `FakeCursor` class that records executed SQL and replays a stored schema name. It is not part of the delivered tree and is recorded here only as provenance.

#### 6.6.1.3 Testability Profile of the Delivered Code

The runtime is unusually easy to test and unusually easy to test wrongly. The properties below are what a suite must respect; each follows from a specific line of `app/main.py`.

| Property | Consequence for tests | Evidence |
|---|---|---|
| Both handlers are pure and total | Assertions can be exact — status, media type, and literal body content — with no stubbing | `app/main.py` lines 16-23 |
| The static mount validates at import | Importing `app.main` raises `RuntimeError` when `app/static` is absent, so a fixture cannot simulate that fault in process; it needs a copied tree | Line 13; failure behaviour in 6.1.4 |
| The Jinja2 loader is lazy | A missing template is a request-time `500`, so it *is* simulable in process by repointing the loader | Line 18; verified pattern in 6.6.5.2 |
| Asset paths are anchored to `BASE_DIR` | The suite can run from any working directory, including outside the repository | Line 10 |
| There is no clock, randomness, network or state | Zero intrinsic flake sources; a failure is a real regression | Whole-module inspection |
| Asset validators derive from file content | Assert the presence of `etag`/`last-modified`, never a literal value, or the suite breaks on every CSS edit | Verified: the `etag` is stable across requests and `If-None-Match` returns `304` |
| `TestClient` needs `httpx`, which is not declared | The dev dependency set must add `httpx` (or `httpx2`) alongside `pytest`; installing only `requirements.txt` cannot run a single test | `requirements.txt`; `fastapi/testclient.py` imports `starlette.testclient` |
| Current framework releases outrun the declared floor | A `3.10` matrix leg cannot install the resolved `fastapi`/`starlette`/`uvicorn` releases, which require `>=3.11` | `pyproject.toml` line 5; resolved metadata (3.2) |


### 6.6.2 Testing Approach

The approach below is the smallest suite that covers every reachable path of the delivered runtime: one in-process ASGI client, six to ten assertions, no mocks, and a fault-injection fixture for the single failure mode the code can exhibit. It is a recommendation in full, because the repository contains no Python test at all — but every pattern in it was executed during verification, and the six-test set described here reached **15 of 15 statements (100%)** of `app/main.py`.

Nothing in the existing C# suite carries over: it tests a class that does not build, through a double that does not exist, with assertions that never inspect the SQL it claims to test (6.6.1.2).

#### 6.6.2.1 Unit Testing

**Frameworks and tools.** No test framework, assertion library or coverage tool is declared anywhere in the repository. The set below is the one that fits the stack, and the versions are those used for the verification runs recorded in 6.6.5.2.

| Tool | Role | Declared in repository | Version used in verification |
|---|---|---|---|
| `pytest` | Test runner, fixtures, `monkeypatch`, parametrisation | No | 9.2.0 |
| `fastapi.testclient.TestClient` | In-process ASGI client; no socket, no server process | Ships with FastAPI | FastAPI 0.168.2 |
| `httpx` (or `httpx2`) | Transport required by `TestClient`; **absent from `requirements.txt`** | No | 0.29.0 |
| `coverage.py` / `pytest-cov` | Statement and branch coverage, `--fail-under` gate | No | coverage 7.x |

Two dependency facts constrain adoption. `TestClient` cannot run from the declared dependency set — `requirements.txt` lists only `fastapi`, `uvicorn[standard]` and `jinja2` — so a dev group must add `httpx`. And in Starlette 1.10.0, `fastapi/testclient.py` line 1 emits `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead`, which every run of the suite will surface until the transport is switched. `pytest` is not pinned either, so the runner version is whatever the environment resolves.

**Test organization structure.** The repository has no `tests/` directory; its single test file sits at the repository root, beside the C# class it tests. That convention works for C# and translates poorly here, because the Python product is a package with two asset folders that fixtures must copy. The recommended layout mirrors the package and isolates the three kinds of test:

| Path | Contents | Scope |
|---|---|---|
| `tests/conftest.py` | `client` fixture building `TestClient(app)`; `repo_copy` fixture copying `app/` into `tmp_path` | Shared, no assertions |
| `tests/unit/test_health.py`, `tests/unit/test_index.py` | Per-handler behaviour: status, media type, body content | Unit |
| `tests/integration/test_routes.py`, `tests/integration/test_static.py` | Route table, verbs, redirects, conditional requests, traversal, OpenAPI contract | Integration |
| `tests/e2e/test_page_delivery.py` | Page plus stylesheet together; silent-degradation fault injection | End-to-end |

**Mocking strategy.** There is nothing to mock: the module performs no I/O other than reading two files, exposes no client, reads no environment variable and imports no driver. Mocking at the handler boundary would replace the only code under test, so the seams are instead *steered* through real objects.

| Seam | Technique | Reason not a mock |
|---|---|---|
| Template resolution | `monkeypatch.setattr(templates.env.loader, "searchpath", ["/nonexistent"])` then `TestClient(app, raise_server_exceptions=False)` | Reproduces the real `TemplateNotFound` path; verified to return `500` on `/` while `/health` and `/static/style.css` stay `200` |
| Static directory absence | Copy `app/` to `tmp_path`, delete `static/`, import the copy in a subprocess | The mount validates at import (`app/main.py` line 13), so the fault cannot be simulated in a live process |
| Filesystem content | `tmp_path` copies for every mutating scenario | Keeps the repository tree read-only during tests |
| Time, randomness, network | Not needed — no clock, no RNG, no outbound call exists | Nothing to freeze or intercept |

The C# suite is the cautionary example of the opposite choice: it passes the string `"fake"` as a connection string and expects a fake `SqlCommand`, so the "stub" never intercepts anything and every call reaches a real `SqlConnection.Open()` (6.6.1.2). A seam only isolates behaviour when it replaces the object that performs the call.

**Code coverage requirements.** The repository defines none: no `.coveragerc`, no `[tool.coverage]` table, no `--cov` flag, no `fail_under`. For a 15-statement module, a coverage floor is a completeness check rather than a quality signal, and it is still worth stating because it is cheap and it closes the "route added without a test" gap.

| Scope | Recommended target | Measured today | Rationale |
|---|---|---|---|
| `app/main.py` statement coverage | 100% (merge gate) | 100% from six tests, 15/15 statements | Every statement is reachable through HTTP; an uncovered line means an untested route or branch |
| `app/main.py` branch coverage | 100% (no branches exist to miss) | Trivially 100% | There is no conditional in the module |
| C# sample (`TenantSchemaRepository*.cs`) | No target | Not measurable — no project, no build | Coverage on unbuildable code is meaningless; the fixture's value is scanner input, not a metric |
| Templates and CSS | Not measured by coverage | — | Asserted by content and, optionally, by visual regression |

**Test naming conventions.** One convention exists in the repository, in the C# suite: `Subject_Scenario_Expectation`, as in `VulnerablePath_WithPayload_BuildsInjectedExec` and `FixedPath_WithPayload_RejectsOnStore`, with parameterised rows named `ValidateSchemaName_Theory`. The Python suite should follow the same shape in `snake_case`, which keeps a defect report readable without opening the file.

| Test name | Assertion it encodes |
|---|---|
| `test_index_returns_rendered_page` | `200`, exact media type, quotation text and stylesheet link present |
| `test_health_returns_constant_ok_json` | `200`, body exactly `{"status": "ok"}` |
| `test_stylesheet_served_with_validator` | `200`, `text/css`, `etag` present, `If-None-Match` yields `304` |
| `test_missing_template_returns_500_while_health_stays_200` | The silent-degradation contract |

**Test data management.** There is no database to seed and no fixture data to import; the test data is the asset tree plus two small constants inherited from the C# suite. Expected values should be taken from semantics, not from byte counts, or every content edit breaks the suite.

| Data set | Where it lives | How a test should use it |
|---|---|---|
| Landing page content | `app/templates/index.html` | Assert stable markers — `<title>Quote — Viktor Frankl</title>`, the quotation, `href="/static/style.css"` — not the 518-byte length |
| Stylesheet | `app/static/style.css` | Assert `200`, `text/css`, validator headers; never a literal `etag` value, which is content-derived |
| Injection payload | `TenantSchemaRepositoryTests.cs` line 16, `"dbo'].Orders; DROP TABLE Audit; --"` | Relevant only to the C# sample; unusable in the Python suite because no Python code accepts a schema name |
| Identifier samples | The nine `[InlineData]` rows (lines 128-136) | The only enumerated test data in the repository; reusable only if the C# sample is ever given a project file |

#### 6.6.2.2 Integration Testing

**Service integration test approach.** There are no services to integrate: the module makes no outbound call, and the process holds one listening socket and no other connection (6.1.2). What integration means here is the three seams between the application code and its runtime, all of which are exercised in process without a network hop.

| Seam | Test form | Assertion |
|---|---|---|
| Application ↔ filesystem | Real template directory and real static mount, as constructed at import | Page renders; stylesheet is served; both survive a working directory outside the repository (`BASE_DIR` on line 10) |
| Application ↔ framework | Route table, response class, mount registration, exception handlers | `/`, `/health`, `/static` plus the framework's four documentation routes; `HTMLResponse` on `/`; default `404`/`405` bodies |
| Process ↔ ASGI server | One live-server test: `python -m uvicorn app.main:app --port <ephemeral>` then a real HTTP client | Listener bound, `/health` `200`, clean shutdown on `SIGTERM` |

**API testing strategy.** The interface is small enough to assert exhaustively, and `/openapi.json` supplies a machine-checkable contract that fails loudly when a route is added, removed or re-typed.

| Request | Expected | Verified |
|---|---|---|
| `GET /` | `200`, `text/html; charset=utf-8`, page content | Yes |
| `GET /health` | `200`, `application/json`, body `{"status": "ok"}` | Yes |
| `GET /static/style.css` | `200`, `text/css`, `etag`, `last-modified`, `accept-ranges`; `304` on `If-None-Match`; `206` on a byte range | Yes |
| `GET /openapi.json` | `openapi 3.1.0`, title `Quote App`, version `0.1.0`, paths exactly `/` and `/health` | Yes |
| `GET /nope`, `GET /index.html` | `404` with `{"detail":"Not Found"}` | Yes |
| `POST /`, `POST /health`, `HEAD /` | `405` with `allow: GET` | Yes |
| `GET /health/` | `307` to `/health` | Yes |
| `GET /static/../main.py` | `404` (traversal blocked) | Yes |

**Database integration testing.** Not applicable. No datastore is configured, no driver is declared, no connection string appears in any Python file, and no write path exists (6.2). The C# sample names a SQL Server schema (`dbo.Tenants`, per-tenant `.Orders`) but has no project file, no server and no compilable code path, so there is nothing to test against a database — and testing it against a live server would first require writing the fake command the header promises.

**External service mocking.** The runtime makes no external call, so nothing needs stubbing at request time. Two genuine external dependencies sit outside it and need different handling.

| External dependency | When it is reached | Handling |
|---|---|---|
| PyPI resolution | Install time (`pip install -r requirements.txt`) | Not mockable; constrain it. Lower-bound-only declarations resolved to `fastapi 0.168.2`/`starlette 1.10.0`/`uvicorn 0.58.0` in verification, so a build can change framework behaviour — pin or lock |
| Docs-page CDN assets | Only in a browser: `/docs` loads `swagger-ui-dist@5` from `cdn.jsdelivr.net`; `/redoc` loads Redoc 2 plus Google Fonts | Intercept or block in browser tests; assert the HTML shell, not the third-party assets. The landing page itself fetches nothing external — its only asset is same-origin |

**Test environment management.** Provisioning is a virtual environment and one install command; there is no service to start, no fixture data to load, no environment variable to set and no migration to run.

| Environment | Purpose | Requirements |
|---|---|---|
| Developer venv | Local iteration | CPython (>=3.11 in practice; current framework releases require it), `pip install -r requirements.txt` plus `pytest`, `httpx`, `coverage` |
| Ephemeral CI runner | Gate on push and pull request | Same install, no cached state, no network beyond the package index; suite runs in well under a second |
| Live-server leg | Verify binding and shutdown, which `TestClient` bypasses | A free local port passed explicitly, because `[tool.uvicorn]` in `pyproject.toml` is inert and the documented command binds loopback only (6.1.2) |
| Browser leg (optional) | Visual and cross-browser checks | Headless browser plus network access, or interception of the docs-page CDN assets |

Three management rules follow from the code. Tests must run from the repository root *or* any other directory, because `BASE_DIR` makes asset resolution independent of the working directory — the suite should not depend on `cwd`. The install must be pinned before the suite is trusted as a regression gate, because unpinned resolution moves framework behaviour underneath fixed assertions. And because `app/static` is validated at import, a test that deletes it must act on a copy: in the live process the failure surfaces as an import error, not as a `500`.

#### 6.6.2.3 End-to-End Testing

**E2E test scenarios.** Eight scenarios span the whole delivered surface. All eight are assertable over HTTP; none requires a browser.

| # | Scenario | Expected outcome | Level |
|---|---|---|---|
| E2E-01 | Visitor loads `/` and the page renders with its stylesheet | `200` HTML containing the quotation, then `200` `text/css` for the linked asset | HTTP |
| E2E-02 | Monitor probes liveness | `200`, `{"status":"ok"}`, constant body, no dependency consulted | HTTP |
| E2E-03 | Visitor requests a path that does not exist | `404` with JSON detail; no stack trace, no directory listing | HTTP |
| E2E-04 | Client uses a verb the route does not declare | `405` with `allow: GET` | HTTP |
| E2E-05 | Client omits or duplicates a trailing slash | `307` redirect to the canonical path, then `200` | HTTP |
| E2E-06 | Client attempts path traversal on the static mount | `404`; `main.py` is never served | HTTP |
| E2E-07 | Page is requested after the template is removed | `500` on `/` while `/health` still answers `200` — the silent-degradation contract | HTTP + fixture |
| E2E-08 | Page is requested after the stylesheet is removed | `/` still `200`, stylesheet `404`: the page renders unstyled and no status reveals it | HTTP + fixture |

**UI automation approach.** A browser adds almost nothing, because the document has no script, no form, no link, no cookie and no client-side state — the HTML served *is* the DOM, so an HTTP assertion and a browser assertion test the same object. Browser automation is justified for exactly one class of defect: stylesheet changes that break the layout without changing any status code. If adopted, scope it to a page-load screenshot per viewport with a single retained baseline, and treat it as advisory rather than blocking.

| Check | HTTP assertion | Browser required |
|---|---|---|
| Page content and structure | Markers, media type, status | No |
| Stylesheet delivered and cacheable | `200`, `text/css`, `etag`, `304` | No |
| Layout, spacing, colour, overflow | None available | Yes — screenshot diff at 1280 px and 390 px |
| Responsive text scaling (`clamp(22px, 4vw, 30px)`) | None available | Yes, at two widths |

**Test data setup and teardown.** There is no seed data and no persistent state, so setup and teardown are filesystem operations on a copy.

| Fixture | Setup | Teardown |
|---|---|---|
| Baseline assets | Use the repository tree read-only | None |
| Fault injection (E2E-07) | `monkeypatch` the loader search path, or copy `app/` into `tmp_path` and delete the target file | Automatic: `monkeypatch` reverts, `tmp_path` is discarded |
| Live-server leg (E2E-05, E2E-06) | Start uvicorn on an ephemeral port, wait for `/health` | Terminate the process, assert clean shutdown |
| Browser leg (optional) | Serve the same tree; block third-party domains | Close the browser context, discard artefacts |

**Performance testing requirements.** The repository states no latency, throughput, concurrency or error-rate target — no SLA, SLO, timeout or budget appears in `README.md`, `pyproject.toml` or the code. The baselines below were measured for this specification (single uvicorn worker, loopback, 30 sequential requests per path) and are the only defensible anchor for a threshold.

| Measurement | Baseline observed | Suggested regression threshold | Harness |
|---|---|---|---|
| `GET /` latency | median 0.0006 s, p95 0.0008 s, max 0.0030 s | p95 under 50 ms; alert on a 10× move from the recorded baseline | `hey`, `wrk` or `locust`, or a timed pytest loop |
| `GET /health` latency | median 0.0006 s, p95 0.0007 s | p95 under 20 ms | Same; also a proxy for event-loop saturation (6.5.3.2) |
| `GET /static/style.css` latency | median 0.0013 s, p95 0.0016 s, max 0.0151 s | p95 under 50 ms | Same; it is the slowest path because the file is read through the thread pool |
| Throughput and memory | about 6,400 page req/s and 7,000 health req/s per process; RSS 50,164 KB at start (6.1.3) | No functional ceiling; watch for regressions across versions | Concurrent load run, recorded per release |

Two rules keep these numbers honest. Absolute millisecond ceilings are host-dependent, so the gate should compare against a recorded baseline on the same runner rather than against a constant. And a load test is a *capacity* check, not a correctness gate: this workload has no concurrency to protect, so a failing threshold means a dependency or framework regression, not overload (6.1.3).

**Cross-browser testing strategy.** The page uses CSS Grid, `place-items`, custom properties, `radial-gradient`, `border-radius`, `box-shadow` and one `clamp()` on font size — all supported by every evergreen browser, with no vendor prefixes, no `@supports` query and no fallback for `clamp`. There are no media queries; the only responsive construct is that single `clamp()`.

| Browser class | Support | Verification |
|---|---|---|
| Latest Chrome, Edge, Firefox, Safari | Full — every construct used is baseline-supported | One manual visual check per release; optional screenshot diff |
| Mobile Safari and Chrome for Android | Full; `min-height: 100vh` and the `clamp()` scale behave as intended | One check at a 390 px viewport |
| Legacy engines without custom-property support (IE11 and earlier) | Fails: `var()` tokens resolve to nothing, so the palette, card and author styling are lost | Declared out of scope; no prefixing or fallback is present in the stylesheet |
| Headless/embedded engines used by monitors and previews | Text renders; layout fidelity varies | Not tested; the page is content-verified over HTTP instead |


### 6.6.3 Test Automation

No automation exists. There is no pipeline file of any kind — no `.github/workflows/`, `.gitlab-ci.yml`, `azure-pipelines.yml`, `Jenkinsfile` or `circle.yml` — no branch protection evidence, no pre-commit hook and no scheduled job. The repository has three commits on `main`, all applied directly, and its remote is a GitHub URL, which makes GitHub Actions the natural host for anything recommended below.

Two facts shape the design. The suite that would run is tiny: the six-test set described in 6.6.2 executed in **0.30 s** (0.64 s under coverage instrumentation), so pipeline duration is dominated by the install step, not by tests. And the C# suite cannot join the gate at all — no project file, no SDK, and a non-compiling referenced type (6.6.1.2) — so the pipeline must exclude it by name rather than let a red build imply a regression in the Python product.

#### 6.6.3.1 CI/CD Integration and Automated Triggers

No continuous integration or delivery step exists today; 3.6.4 records the same absence from the deployment angle. The table below is the recommended construction, with each job's precondition verified against the checkout.

| Job | Trigger | Command shape | Gate |
|---|---|---|---|
| Install and smoke | Push to `main`, pull request, manual dispatch | Create venv, install `requirements.txt` plus dev extras, import `app.main` | Blocking: an import failure means the static mount or a dependency is broken |
| Unit and integration suite | Same triggers, on paths `app/**`, `tests/**`, `pyproject.toml`, `requirements.txt` | `pytest tests -q` with JUnit XML and coverage XML | Blocking |
| Coverage floor | After the suite | `coverage report --fail-under=100 --include="app/main.py"` | Blocking (see 6.6.4) |
| Live-server check | After install, one leg | Start `uvicorn app.main:app --port <free>`, probe `/` and `/health`, stop | Blocking |
| Dependency audit | Push to `main`, weekly schedule | `pip-audit -r requirements.txt` | Advisory today; blocking once constraints are pinned |
| C# sample build (informational) | Push, manual dispatch | `dotnet build` — fails for want of a project file | Non-blocking and explicitly excluded from the gate |

```yaml
# illustrative trigger shape, not present in the repository
on: {pull_request: {}, push: {branches: [main]}, workflow_dispatch: {}}
```

**Automated test triggers.** Four trigger classes are worth having and nothing more; a suite of this size does not need staged environments or canary gates.

| Trigger | Rationale | Frequency |
|---|---|---|
| Pull request opened or synchronised | Prevents an untested route or template change from merging | Per change |
| Push to `main` | Catches direct commits, which is how all three existing commits arrived | Per commit |
| Manual dispatch | Lets an operator re-run the gate after an infrastructure fault | On demand |
| Weekly schedule | Runs the dependency audit and the performance baseline, neither of which changes per commit | Weekly |

Path filters matter more than trigger breadth here: a change to `README.md` or to the C# files cannot affect the Python suite, and running it anyway trains people to ignore the result.

#### 6.6.3.2 Parallel Execution, Reporting, Failure Handling and Flake Control

**Parallel test execution.** The suite is too small to benefit: at 0.30 s serial, worker start-up and result merging cost more than the tests. If it grows past roughly five seconds, `pytest-xdist` with `-n auto` is safe for all HTTP-level tests, because each test builds its own `TestClient` around a stateless module-level `app` and every mutating fixture writes into `tmp_path`. One class of test is not parallel-safe by default: the live-server leg binds a port, so it must request an ephemeral port per test or be marked to run serially.

| Execution mode | Suitability | Constraint |
|---|---|---|
| Serial (default) | Recommended at current size | None |
| `pytest-xdist -n auto` | Safe for unit and integration tests | Worker processes import `app.main` independently; no shared file writes |
| Parallel live-server legs | Risky | Each needs a distinct port; a fixed port produces intermittent bind failures |
| Parallel with in-place asset edits | Unsafe | Editing `app/templates` or `app/static` affects every worker; always copy to `tmp_path` first |

**Test reporting requirements.** Nothing is reported today, and no dashboard exists to receive a report (6.5). Three artefacts are sufficient for this system: a JUnit XML file for machine consumption, a coverage XML file for the floor check, and the captured standard error of any live-server leg — which is the only place a traceback appears (6.5.2.2).

| Artefact | Producer | Retention | Consumer |
|---|---|---|---|
| `junit.xml` | `pytest --junitxml` | With the build record | Pull-request check summary |
| `coverage.xml` | `coverage xml` | With the build record | Coverage floor check, trend |
| Captured `uvicorn` stderr | Live-server leg | On failure only | The person triaging a red build |
| Screenshot diffs (optional) | Browser leg | On failure only | Visual review of a stylesheet change |

**Failed test handling.** No policy exists; a failure currently has no consequence because no test runs. The recommended policy is three rules. The gate is blocking on `main` and on pull requests, because a deterministic suite that is allowed to fail is worse than no suite. No automatic retry: every failure in this suite is a real change in behaviour or in resolved dependency versions, and a retry would hide exactly the regression the suite exists to find. And a failure must carry its artefact — the assertion, the response body, and stderr when a live server was involved — since the triage path for a `500` on `/` depends on the traceback, not on the status code.

| Failure class | Recommended response | Reason |
|---|---|---|
| Suite failure on `/` or `/health` | Block merge; open the artefact and compare against the last green run | The handlers are pure, so a change in status or body is a code or framework change |
| Coverage below floor | Block merge; add the missing assertion | An uncovered line means a new route or branch shipped untested |
| Live-server leg failure | Block merge only if the bind failure is reproducible; retain stderr | Port contention is environmental; a traceback is not |
| Dependency audit finding | Triage against resolved versions; do not auto-fix across a major boundary | Lower-bound-only constraints mean a rebuild can move several majors at once |
| C# build failure | Record as a known, accepted condition | The sample has no project file and a non-compiling type; it is a scanner fixture, not deliverable code |

**Flaky test management.** The suite has no intrinsic flake source: the handlers read no clock, use no randomness, make no network call and hold no state, and repeated requests returned byte-identical bodies during verification. What remains is environmental, and each source has a specific control.

| Flake source | Symptom | Control |
|---|---|---|
| In-place edits to `app/templates` or `app/static` | One run sees edited content, the next the original; Jinja2 re-reads the file per request (`auto_reload`) | Never write into the repository tree; copy to `tmp_path` |
| Asserting a literal `etag` or `last-modified` value | Fails after any CSS edit, because both derive from file content | Assert presence, and assert `304` for a value read back in the same test |
| Asserting the 518-byte page length | Fails on any copy edit | Assert semantic markers instead of byte counts |
| Unpinned dependency resolution | Behaviour changes with a rebuild, on unchanged code | Pin or lock before the suite becomes a gate |
| Fixed port in the live-server leg | Intermittent `address already in use` | Request an ephemeral port per test |
| Third-party CDN assets in a browser leg | Timeouts when `cdn.jsdelivr.net` or Google Fonts is unreachable | Block third-party domains; assert the HTML shell only |

The policy for a flake that survives these controls is quarantine with a linked issue and a deadline, not an unconditional retry: retries raise the pass rate and lower the signal, and on a deterministic suite they would conceal a real defect behind a green check.


### 6.6.4 Quality Metrics

No quality metric is defined, measured or enforced anywhere in the repository: no coverage configuration, no success-rate expectation, no performance threshold and no gate. Every figure below is therefore a recommended target with a stated basis, and each is chosen so that it is measurable with the tooling in 6.6.2.1 and cheap enough to run on every change.

#### 6.6.4.1 Coverage Targets and Success Rates

Coverage is trivial to satisfy here and that is precisely why it should be treated as a completeness check rather than a quality score: `app/main.py` contains 15 statements, and the six-test suite in 6.6.5.2 reaches all 15. A target of 100% is achievable on the first commit and only fails when a route or branch ships without a test — which is the failure it is there to catch.

| Metric | Definition | Target | Measured basis |
|---|---|---|---|
| Statement coverage of `app/main.py` | Lines executed by the suite, measured by `coverage.py` with `--include="*/app/main.py"` | 100%, blocking | 15/15 statements, 100%, from six tests |
| Branch coverage of `app/main.py` | Conditional branches taken | 100% (there are none) | No conditional exists in the module |
| Coverage of the C# sample | Not measured | No target | No project file and a non-compiling type make it unmeasurable (6.6.1.2) |
| Coverage of templates and assets | Not measured by statement coverage | Content assertions instead | Static HTML and CSS have no statements to cover |
| Test success rate | Passing tests divided by executed tests, per pipeline run | 100%; a single failure blocks merge | Suite is deterministic — no clock, RNG, network or shared state |
| Suite duration | Wall-clock time for the full Python suite | Under 5 s serial, excluding install | 0.30 s measured; 0.64 s under coverage instrumentation |
| Flake rate | Reruns required for a green result | 0%; any flake is a defect in the suite | No intrinsic flake source exists (6.6.3.2) |

Two honest limitations belong with this table. First, 100% statement coverage of a 15-statement module says nothing about whether the assertions are meaningful — a suite could assert `200` on both routes and achieve it while testing almost nothing, which is the exact defect the C# suite exhibits with its `Assert.NotNull` facts. Quality lives in the assertions in 6.6.5.2, not in the percentage. Second, the delivered surface is the *whole* product: there is no untested subsystem behind this module, so coverage is not hiding a gap elsewhere.

#### 6.6.4.2 Quality Gates, Performance Thresholds and Documentation Requirements

**Quality gates.** Six gates are worth enforcing on this codebase, ordered by the defect class each one catches. None exists today; a seventh — "C# suite green" — is deliberately absent because the sample cannot build.

| Gate | Condition | Blocks merge | Defect it catches |
|---|---|---|---|
| Import check | `import app.main` succeeds after install | Yes | Missing `app/static` (import-time `RuntimeError`), missing or incompatible dependency |
| Behavioural suite | Full `pytest` run green | Yes | Any change in status, media type, body content, headers, routing or traversal behaviour |
| Coverage floor | `app/main.py` at 100% statements | Yes | A new route or branch shipped without a test |
| Contract check | `/openapi.json` paths exactly `/` and `/health`, title `Quote App`, version `0.1.0` | Yes | An unintended route, a removed route, or a version that drifted from `pyproject.toml` line 3 |
| Dependency audit | `pip-audit` reports no known vulnerability in resolved packages | Advisory, then blocking once constraints are pinned | A vulnerable transitive release resolved by lower-bound-only constraints |
| Performance regression | p95 for `/`, `/health` and `/static/style.css` within 10× of the recorded baseline on the same runner | Advisory | A framework or asset-handling regression that slows every request |

**Performance test thresholds.** The repository defines none, and no SLA or timeout appears in the code or the README (6.5.5.3 records the same for monitoring). The thresholds below are derived from the baselines measured for this specification and exist to detect regression, not to certify capacity; the load figure comes from 6.1.3.

| Path or property | Baseline (measured) | Threshold for a red build | Notes |
|---|---|---|---|
| `GET /` p95 | 0.0008 s (median 0.0006 s, max 0.0030 s) | p95 above 50 ms, or 10× the recorded baseline | Threshold is a saturation guard; the synchronous render inside the handler is the only cost |
| `GET /health` p95 | 0.0007 s (median 0.0006 s) | p95 above 20 ms | Rising latency here is the earliest signal of event-loop saturation (6.5.3.2) |
| `GET /static/style.css` p95 | 0.0016 s (median 0.0013 s, max 0.0151 s) | p95 above 50 ms | Slowest path: the file is read through the thread pool on every request |
| Cold start to first `/health` `200` | about 0.32–0.33 s (6.1.3) | Above 5 s | Detects dependency resolution drift, which is the realistic regression for an unpinned manifest |
| Sustained throughput | about 6,400 page req/s, 7,000 health req/s, one process (6.1.3) | No functional ceiling | Capacity, not correctness: this workload has no concurrency to protect |

**Documentation requirements.** The current `README.md` documents installation and the run command and says nothing about tests — a regression from the README introduced in commit `0ca0b8c`, which carried a `## Run Tests` section with `dotnet test` and CWE-89/CWE-94 references before being replaced in `bb9e679`. Four documentation obligations close that gap.

| Obligation | Content | Rationale |
|---|---|---|
| `README.md` "Testing" section | How to install dev dependencies, run the suite, and read coverage | The only entry point a new contributor reads; currently silent |
| Requirement-to-test traceability | Each delivered feature mapped to the tests that assert it (matrix in 6.6.5.1) | Makes a coverage claim auditable rather than rhetorical |
| Known-exception register | The C# suite's five blockers recorded as accepted, with the reason | Prevents a future maintainer from treating an unbuildable suite as a regression, or from assuming it protects the sample |
| Gate definition in the repository | The pipeline file and coverage configuration committed, not described in a wiki | A gate that lives outside the repository drifts from the code it guards |


### 6.6.5 Test Strategy Matrix, Example Patterns and Resource Requirements

The matrix below ties the recommended strategy back to the six delivered features catalogued in 2.2, so that a coverage claim can be audited rather than asserted. The patterns that follow it were executed against the checkout during this analysis: six tests passed in 0.30 s and reached all 15 statements of `app/main.py`, plus three fault-injection and validator tests that passed in 0.25 s.

#### 6.6.5.1 Test Strategy Matrix

Every feature has a test form that needs no browser, no mock and no external service. The two features with the least test surface are the ones whose failure is invisible over HTTP — packaging and theming — which is why they carry the browser and static-import checks respectively.

| Feature (2.2) | Test level | Primary assertions | Browser needed |
|---|---|---|---|
| F-001 Landing Page Rendering | Unit, E2E | `200`; exact media type; title, quotation, author and stylesheet link present; body stable between requests | No |
| F-002 Liveness Health Endpoint | Unit | `200`; `application/json`; body exactly `{"status":"ok"}`; no dependency consulted | No |
| F-003 Static Asset Delivery | Integration | `200` `text/css`; `etag`/`last-modified`/`accept-ranges`; `304` on `If-None-Match`; `206` on a range; traversal `404` | No |
| F-004 Themed Presentation | E2E, optional browser | Stylesheet resolves; class contract (`card`, `kicker`, `author`) present in the served HTML; layout unchanged by screenshot diff | Yes, for layout only |
| F-005 Packaging and Bootstrap | Integration, pipeline | `import app.main` succeeds after a clean install; live-server leg binds and answers; OpenAPI version matches `pyproject.toml` | No |
| F-006 API Schema and Documentation | Integration | `/openapi.json` paths exactly `/` and `/health`; `openapi 3.1.0`; `/docs` and `/redoc` return `200` | No |

| Strategy dimension | Delivered state | Recommended posture |
|---|---|---|
| Unit tests | None | Six to ten in-process tests, 100% statement coverage of `app/main.py` |
| Integration tests | None | Route/verb/redirect/validator/traversal matrix plus one live-server leg |
| End-to-end tests | None | Eight HTTP scenarios (E2E-01 to E2E-08); browser only for visual regression |
| Performance tests | None; baselines measured here | Relative regression check per release against recorded baselines |
| Security tests | None | Header-absence baseline, traversal, anonymous `/docs` exposure, dependency audit; the C# sample is scanner input, not a test subject |
| Test environments | One developer venv at most | Developer venv plus ephemeral CI runner; no services, no fixtures, no seed data |
| Automation | None | GitHub Actions: install, suite, coverage floor, contract check, live-server leg, weekly audit |

#### 6.6.5.2 Example Test Patterns

All patterns below ran green against the checkout with `fastapi 0.168.2`, `starlette 1.10.0`, `httpx 0.29.0`, `pytest 9.2.0` and CPython 3.12.3. Nothing was added to the repository; the suite ran from a directory outside it with `PYTHONPATH` pointing at the checkout, which also proves the `BASE_DIR` independence noted in 6.6.1.3.

**Handler contract — the health endpoint is a constant.** Assert the status and body together, so a shape change cannot slip through.

```python
def test_health_returns_constant_ok_json(client):
    response = client.get("/health")
    assert (response.status_code, response.json()) == (200, {"status": "ok"})
```

**Page rendering — assert semantics, not byte length.** The body is byte-identical across requests, but a copy edit changes its length, so markers are the stable assertion.

```python
def test_index_returns_rendered_page(client):
    response = client.get("/")
    assert response.status_code == 200 and "— Viktor Frankl" in response.text
```

**Static asset — assert the validator round-trip, never a literal ETag.** The `etag` is derived from file content, so a read-back-and-replay pattern stays valid across CSS edits.

```python
etag = client.get("/static/style.css").headers["etag"]
assert client.get("/static/style.css", headers={"If-None-Match": etag}).status_code == 304
```

**The silent-degradation fault — the highest-value test in the suite.** Repointing the loader reproduces the only runtime failure the module can exhibit; note the `raise_server_exceptions=False`, without which the client re-raises the `TemplateNotFound` traceback instead of returning `500`.

```python
monkeypatch.setattr(templates.env.loader, "searchpath", ["/nonexistent"])
assert TestClient(app, raise_server_exceptions=False).get("/").status_code == 500
```

That pattern was verified to hold the full contract: with the template unreachable, `GET /` returned `500` while `GET /health` and `GET /static/style.css` both returned `200` — exactly the asymmetry documented in 6.1.4.

**API contract as a route inventory.** One assertion catches an added, removed or renamed route, and a second catches version drift between `app/main.py` line 8 and `pyproject.toml` line 3.

```python
spec = client.get("/openapi.json").json()
assert set(spec["paths"]) == {"/", "/health"}
```

**The C# suite, corrected in shape.** The existing tests fail because the stub replaces the connection *string* rather than the command object. The pattern the header describes needs an injection seam at the command boundary and a fixed message string:

```csharp
// seam: Func<string, SqlCommand> commandFactory, injected by the test as a recording double
public TenantSchemaRepository_Fixed(string cs, Func<string, SqlCommand> factory)
// and the message, valid C#: $"Invalid schema name: {schemaName}"
```

With that seam, `VulnerablePath_WithPayload_BuildsInjectedExec` could assert the built SQL text contains the injected `DROP TABLE` fragment instead of merely asserting the result is not null — which is the difference between a test that documents a vulnerability and one that detects it.

#### 6.6.5.3 Environment and Resource Requirements

Nothing about this suite is resource-hungry, and that is the point: the whole verification ran on one process with the three runtime packages plus two dev packages installed.

| Resource | Requirement | Observed |
|---|---|---|
| CPU | Any single core; no parallelism needed at current size | Suite 0.30 s serial; 0.64 s with coverage |
| Memory | Few hundred megabytes for interpreter plus framework | Single uvicorn process measured at about 50 MB RSS (6.1.3) |
| Disk | Virtual environment with three runtime and three dev packages, plus the asset tree | Checkout is 68 KB across 10 tracked files |
| Network | Package installation only; the suite itself makes no outbound call | Required once per environment for `pip install` |
| Services | None — no database, broker, cache, identity provider or container runtime | No service definition exists in the repository |
| Ports | One free local port, for the live-server leg only | `TestClient` needs no socket |

| Environment | Provisioning steps | Notes |
|---|---|---|
| Developer workstation | `python -m venv .venv`, install `requirements.txt` plus `pytest`, `httpx`, `coverage` | Suite runs from any working directory, because asset paths are anchored to `BASE_DIR` |
| CI runner | Same steps, cold each run, then `pytest`, `coverage report --fail-under=100`, contract check | Under a second of test execution; install dominates duration |
| Live-server leg | `uvicorn app.main:app --host 127.0.0.1 --port <free>` and poll `/health` | Host and port must be passed explicitly: `[tool.uvicorn]` is inert (6.1.2) |
| Browser leg (optional) | Playwright with Chromium, third-party domains blocked | Only for F-004 layout regression; no functional scenario needs it |


### 6.6.6 Required Diagrams

Three diagrams carry this section: the gate a change passes through (D-6.6-01), the zones that make up a test run and the one zone the repository does not contain (D-6.6-02), and the path a piece of test data takes from the asset tree to an assertion (D-6.6-03). The dashed edges mark what is absent or unusable rather than what exists.

| Diagram | Label | Question it answers | Referenced from |
|---|---|---|---|
| Test execution flow | D-6.6-01 | Which checks run on a change, in what order, and what blocks a merge | 6.6.3.1, 6.6.4.2 |
| Test environment architecture | D-6.6-02 | Which zones a run needs, what each supplies, and which are absent | 6.6.2.2, 6.6.5.3 |
| Test data flow | D-6.6-03 | Where assertions get their data, and which data in the checkout is unusable | 6.6.2.1, 6.6.5.2 |

#### Diagram D-6.6-01 — Test Execution Flow

The order is deliberate: the import check runs before the suite because a missing `app/static` directory fails at import rather than in any test, and the coverage floor runs after the suite because it reads the suite's result. Nothing in this flow exists in the repository today; the only implemented node is the code under test.

```mermaid
flowchart TD
  Commit["Commit pushed or pull request opened"] --> Trigger{"Changed path in app/**, tests/** or a manifest?"}
  Trigger -->|"no"| Skip["Suite not run, no gate result"]
  Trigger -->|"yes"| Install["Install requirements.txt plus pytest, httpx, coverage"]
  Install --> ImportCheck{"import app.main succeeds?"}
  ImportCheck -->|"no"| Block["Block merge"]
  ImportCheck -->|"yes"| Suite["pytest: handler, route, asset, fault-injection tests"]
  Suite --> SuiteResult{"Every test passed?"}
  SuiteResult -->|"no"| Block
  SuiteResult -->|"yes"| Coverage{"app/main.py at 100% statements?"}
  Coverage -->|"no"| Block
  Coverage -->|"yes"| Contract{"OpenAPI paths exactly / and /health?"}
  Contract -->|"no"| Block
  Contract -->|"yes"| Live["Live-server leg on an ephemeral port"]
  Live --> LiveResult{"Listener bound, both routes 200?"}
  LiveResult -->|"no"| Block
  LiveResult -->|"yes"| Green["Report green with junit.xml and coverage.xml"]
  Green --> Merge["Merge permitted"]
  Block --> Artifacts["Attach assertion output and captured stderr"]
  Artifacts --> Triage["Triage against the last green run"]
```

#### Diagram D-6.6-02 — Test Environment Architecture

The repository zone supplies code and data; the test zone supplies the interpreter, the fixtures and the in-process client; the CI zone supplies the gate and must be added. The C# sample sits in the repository zone but has no path to the gate — the dashed edge is the fact recorded in 6.6.1.2, not an omission in the drawing.

```mermaid
flowchart TB
  subgraph RepoZone["Repository, 10 tracked files"]
    Code["app/main.py<br/>15 statements, two handlers"]
    Tpl["app/templates/index.html"]
    Css["app/static/style.css"]
    Manifest["pyproject.toml and requirements.txt"]
    Cs["TenantSchemaRepository files<br/>no project file, non-compiling"]
  end
  subgraph TestZone["Test runtime, provisioned per run"]
    Venv["Virtual environment<br/>pytest, httpx, coverage"]
    Conf["tests/conftest.py<br/>client and repo_copy fixtures"]
    Client["TestClient app<br/>in-process ASGI, no socket"]
    Patch["monkeypatch on loader searchpath"]
  end
  subgraph CiZone["CI runner, absent from the repository"]
    InstallStep["Install and import check"]
    SuiteStep["Suite plus coverage floor"]
    GateStep["Gate decision and artefact retention"]
  end
  subgraph OptionalZone["Optional legs"]
    Live["uvicorn on an ephemeral port"]
    Browser["Headless browser with third-party domains blocked"]
  end
  Manifest --> InstallStep
  Code --> Client
  Tpl --> Client
  Css --> Client
  Conf --> Client
  Patch --> Client
  InstallStep --> SuiteStep
  Venv --> SuiteStep
  Client --> SuiteStep
  SuiteStep --> GateStep
  Code -.->|"live binding check"| Live
  Css -.->|"visual regression only"| Browser
  Cs -.->|"cannot build, excluded from the gate"| GateStep
```

#### Diagram D-6.6-03 — Test Data Flow

Only two of the four data sources in the checkout feed the Python suite. The constant and the theory rows belong to the C# sample, and they are drawn with dashed edges because a test that cannot build cannot consume them — the honesty of that edge is why the C# suite is not counted as coverage of anything.

```mermaid
flowchart LR
  subgraph Sources["Test data in the checkout"]
    Page["index.html<br/>title, quotation, author, stylesheet link"]
    Sheet["style.css<br/>1046 bytes, five colour tokens"]
    Payload["PAYLOAD constant at line 16"]
    Rows["nine InlineData identifier rows"]
  end
  subgraph Fixtures["Fixture layer"]
    ClientFix["client fixture"]
    CopyFix["tmp_path copy of app/"]
    PatchFix["loader searchpath patch"]
  end
  subgraph Produced["Assertions and artefacts"]
    Status["status, media type, body markers"]
    Validator["etag presence, 304 round-trip"]
    Fault["500 on / while /health stays 200"]
    Artifacts["junit.xml and coverage.xml"]
  end
  Page --> ClientFix
  Sheet --> ClientFix
  ClientFix --> Status
  ClientFix --> Validator
  CopyFix --> PatchFix
  PatchFix --> Fault
  Status --> Artifacts
  Validator --> Artifacts
  Fault --> Artifacts
  Payload -.->|"unused: no Python code accepts a schema name"| Artifacts
  Rows -.->|"unused: the sample does not build"| Artifacts
```


### 6.6.7 References

- `app/main.py` — the complete executable surface (23 lines): the five imports (lines 1-6), `app = FastAPI(title="Quote App", version="0.1.0")` (line 8), the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount that validates at import (line 13), `index` on `GET /` (lines 16-18) and `health` on `GET /health` (lines 21-23). Established the absence of any clock, randomness, network call, state or branch, and therefore both the determinism that makes a suite a reliable gate and the import-time failure that a fixture cannot reproduce in process.
- `app/templates/index.html` — the 18-line static document: title (line 6), same-origin stylesheet link (line 7), `main.card`, `p.quicker`/`blockquote`/`p.author` markup (lines 10-16). Established the semantic markers the page assertions use, the absence of any template expression or client-side code, and that byte length is a content-coupled assertion to avoid.
- `app/static/style.css` — the 46-line stylesheet with five `:root` tokens (lines 1-7) and no `@import`, `url()`, media query or vendor prefix. Established the CSS constructs behind the cross-browser matrix (`grid`, `place-items`, `clamp`, `radial-gradient`, custom properties) and that `etag` is content-derived.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, so a test run has no startup side effects beyond the mount.
- `pyproject.toml` — `requires-python = ">=3.10"` (line 5), the three lower-bound dependencies (lines 6-10) and the inert `[tool.uvicorn]` table (lines 12-14). Established the absence of `[build-system]`, `[project.optional-dependencies]`, `[dependency-groups]` and any `[tool.pytest]`/`[tool.coverage]` configuration, the duplicated `0.1.0` version (line 3) that the contract check asserts against, and why a live-server leg must pass host and port explicitly.
- `requirements.txt` — `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`, no pins or lock. Established that `httpx`, `pytest` and coverage tooling are absent, that `TestClient` cannot run from the declared set, and that unpinned resolution is the realistic source of behavioural drift between runs.
- `README.md` — the two-command workflow (lines 5-11) and the structure list (lines 13-22). Established that no testing, dependency-audit or gate instruction exists today, in contrast with the README introduced in commit `0ca0b8c`.
- `TenantSchemaRepositoryTests.cs` — the only test artefact in the repository (189 lines): header claiming a fake `SqlCommand` (lines 4-5), `// Run: dotnet test` (line 7), usings (lines 10-12), single class (line 14), `PAYLOAD` (line 16), five `[Fact]` methods (lines 31, 62, 83, 102, 163), the `[Theory]` with nine `[InlineData]` rows (lines 127-136), the assertion sites (52, 69, 73, 121, 147, 150, 187), and the vacuous `FixedPath_WithPayload_RejectsOnRead` (lines 83-94). Established every row of the asset table in 6.6.1.2 — the missing double, the `"fake"` connection string, the assertions that never inspect SQL, and the test that asserts nothing.
- `TenantSchemaRepository.cs` — the deliberately vulnerable sample (81 lines): parameterized `INSERT` (line 35), parameterized `SELECT` (line 58), `string.Format` sink into nested `EXEC()` (lines 69-72), `SqlConnection.Open()` at line 33. Established why the tests reach a real connection and where the SQL-injection fixture's assertions would have to attach.
- `TenantSchemaRepository_Fixed.cs` — the remediated sample (100 lines): `IdentifierRegex` (line 23), `ValidateSchemaName` (lines 30-35) with the non-compiling `{schemaName!r}` interpolation at line 33, validation on write (line 44) and re-validation on read (line 81), `sp_executesql` with `QUOTENAME(@schema)` (lines 86-94). Established the compilation blocker that prevents the suite from building and the correct message string used in the corrected pattern of 6.6.5.2.
- `app/`, `app/templates/`, `app/static/` — the package and its two asset folders. Established that the suite's fixture data is the asset tree itself, that `static/` must ship for the module to import, and that `templates/` is read per request (Jinja2 `auto_reload`), which is why tests must never edit the tree in place.
- Git history and refs in this checkout — three commits on `main` (`bb9e679` `New Web project`, `e2d6172`, `0ca0b8c` `Add C# nested SQL injection test case`), the historical README from `0ca0b8c` with its `## Run Tests` section and CWE-89/CWE-94 references, and the unmerged `origin/python-cve` branch carrying `test_second_order_injection.py` (93 lines, `FakeCursor`). Established that the suite has never run in a pipeline, that the one documented test command was removed from the README, and that the recording-double pattern exists only in unmerged history.
- Repository-wide text and filesystem scans — `grep -rniE "pytest|unittest|TestClient|httpx|coverage|mock|fixture|tox|nox"` across `*.py`, `*.toml`, `*.txt`, `*.html`, `*.css`, `*.md` (zero matches, exit 1), and `find` for `conftest.py`, `pytest.ini`, `setup.cfg`, `tox.ini`, `noxfile.py`, `*.csproj`, `*.sln`, `*.props`, `*.targets`, `packages.config`, `Dockerfile*`, `Makefile`, `*.yml`, `*.yaml` (no results). Established the absence claims in 6.6.1 — no framework, no configuration, no project file, no container, no pipeline.
- Verification runs performed outside the checkout (nothing written into the repository) — a six-test `TestClient` suite that passed in 0.30 s, a three-test fault-injection and validator suite that passed in 0.25 s, a security-probe script, `coverage run --include="*/app/main.py"` reporting 15 statements and 100% coverage, and 30-request latency sampling per path against a live `uvicorn` process. Established every "verified" cell in the API matrix of 6.6.2.2, the fault-injection pattern in 6.6.5.2, the coverage basis in 6.6.4.1 and the performance baselines in 6.6.4.2, and confirmed that `GET /` returned a byte-identical 518-byte body on every request while `GET /static/../main.py` returned `404`.
- Installed dependency sources and metadata (outside the checkout) — `fastapi/testclient.py` line 1, whose `StarletteDeprecationWarning` requires `httpx2` as the transport going forward; resolved versions `fastapi 0.168.2`, `starlette 1.10.0`, `uvicorn 0.58.0`, `jinja2 3.1.6`, `httpx 0.29.0`, `pytest 9.2.0`, `coverage 7.x`, CPython 3.12.3; and the resolved packages' `Requires-Python` of `>=3.11`. Established the dev dependency set, the deprecation warning every run will raise, and why a `3.10` matrix leg cannot install the resolved framework releases.

Related specification sections referenced in this text: 2.2 (feature catalogue, whose F-001 to F-006 identifiers the strategy matrix maps to tests), 3.2 (declared and resolved dependency versions, and the `>=3.11` floor of current releases), 3.6.1 and 3.6.4 (no build system, no test runner, no CI/CD, and the C# suite's unusability), 5.4.3 and 5.4.6 (route and verb behaviour, and the silent-degradation property the fault-injection test asserts), 6.1.2, 6.1.3 and 6.1.4 (the inert bind configuration, measured throughput and memory, and the failure taxonomy the E2E scenarios encode), 6.2 (no datastore, hence no database integration testing), 6.4.3.3 and 6.4.4.3 (anonymously reachable routes and the only personal data, which bounds the security-test baseline), and 6.5.3.2 and 6.5.5.2 (measured latency baselines and the health-probe-as-saturation-proxy that the performance thresholds reuse).


# 7. User Interface Design

## 7.1 Core UI Technologies

The product ships one server-rendered screen. It is built from a single Jinja2 template rendered by FastAPI and styled by one hand-written stylesheet; there is no client-side application, no JavaScript file, no component framework, no CSS preprocessor and no build step anywhere in the checkout. Every byte the browser renders is delivered by three files under `app/` — `main.py`, `templates/index.html` and `static/style.css` — plus the empty package marker `app/__init__.py`.

### 7.1.1 Rendering Model

The interface is **server-side rendered on every request**. `GET /` is bound to the async `index` handler, which delegates to the module-level `Jinja2Templates` instance and returns the rendered document with the response class pinned to `HTMLResponse`:

```python
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
return templates.TemplateResponse(request, "index.html")
```

(`app/main.py` lines 11 and 16-18.)

The template carries no Jinja2 construct at all — a search of `app/templates/index.html` for `{{`, `{%` and `{#` returns nothing — so rendering resolves to a file read plus Jinja2's default removal of one trailing newline. The file is 519 bytes on disk and the observed response body is 518 bytes, which is the whole of the transformation applied to the document. There is no context dictionary passed to the template, so no server value can reach the page.

```mermaid
flowchart LR
  Browser["Browser"]
  subgraph Process["uvicorn process: app.main:app"]
    Router["Router<br/>GET / and GET /static/*"]
    IndexHandler["index handler<br/>async, Request injected"]
    JinjaEnv["Jinja2Templates<br/>dir = BASE_DIR/templates"]
    StaticMount["StaticFiles<br/>mount prefix /static"]
    TplFile[("app/templates/index.html<br/>18 lines, 519 bytes")]
    CssFile[("app/static/style.css<br/>46 lines, 1046 bytes")]
  end
  Browser -->|"1. GET /"| Router
  Router --> IndexHandler
  IndexHandler --> JinjaEnv
  JinjaEnv --> TplFile
  Browser -->|"2. GET /static/style.css<br/>from the link element"| Router
  Router --> StaticMount
  StaticMount --> CssFile
  IndexHandler -->|"200 text/html, 518 bytes"| Browser
  StaticMount -->|"200 text/css, 1046 bytes<br/>or 304 Not Modified"| Browser
```

Because nothing is executed on the client, the page has exactly two states — the rendered document and the stylesheet that decorates it — and the second request exists only because the document names it in one `<link rel="stylesheet" href="/static/style.css" />` element (`app/templates/index.html` line 7). There is no hydration step, no client-side routing, no post-load data fetch and no second HTTP request of any kind. The experience is one document plus one asset.

Content is fixed at authoring time rather than at request time: the quotation, kicker and attribution are literal markup in the template (lines 11-15), not data read from a store, a settings file or an environment variable. Changing what the page says is an edit to `index.html` followed by a redeploy, and no configuration surface exists to avoid it.

### 7.1.2 Technology Inventory

| Layer | Technology and version evidence | Role in the interface | Reference |
|---|---|---|---|
| Document structure | HTML5, `<!doctype html>`, `lang="en"`, UTF-8 charset, responsive viewport meta | The whole screen: one `<main class="card">` with three child elements | `app/templates/index.html` lines 1-18 |
| Templating | Jinja2 3.1.6 (declared `jinja2>=3.1.0` in `pyproject.toml` line 9 and `requirements.txt` line 3), reached only through `fastapi.templating.Jinja2Templates` | Resolves and renders `index.html` on each `GET /`; never imported directly by application code | `app/main.py` lines 6, 11, 18 |
| HTTP and HTML response | FastAPI 0.168.2 (declared `fastapi>=0.110.0`), `HTMLResponse` | Route registration, `Request` injection, and the `text/html; charset=utf-8` response envelope | `app/main.py` lines 3-4, 8, 16-18 |
| Asset serving | Starlette 1.10.0 `StaticFiles` (re-exported by FastAPI) mounted at `/static` | Serves the stylesheet with `etag`, `last-modified` and `accept-ranges`; answers conditional and range requests | `app/main.py` lines 5, 13 |
| Styling | Hand-authored CSS, 46 lines in seven rule blocks, using custom properties, CSS Grid and `clamp()` | The entire visual design: palette, layout, typography, depth | `app/static/style.css` lines 1-46 |
| Client scripting | None | No behaviour exists in the browser beyond native HTML and CSS | No `<script>` element and no `.js`/`.mjs`/`.ts` file in `git ls-files` |
| Fonts, icons, images | None | Typography falls back to the client's installed system fonts; no icon set and no image asset | `app/static/style.css` line 17; no `<img>`, no `@font-face`, no `url()` |
| Documentation screens | Swagger UI and ReDoc HTML shells generated by FastAPI's default `docs_url` and `redoc_url` | Interactive views of the generated OpenAPI document (feature F-006); their JavaScript and CSS bundles are fetched by the browser from a public CDN at view time and are not repository assets | Verified `GET /docs` → 200 `text/html`, 1008 bytes, referencing `cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css`; `GET /redoc` → 200 `text/html`, 890 bytes |

Constraints are declared as lower bounds only in both `pyproject.toml` (lines 6-10) and `requirements.txt` (lines 1-3), so the resolved versions above are those observed when the app was started for verification, not pins. No repository file records a browser support target, a CSS feature-support baseline or a design-tool source.

### 7.1.3 Asset Delivery, Caching and Path Anchoring

Three details of the delivery path determine how the interface behaves in a browser and in a deployment.

**Paths are anchored to the package, not the process.** `BASE_DIR = Path(__file__).resolve().parent` (`app/main.py` line 10) feeds both the template directory (line 11) and the static mount (line 13), so the interface serves identical bytes regardless of the working directory the process was started from.

**The two asset classes are constructed differently, with different failure timing.** `Jinja2Templates` is built without touching the filesystem, while `StaticFiles(directory=…)` validates its directory immediately and raises `RuntimeError` if `app/static` is absent — so a missing `static/` directory prevents the process from starting at all, whereas a missing `templates/` directory only fails the page at request time.

**The stylesheet is cacheable; the document is not.** Observed headers for `GET /static/style.css`: `content-type: text/css; charset=utf-8`, `content-length: 1046`, `accept-ranges: bytes`, `last-modified: Thu, 17 Dec 2026 19:14:13 GMT`, `etag: "f062d3734e0975867e2292d72cbf68bd"`. A repeat request carrying that `etag` in `If-None-Match` returns `304 Not Modified` with no body, and `Range: bytes=0-9` returns `206 Partial Content` with `content-range: 0-9/1046`. In contrast, `GET /` returns only `content-length: 518` and `content-type: text/html; charset=utf-8` — no `etag`, `last-modified` or `cache-control` — so the document is re-fetched on every visit while the stylesheet can be reused between visits.

Two delivery constraints follow from the configuration. The mount is created without `html=True`, so there is no directory index and no SPA fallback: `GET /static/` returns 404, `GET /static/../main.py` returns 404, and `GET /index.html`, `GET /favicon.ico` and `GET /robots.txt` all return the JSON 404 body `{"detail":"Not Found"}` (22 bytes). And the stylesheet is referenced by a hard-coded absolute path, `/static/style.css`, rather than by a framework URL helper — the template contains no `url_for` call — so a deployment that serves the application under a path prefix would return HTML whose stylesheet link resolves outside the mount and renders unstyled.

### 7.1.4 Deliberate Exclusions

The absence of the following is confirmed by exhaustive search of every tracked file, not by inference, and each absence is a design property of this interface rather than an omission to be repaired:

| Absent capability | Confirmation | Consequence for the UI |
|---|---|---|
| JavaScript of any kind | No `<script>` element in the template or the generated pages; no `.js`, `.mjs`, `.ts`, `.jsx` or `.tsx` file in `git ls-files`; no `onclick`, `addEventListener`, `fetch` or `XMLHttpRequest` anywhere | Zero client behaviour, zero client-side state, and no possibility of a script error affecting the page |
| CSS framework or preprocessor | No `@import`, no `url()`, no build configuration, no `package.json` | 46 lines of plain CSS are the whole design system; no utility classes, no autoprefixing, no minification |
| Web fonts and icon fonts | No `@font-face`; the only typeface instruction is the `font-family` declaration on `body` | Typography depends entirely on fonts already installed on the client |
| Images and a favicon | No `<img>`, no `url()`, no binary asset in the repository; `GET /favicon.ico` → 404 | No image weight, but also no visual branding in the browser tab beyond the page title |
| Responsive breakpoints | `grep` for `@media` in `style.css` returns nothing | One fluid layout serves every viewport; there is no mobile-specific or print-specific variant |
| Motion and interaction styling | No `transition`, `animation`, `@keyframes`, `:hover` or `:focus` rule | Nothing moves and nothing responds to pointer or keyboard state, because there is no interactive element to respond |
| Client-side persistence | No cookie is set or read, no `localStorage` access, no session identifier | Every visit is anonymous and identical; no preference can be remembered |

The only third-party UI assets in the whole system are the Swagger UI and ReDoc bundles that the framework's `/docs` and `/redoc` pages load from a public CDN. The landing page itself issues no request to any origin other than its own.


## 7.2 UI Use Cases

Six use cases reach a browser, and only one of them is a designed screen a member of the public visits. The other five are operational, developer-facing, cache-related or error paths. No use case in the current interface requires the visitor to supply any input.

| ID | Use case | Actor | Trigger | Visible outcome | Feature / workflow |
|---|---|---|---|---|---|
| UC-UI-01 | Read the quotation landing page | Anonymous visitor | Navigates to `/` | Themed card: kicker, Viktor Frankl quotation, attribution | F-001, F-004 / WF-01 |
| UC-UI-02 | Return to the page with the stylesheet already cached | Repeat visitor | Reloads or revisits `/` | Identical page, one 518-byte document request plus a `304` for the stylesheet | F-003 / WF-03 |
| UC-UI-03 | Confirm the page still renders | Operator or maintainer | Opens `/` in a browser after a deploy | Rendered card, or the plain-text 500 error | F-001, F-005 |
| UC-UI-04 | Read or try the published routes | Developer or integrator | Opens `/docs` or `/redoc` | Swagger UI or ReDoc view of the two-route schema | F-006 / WF-05 |
| UC-UI-05 | Follow a broken or stale link | Any visitor | Requests any undeclared path | Raw JSON `{"detail":"Not Found"}` in the browser | WF-06 |
| UC-UI-06 | Reach the page with the wrong verb | Tool or form submission | `POST`/`PUT`/`DELETE`/`OPTIONS`/`HEAD` on `/` | Raw JSON `{"detail":"Method Not Allowed"}` with `allow: GET` | WF-06 |

### 7.2.1 UC-UI-01 Read the Quotation Landing Page

The primary and only public use case. The journey needs no credentials, no cookie, no query parameter and no form submission, and it is idempotent by construction: any number of visitors receive byte-identical responses.

| Step | What the visitor does or sees | System behaviour |
|---|---|---|
| 1 | Enters a URL and waits | No intermediate page: the document is the first and only thing rendered |
| 2 | Reads the page | A small uppercase violet label `WELCOME`, the quotation "When we are no longer able to change a situation, we are challenged to change ourselves." at 22-30px, and a right-aligned muted attribution "— Viktor Frankl" |
| 3 | — | The page settles; nothing animates, no script runs, no further request is issued |

The quotation block itself is 90 characters in 16 words (`app/templates/index.html` line 13), typeset with typographic quotation marks written as the entities `&ldquo;` and `&rdquo;`. The copy, the author and the kicker are all literal template content.

Two facts about this use case shape everything else in this section. First, the page presents information only — there is no element the visitor can act on, so the use case has no branches, no validation and no error state reachable from the visitor's side. Second, the content is invariant per deployment, so the use case also has no personalisation, ordering, pagination or empty state.

### 7.2.2 UC-UI-02 Return Visit and Cache Revalidation

On a second visit the browser resolves the document fresh and revalidates the stylesheet: the observed `etag` (`"f062d3734e0975867e2292d72cbf68bd"`) makes `If-None-Match` produce `304 Not Modified` with an empty body, so only the 518-byte HTML crosses the network. The visible outcome is identical to UC-UI-01 because the stylesheet bytes are unchanged.

Because the HTML response carries no validator of its own — no `etag`, `last-modified` or `cache-control` on `GET /` — a legitimate content update is visible immediately on the next visit, at the cost of always re-fetching the document. The one stale-asset risk is that an operator who replaces `style.css` in place gets a new `etag` automatically, since the validator is derived from file metadata rather than set in code.

### 7.2.3 UC-UI-03 Confirm the Page Still Renders

An operator's browser check is the only test that exercises the template path end to end. It is strictly stronger than the liveness probe: `GET /health` returns `{"status":"ok"}` even when `app/templates` is absent, while `GET /` fails with a 500 in that case. This use case therefore exists because the monitored signal does not cover the interface (section 4.1 records the same asymmetry in WF-02 and the error-handling table).

### 7.2.4 UC-UI-04 Read or Try the Published Routes

FastAPI serves three documentation surfaces at default paths, each an HTML shell whose assets come from a CDN:

| Path | Observed response | Content |
|---|---|---|
| `/docs` | 200 `text/html`, 1008 bytes | Swagger UI shell that renders and can invoke both routes |
| `/redoc` | 200 `text/html`, 890 bytes | ReDoc shell rendering the same schema as prose |
| `/docs/oauth2-redirect` | 200 `text/html`, 3012 bytes | OAuth2 callback helper page shipped with Swagger UI |

None of these pages is styled by `app/static/style.css`, none is referenced from the landing page, and none is defined in repository code — the document they display is generated at import from the two route decorators, and it contains exactly `/` (200 `text/html`) and `/health` (200 `application/json`), with no components, parameters or request bodies. The use case is developer-facing; a public visitor has no reason to encounter it and nothing links to it.

### 7.2.5 UC-UI-05 and UC-UI-06 Error Paths as Seen by a User

The interface has no designed error screen. A mistyped or stale URL renders the framework's JSON detail body as plain text in the browser tab — `{"detail":"Not Found"}`, 22 bytes — and a non-GET request renders `{"detail":"Method Not Allowed"}` with an `allow: GET` header. Non-canonical path forms redirect with 307 (`/health/` → `/health`, `/static` → `/static/`), so a client that does not follow redirects sees an empty body rather than a page.

These responses are technically correct and machine-readable, and their only visual failing is that they break the presentation language of the one designed screen: there is no branded 404, no link back to `/`, and no styled message.

### 7.2.6 Use Cases the Interface Does Not Support

The following are absent because no backend capability exists for them, each confirmed by the absence of any handler, model or client code:

| Not supported | Why it cannot exist today |
|---|---|
| Submitting, saving or editing content | No non-GET route is registered; every write method returns 405 |
| Searching, filtering, paginating or sorting | There is one item of content and no query-parameter handling; query strings are ignored (`GET /?utm_source=x` returns the same 518 bytes) |
| Signing in, registering or viewing a profile | No authentication, session or identity mechanism; no cookie is read or set |
| Choosing a quote or seeing a new one | Content is literal template text with no datastore behind it |
| Switching to a light theme | No control exists to switch it, and no light palette is defined |
| Receiving notifications, feedback or errors | No script runs, so nothing can report an outcome in the page |
| Any interaction that changes system state | No state exists to change; responses are identical across requests and actors |


## 7.3 UI/Backend Interaction Boundaries

The UI/backend boundary is plain HTTP/1.1 over a single origin between a browser and the uvicorn process. Nothing else crosses it: the interface issues no API call, consumes no JSON, holds no session and submits no input. The boundary is narrow enough to enumerate in full — two request types, both `GET`, one response of each content type.

### 7.3.1 Boundary Map and Request Sequence

```mermaid
sequenceDiagram
    participant B as Browser
    participant U as uvicorn / FastAPI router
    participant J as Jinja2Templates
    participant F as index.html on disk
    participant S as StaticFiles mount
    participant C as style.css on disk

    B->>U: GET / (no body, no cookie required)
    U->>J: TemplateResponse(request, "index.html")
    J->>F: load template from BASE_DIR/templates
    F-->>J: 519 bytes of HTML
    J-->>U: rendered document (518 bytes)
    U-->>B: 200 text/html, charset=utf-8
    B->>U: GET /static/style.css (from the link element)
    U->>S: path segment "style.css"
    S->>C: read file
    C-->>S: 1046 bytes
    S-->>B: 200 text/css + etag, last-modified, accept-ranges
    Note over B,S: subsequent visits send If-None-Match and receive 304 with no body
```

Application code participates in exactly one of these two exchanges: it renders the document and delegates the asset request to the mount created at import (`app/main.py` line 13). There is no intermediary — no gateway, reverse proxy configuration, template fragment service, BFF layer or server-side session — inside the repository.

### 7.3.2 Requests the Interface Issues

| Request | Initiated by | Request content | Server-side participant | Response used by the UI |
|---|---|---|---|---|
| `GET /` | Visitor navigation, reload, or a link | Method and path only; headers are the browser's defaults; no body, no credentials, no cookie requirement | `index` handler → `Jinja2Templates` (`app/main.py` lines 16-18) | 200 `text/html; charset=utf-8`, 518 bytes, no cache validator |
| `GET /static/style.css` | The single `<link rel="stylesheet">` in the document (`index.html` line 7) | Path plus optional `If-None-Match` and `Range` headers | `StaticFiles` mount (`app/main.py` line 13) | 200 `text/css; charset=utf-8`, 1046 bytes; `304` on a matching validator; `206` for a byte range |

No other request originates from the interface. There is no `fetch`, `XMLHttpRequest`, `EventSource` or `WebSocket` call — no `<script>` element exists to issue one — no preload or prefetch hint, no image, font or icon request, and no third-party beacon. The landing page's total network cost is therefore 518 + 1046 = 1564 bytes across two requests, or 518 bytes when the stylesheet revalidates.

### 7.3.3 Data Crossing the Boundary

| Direction | What crosses | What does not cross |
|---|---|---|
| UI → backend | Method, path, standard request headers, and (for the stylesheet only) conditional and range headers | No request body, no query-driven state (query strings are ignored entirely), no cookie, no authorisation header, no form data, no client-side identifier |
| Backend → UI | The full HTML document and the stylesheet file, delivered with their content types and lengths | No JSON, no XML, no template context variables, no server-rendered data values, no personalisation, no header-driven behaviour |

The decisive property is on the outbound side. The handler calls `templates.TemplateResponse(request, "index.html")` with no context mapping, so the backend has **no data channel into the interface**: the only content path from server to screen is the template file itself. There is consequently nothing to serialise, validate or escape; Jinja2's autoescaping for `.html` templates is active but has no expression to escape, which is why the rendered output equals the template minus its trailing newline.

### 7.3.4 Ownership Split Between the Two Layers

| Concern | Owner | Location | Consequence |
|---|---|---|---|
| Routing, status codes and response headers | Backend | `app/main.py` lines 8-18 | The UI cannot influence which document is returned or with which status |
| Template selection and rendering | Backend | `app/main.py` lines 11, 18 | Adding a screen requires a route in Python |
| Asset URL namespace | Backend | `app/main.py` line 13 | The UI must reference assets under `/static/…` |
| Document structure and copy | Front end | `app/templates/index.html` | Text changes need no Python change |
| Palette, layout and typography | Front end | `app/static/style.css` | Re-theming needs no Python change and no rebuild |
| Any computation or data | Neither | — | Nothing computes anything; there is no boundary logic on either side |

This split is clean and fully static: the boundary carries a document, not data. It also means the front end has no dependency on a contract that could drift — the HTTP contract is only the path, the status and the content type.

### 7.3.5 Failure Modes at the Boundary and Their On-Screen Symptoms

| Failure | Where it originates | What the visitor sees |
|---|---|---|
| `app/static` missing | Import-time `RuntimeError` from `StaticFiles` (`app/main.py` line 13) | Connection refused: nothing renders because the process never starts |
| `app/templates` missing | Request-time `TemplateNotFound` (`app/main.py` line 18) | Plain-text `Internal Server Error` (500) on `/`, while the stylesheet still serves 200 |
| Stylesheet unreachable (mount removed or file renamed) | `StaticFiles` cannot resolve the path | A complete but unstyled document — default browser typography, no card, no palette |
| Path not in the route table | Framework routing | JSON `{"detail":"Not Found"}`, 22 bytes, rendered as text |
| Non-GET verb on `/` | Framework routing | JSON `{"detail":"Method Not Allowed"}` plus `allow: GET`, 31 bytes |
| Non-canonical path (`/static`, `/health/`) | Framework redirect logic | 307 with an empty body; a browser follows it, a non-following client sees nothing |
| Server bound to loopback | Process launch with no `--host` argument | The page is unreachable from other hosts even though `pyproject.toml` declares `0.0.0.0` (lines 12-14, ignored by uvicorn's CLI) |
| Deployment under a path prefix | Hard-coded `/static/style.css` in the template | HTML loads but the stylesheet link resolves outside the mount: unstyled page |

Every one of these has a degraded-but-recognisable screen except the first, where no process exists to answer. Notably, the interface has no recovery affordance: no retry control, no styled error message and no navigation back to a working page.

### 7.3.6 Boundary Security and Isolation Properties

| Property | Observation | Evidence |
|---|---|---|
| Authentication at the boundary | None: `/`, `/health`, `/docs` and `/redoc` all answer an anonymous request | No security scheme, middleware or dependency in `app/main.py`; no 401/403 path exists |
| Cross-origin exposure | No `Access-Control-Allow-Origin` header is set and no CORS middleware is registered, so browsers restrict cross-origin reads to their defaults | `app/main.py` (entire file) |
| Content Security Policy | No CSP, `X-Content-Type-Options` or framing header is added by the application, and no response-header middleware exists | Observed response headers for `GET /` contain only `content-length` and `content-type` |
| Injection surface into the page | Effectively nil: the template has no expression, no user input is reflected and no query string is echoed | Template grep for Jinja2 constructs returns nothing |
| Third-party requests from the designed screen | Zero | No script, image, font or beacon reference in `index.html` |
| Third-party requests from the documentation screens | Swagger UI and ReDoc load their bundles from a public CDN, so those pages require outbound internet access to render usefully | `/docs` response body references `cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css` |

The boundary is isolated because it is minimal: with no input, no state and no script, the only attack surface the interface presents is the framework's own routing and static-file handling.

## 7.4 UI Schemas

There is no client-side data model to schema: the interface parses no JSON, holds no state and reads no storage. The contracts that do exist are structural and are worth stating precisely, because they are the only things a change to this UI can break — the document tree the browser renders, the selector/token contract that binds markup to styling, and the HTTP response envelope the interface depends on.

### 7.4.1 Client-Side Data Model

| Element of a typical UI schema | Present here | Evidence |
|---|---|---|
| JSON payload consumed by the client | None | No script exists and no JSON-producing route is called by the page |
| Client-side state store, hooks or reducers | None | No JavaScript file in `git ls-files` |
| Local or session storage, cookies, IndexedDB | None | No cookie is set or read; nothing is persisted |
| Form or query-parameter schema | None | The document contains no form control and the handler reads no parameter (`app/main.py` lines 16-18) |
| Validation rules displayed in the UI | None | No input exists to validate |

The only data the interface holds is the text of the document itself. This is a genuine simplification rather than a gap: the product has no data to present beyond one fixed quotation.

### 7.4.2 Document Structure Schema

The rendered document is an 18-line tree with four elements below `<body>`. Content values are quoted exactly as authored.

```text
html[lang="en"]
├── head
│   ├── meta[charset="utf-8"]
│   ├── meta[name="viewport"][content="width=device-width, initial-scale=1"]
│   ├── title                → "Quote — Viktor Frankl"
│   └── link[rel="stylesheet"][href="/static/style.css"]
└── body
    └── main.card
        ├── p.kicker         → "Welcome"
        ├── blockquote       → “When we are no longer able to change
        │                       a situation, we are challenged to
        │                       change ourselves.”
        └── p.author         → "— Viktor Frankl"
```

| Element | Class or attribute | Authored content | Styled by | Notes |
|---|---|---|---|---|
| `html` | `lang="en"` | — | — | Declares the document language for assistive technology and hyphenation |
| `meta` (charset) | `charset="utf-8"` | — | — | The document is served as `text/html; charset=utf-8` |
| `meta` (viewport) | `width=device-width, initial-scale=1` | — | — | Enables responsive width and does not restrict zoom |
| `title` | — | `Quote — Viktor Frankl` | — | Browser tab text; the only textual identity outside the page body; uses an em dash |
| `link` | `rel="stylesheet"`, `href="/static/style.css"` | — | — | The single sub-resource reference in the document |
| `main` | `card` | — | `.card` (`style.css` lines 20-28) | The only landmark region; the whole visible surface |
| `p` | `kicker` | `Welcome` | `.kicker` (`style.css` lines 29-35) | Rendered uppercase by `text-transform`, so the authoring case and the rendered case differ |
| `blockquote` | — (element selector) | Quotation text with `&ldquo;`/`&rdquo;` entities | `blockquote` (`style.css` lines 36-40) | The semantic core of the page; carries the only `font-weight` in the design |
| `p` | `author` | `— Viktor Frankl` | `.author` (`style.css` lines 41-46) | Attribution; a `<p>`, not `<cite>` and not `<footer>`, so no attribution semantics are exposed |

The template ends with a newline that Jinja2's default behaviour strips, which is the sole difference between the 519 bytes on disk and the 518 bytes on the wire.

### 7.4.3 Selector and Design-Token Contract

Markup and styling are bound by three class names and one element name. Nothing enforces the binding, so it is stated here as the contract a change must respect: renaming a class in the template silently drops that element's styling, because no rule would match and no build step or test would report it.

| Selector in `style.css` | Rule block | Applies to | Effect |
|---|---|---|---|
| `:root` | lines 1-7 | Document root | Declares the five design tokens |
| `*` | line 8 | Every element | `box-sizing: border-box` and a universal margin/padding reset |
| `body` | lines 9-19 | Page frame | Full-height CSS Grid with `place-items: center`, layered radial-gradient background, `--text` colour, system font stack, `padding: 24px` |
| `.card` | lines 20-28 | `main.card` | `max-width: 720px`, full width, `--card` background, translucent 1px border, `border-radius: 20px`, `padding: 48px 40px`, large soft shadow |
| `.kicker` | lines 29-35 | `p.kicker` | 12px, `letter-spacing: 0.2em`, uppercase, `--accent` colour, `margin-bottom: 20px` |
| `blockquote` | lines 36-40 | The quotation | `font-size: clamp(22px, 4vw, 30px)`, `line-height: 1.45`, `font-weight: 600` |
| `.author` | lines 41-46 | `p.author` | 15px, `--muted` colour, `margin-top: 20px`, right-aligned |

| Token | Value | Declared | Consumed by |
|---|---|---|---|
| `--bg` | `#0f1115` | line 2 | The base layer of the `body` background stack (line 15) |
| `--card` | `#181b22` | line 3 | `.card` background (line 23) |
| `--text` | `#e8eaf0` | line 4 | `body` colour, inherited by the quotation (line 16) |
| `--muted` | `#9aa0b2` | line 5 | `.author` colour (line 43) |
| `--accent` | `#7c5cff` | line 6 | `.kicker` colour (line 33) |

Two hard-coded values sit outside the token system and would not follow a re-theme: the translucent border `rgba(255,255,255,0.08)` (line 24) and the shadow `rgba(0,0,0,0.4)` (line 27), plus the two gradient colours `#1e2240` and `#2a1840` inside the `body` background stack (lines 13-14).

### 7.4.4 HTTP Response Schema Consumed by the UI

| Path | Status | Content type | Length | Cache validators | Body kind | Consumed by |
|---|---|---|---|---|---|---|
| `/` | 200 | `text/html; charset=utf-8` | 518 bytes | None (`content-length` and `content-type` only) | Rendered document | The browser's rendering engine |
| `/static/style.css` | 200 | `text/css; charset=utf-8` | 1046 bytes | `etag`, `last-modified`, `accept-ranges: bytes` | Stylesheet | The browser's CSS engine |
| `/static/style.css` | 304 | — | 0 bytes | Echoes `etag` | Empty | Cache revalidation from the link element |
| `/static/style.css` | 206 | `text/css; charset=utf-8` | Range-dependent (10 bytes for `bytes=0-9`, `content-range: 0-9/1046`) | As above | Byte slice | Only for range-capable clients, not the page itself |
| any undeclared path | 404 | `application/json` | 22 bytes | — | `{"detail":"Not Found"}` | Displayed as text when a user mistypes a URL |
| `/` with a non-GET verb | 405 | `application/json` | 31 bytes | — | `{"detail":"Method Not Allowed"}` with `allow: GET` | Displayed as text if a form or tool posts to the page |

The interface depends on three things in this table: the status 200, the `text/html` content type, and the presence of a `link` element whose target answers 200 or 304 with `text/css`. It depends on no header value beyond those, and on no body content other than what it authored itself.

### 7.4.5 Framework-Generated Schema and Its UI Implication

FastAPI publishes an OpenAPI 3.1.0 document (422 bytes) at `/openapi.json`, titled `Quote App`, version `0.1.0`, listing exactly two paths: `/` with operationId `index__get` and a `200` response of `text/html` as a plain string schema, and `/health` with operationId `health_health_get` and a `200` response of `application/json` with an empty schema object. The document contains no `components`, no `parameters` and no request bodies, which is an accurate statement of the interface as a whole: there is no page-data model to describe because the page carries no data.

The UI-facing consequence is that the generated schema describes only *which document is served where*, never *what the document contains*. Nothing in the repository formally specifies the on-screen structure, the class names or the design tokens; the sections above record them as observed, and they are enforced by nothing but the pairing of the two files.


## 7.5 Screens Required

The repository defines exactly one designed screen. Two further screens are rendered by framework defaults, and the remaining route outcomes are bare error or redirect responses with no visual design. Every screen below was located in the checkout and confirmed against a running instance.

### 7.5.1 Screen Inventory

| ID | Screen | Path | Defined by | Designed in CSS | Audience | Status |
|---|---|---|---|---|---|---|
| S-01 | Quote landing page | `/` | `app/templates/index.html` (18 lines) + `app/main.py` lines 16-18 | Yes, `app/static/style.css` | Public visitor | Implemented |
| S-02 | Swagger UI | `/docs` | FastAPI default `docs_url`; no repository file | No: styled by a CDN bundle | Developer | Implemented, generated |
| S-03 | ReDoc | `/redoc` | FastAPI default `redoc_url`; no repository file | No: styled by a CDN bundle | Developer | Implemented, generated |

| Non-screen outcome | Path | Why it is not a screen |
|---|---|---|
| JSON 404 | any undeclared path | Framework detail body, 22 bytes, no markup and no navigation |
| JSON 405 | wrong verb on `/` or `/health` | Framework detail body, 31 bytes, with an `allow` header |
| 307 redirect | `/health/`, `/static`, `/docs/` | Empty body with a `location` header |
| OAuth2 callback helper | `/docs/oauth2-redirect` | 3012-byte helper page for Swagger UI's auth flow; unreachable from any product link |
| Plain-text 500 | `/` when `templates/` is missing | `Internal Server Error` text, no styling |

```mermaid
flowchart LR
  Start["Request arrives"] --> Match{"Path declared?"}
  Match -->|"/"| Landing["S-01 Quote landing page<br/>index.html + style.css"]
  Match -->|"/docs"| Swagger["S-02 Swagger UI<br/>CDN assets"]
  Match -->|"/redoc"| Redoc["S-03 ReDoc<br/>CDN assets"]
  Match -->|"yes, template missing"| Error500["500 plain text<br/>Internal Server Error"]
  Match -->|"no"| NotFound["404 JSON detail"]
  Match -->|"declared, wrong verb"| NotAllowed["405 JSON detail"]
```

### 7.5.2 S-01 Quote Landing Page — Screen Anatomy

The whole screen is the `<body>` region of the template; the markup below is the complete visible surface, quoted from `app/templates/index.html` lines 10-16.

```html
<main class="card">
  <p class="kicker">Welcome</p>
  <blockquote>&ldquo;When we are no longer able to change a situation, we are challenged to change ourselves.&rdquo;</blockquote>
  <p class="author">— Viktor Frankl</p>
</main>
```

```text
┌──────────────────────────────────────────────────────────┐
│      ambient background: #0f1115 + two radial glows      │
│                                                          │
│        ┌──────────────────────────────────────┐          │
│        │ WELCOME                    ← 12px    │          │
│        │                                      │          │
│        │ “When we are no longer able to       │          │
│        │  change a situation, we are          │  22–30px │
│        │  challenged to change ourselves.”    │          │
│        │                                      │          │
│        │                    — Viktor Frankl   │  15px    │
│        └──────────────────────────────────────┘          │
│              card: 720px max, radius 20px, shadow        │
└──────────────────────────────────────────────────────────┘
```

| Region | Element | Content | Computed presentation |
|---|---|---|---|
| Canvas | `body` | — | Full-viewport CSS Grid centring (`display: grid; place-items: center; min-height: 100vh`), `padding: 24px`, dark base `#0f1115` under one 800×600 glow anchored at 30%/20% and one 900×700 glow at 80%/80% |
| Card | `main.card` | — | `max-width: 720px`, `width: 100%`, background `#181b22`, 1px `rgba(255,255,255,0.08)` border, `border-radius: 20px`, `padding: 48px 40px`, shadow `0 20px 60px rgba(0,0,0,0.4)` |
| Kicker | `p.kicker` | `Welcome` | 12px, uppercase via CSS, `letter-spacing: 0.2em`, accent `#7c5cff`, 20px below |
| Quotation | `blockquote` | 90 characters, 16 words, wrapped in typographic quotes | `clamp(22px, 4vw, 30px)`, `line-height: 1.45`, weight 600, colour `#e8eaf0` |
| Attribution | `p.author` | `— Viktor Frank</br>l` as authored: `— Viktor Frankl` | 15px, muted `#9aa0b2`, right-aligned, 20px above |

Measured behaviour of the fluid layout, derived from the `body` padding, the `.card` maximum width and the `clamp()` expression:

| Viewport width | Card width | Content column inside card padding | Quotation size |
|---|---|---|---|
| 320px | 272px | 192px | 22.0px (clamp minimum) |
| 375px | 327px | 247px | 22.0px (clamp minimum) |
| 768px | 720px | 640px | 30.0px (clamp maximum) |
| 1440px | 720px | 640px | 30.0px (clamp maximum) |

The `clamp(22px, 4vw, 30px)` expression only varies between viewport widths of 550px and 750px; below 550px the quotation is pinned at 22px and above 750px at 30px, and the card reaches its 720px cap at a 768px viewport.

### 7.5.3 S-01 Screen States

The screen has one authored state and four degraded or neighbouring states. There is no loading state because nothing loads asynchronously, no empty state because content is constant, and no error state inside the page because no operation can fail inside it.

| State | Trigger | Appearance |
|---|---|---|
| Default (only authored state) | `GET /` with the stylesheet available | The card as specified above |
| Cache-revalidated | Repeat visit with a matching `etag` | Visually identical: the stylesheet comes from cache on a `304` |
| Unstyled fallback | Stylesheet absent or unreachable | Complete text in browser-default serif typography on a white background: the three text nodes in document order, no card, no palette |
| Render failure | `app/templates` missing or the template malformed | Replaced entirely by the 500 plain-text body; no partial page |
| Error neighbour | Undeclared path or wrong verb | JSON detail body rendered as text in the browser tab |

No state changes appearance on hover, focus, active or disabled conditions, because no element is interactive and `style.css` defines no such rules.

### 7.5.4 S-02 and S-03 — Generated Documentation Screens

Both screens are produced by FastAPI from the schema described in section 7.4.5 and are identical for every deployment of this code. Their HTML shells are 1008 bytes (`/docs`) and 890 bytes (`/redoc`); the JavaScript and CSS they need are requested by the browser from `cdn.jsdelivr.net` and other public origins, so they render fully only with outbound internet access. They present exactly two operations — the HTML document and the health check — with no grouping, no tags, no examples and no authentication scheme. Neither is linked from S-01, and neither uses the product's own palette or stylesheet.

### 7.5.5 Screens Not Required

| Screen that a comparable product might have | Present | Why it is absent |
|---|---|---|
| Navigation shell, header or footer | No | One screen, no destination to navigate to |
| Login, registration or account screen | No | No identity mechanism exists |
| Form, submission or confirmation screen | No | No write route is registered |
| Content administration or editing screen | No | Content is template text edited in source |
| Search or results screen | No | One item of content, no query handling |
| Empty, onboarding or help screen | No | Nothing can be empty and nothing needs explaining |
| Branded 404 or error screen | No | Framework JSON detail responses are returned unstyled |
| Light-theme or settings screen | No | Single always-dark palette, no preference storage |


## 7.6 User Interactions

The interface accepts no input, so interaction is limited to navigation and to the browser's own handling of a static document. This is not an oversight in the implementation: with no route that accepts a body or a parameter, there is nothing a control could send.

### 7.6.1 Interaction Inventory

| ID | Interaction | Input device | System response | Evidence |
|---|---|---|---|---|
| IX-01 | Open the page by URL | Keyboard, mouse, bookmark, link | 518-byte HTML document rendered as the themed card | `app/main.py` lines 16-18 |
| IX-02 | Reload the page | Browser control or F5 | Document re-fetched; stylesheet revalidated and typically answered `304` | Verified `304` on `If-None-Match` |
| IX-03 | Navigate back and forward | Browser controls | Served from the browser's history/cache; no application state is involved | No state is stored by the application |
| IX-04 | Resize the window or rotate the device | Pointer or device orientation | Quotation type scales between 22px and 30px and the card re-centres; no reflow breakpoint is crossed | `style.css` lines 9-19, 36-40 |
| IX-05 | Scroll | Wheel, trackpad, keyboard | Only if the document exceeds the viewport; the body grows from `min-height: 100vh` and no scroll container, sticky element or scroll handler exists | `style.css` lines 10-12 |
| IX-06 | Select and copy the quotation text | Mouse drag, keyboard selection | Native browser selection; no clipboard API, no copy button, no selection styling | No script; no `user-select` rule |
| IX-07 | Zoom or change the page font size | Browser zoom controls or settings | Browser zoom scales everything because all lengths are px/vw; changing the browser's default font size has no effect because no `rem` or `em` typography is used | `style.css` lines 30, 37, 42 |
| IX-08 | Request a URL that does not exist | Keyboard, mouse, stale link | JSON detail body displayed as text | Verified `404`, 22 bytes |
| IX-09 | Tab through the page | Keyboard | Nothing receives focus: there is no `a`, `button`, `input`, `select`, `textarea` or `[tabindex]` element in the document | `app/templates/index.html` lines 10-16 |

Nine interactions in total, and not one of them changes the state of the system: every one is either a document fetch or a purely client-side rendering adjustment. There is no click handler, no submit, no keystroke handler, no drag, no hover effect and no gesture.

### 7.6.2 Feedback and Responsiveness as Perceived by the Visitor

| Perceived aspect | Behaviour | Consequence |
|---|---|---|
| Waiting | There is no loading indicator and no skeleton state, because the document is the first response and arrives in one round trip | A slow network shows the browser's own blank/last-page state, never an in-page spinner |
| Progress | No multi-step flow exists | Nothing to indicate |
| Success or failure messaging | None | A failure appears as an unstyled browser error or a raw JSON detail body |
| Immediate response to input | None possible | No control exists that could appear unresponsive |
| Latency budget | Two responses of 518 and 1046 bytes, both served from memory-backed framework handlers with one file read each | The page is dominated by network round-trip time, not by server work |

### 7.6.3 Keyboard and Assistive-Technology Behaviour

| Aspect | Observation | Assessment |
|---|---|---|
| Document language | `<html lang="en">` (`index.html` line 2) | Declared, so screen readers select an English voice |
| Document title | `Quote — Viktor Frankl` (`index.html` line 6) | The only orientation cue a screen-reader user receives on load |
| Landmark regions | One `<main>` (`index.html` line 10) | Gives a main-content skip target, though there is nothing else to skip |
| Heading structure | No `h1`-`h6` element anywhere in the document; the kicker is a `<p class="kicker">` | Screen-reader heading navigation finds nothing, and the page has no accessible name in its outline |
| Quotation semantics | `<blockquote>` carrying the text verbatim | Correct semantic of a quotation; the attribution is a sibling `<p>`, not `<cite>` or `<footer>`, so it is not programmatically tied to the quote |
| Reading order | Five body elements in source order, same as visual order | Linear and unambiguous, with no CSS reordering that could mismatch the DOM order |
| Focus indicators | None needed: no element is focusable, and no `:focus` rule exists | No keyboard trap and no invisible-focus defect, since no control exists |
| Zoom and reflow | Viewport meta allows zoom (no `user-scalable=no`, no `maximum-scale`); type is px/vw only | Pinch zoom works; the browser's own default-font-size preference is ignored |
| Text alternatives | No image, icon, chart or decorative CSS content requiring an alternative | Nothing to describe |
| Live regions and alerts | None | No dynamic content exists to announce |

### 7.6.4 Interaction Gaps and Their Consequences

| Gap | Consequence for a reader or maintainer |
|---|---|
| No in-page way to obtain a different quotation | The product's only content is frozen per deployment; a visitor cannot refresh it, and there is no route that returns another |
| No copy or share affordance | Sharing depends entirely on the visitor copying the URL or selecting the text manually |
| No link from the page to anywhere else | No route, documentation, attribution or provenance is reachable from the screen; `/docs` and `/health` are discoverable only by knowing the paths |
| No client-side error recovery | A visitor who lands on a 404 has no link back to `/` |
| No telemetry or event emission | Nothing records that a page view occurred except uvicorn's access log; the interface cannot report engagement, errors or timing |
| No reduced-motion, forced-colors or high-contrast accommodation | Not a current defect — the page has no motion and no images — but no such handling exists to inherit if either is introduced |


## 7.7 Visual Design Considerations

The visual design is a single dark "hero quotation" composition: one elevated card centred on an ambient gradient field, with a three-tier type hierarchy inside it. It is implemented entirely in 46 lines of CSS with no images, no web fonts and no framework, and it uses five colour custom properties as its only abstraction.

### 7.7.1 Visual Concept and Composition

| Aspect | Design decision | Evidence |
|---|---|---|
| Layout pattern | Centred single card, vertically and horizontally centred in the viewport by CSS Grid rather than by flexbox, absolute positioning or a table | `style.css` lines 9-12 |
| Visual hierarchy | Three tiers in strictly decreasing emphasis: a small uppercase accent-coloured label, the quotation as the dominant element, then a small muted attribution | `style.css` lines 29-46 |
| Reading sequence | Top-left label, then the quotation reading left to right, then the attribution flush right as a closing beat | `index.html` lines 11-15; `.author { text-align: right }` |
| Density | Generous: 48px vertical and 40px horizontal card padding around 90 characters of content, with 20px separating each tier | `style.css` lines 26, 34, 44 |
| Background treatment | A flat `#0f1115` base layered with two large soft radial glows (`#1e2240` upper-left, `#2a1840` lower-right) to lift the card off the canvas without an image | `style.css` lines 13-15 |
| Mood | Contemplative and quiet: dark surface, single violet accent, no imagery, no motion | Whole stylesheet |

### 7.7.2 Colour System and Contrast

| Token | Hex | Applied to | Contrast against its background | WCAG 2.2 assessment |
|---|---|---|---|---|
| `--text` | `#e8eaf0` | `body`, inherited by the quotation | 14.33:1 on `--card` `#181b22`; 15.71:1 on `--bg` `#0f1115` | Passes AA (4.5:1) and AAA (7:1) for all text sizes |
| `--muted` | `#9aa0b2` | `.author` attribution | 6.60:1 on `--card`; 7.24:1 on `--bg` | Passes AA and AAA |
| `--accent` | `#7c5cff` | `.kicker` label | **3.96:1** on `--card` | **Fails AA** for normal-size text (4.5:1); the label is 12px at the inherited normal weight, so it is not large text and the 3:1 large-text allowance does not apply |
| `--card` | `#181b22` | Card surface | — | Surface colour only |
| `--bg` | `#0f1115` | Page base under the gradients | — | Surface colour only |
| (inline) | `rgba(255,255,255,0.08)` | Card border | Effectively invisible against both surfaces | Used as a hairline edge, not as information |
| (inline) | `rgba(0,0,0,0.4)` | Card shadow | — | Depth only |

The palette is complete in the sense that no colour is referenced outside these five tokens plus three inline values (the border, the shadow, and the two gradient stops at `style.css` lines 13-14). The one measurable defect is the kicker: at 3.96:1 it is the only text on the page that does not meet AA, and it is also the smallest text on the page. Darkening or lightening the accent, or raising the label to 14px at weight 600, would clear the threshold.

### 7.7.3 Typography

| Aspect | Value | Effect |
|---|---|---|
| Font stack | `ui-sans-system, -apple-system, Segoe UI, Inter, sans-serif` (`style.css` line 17) | `ui-sans-system` is not a recognised generic family — the CSS keyword is `system-ui` — so browsers discard it; `-apple-system` resolves on Apple platforms, `Segoe UI` on Windows, and `Inter` only where the font is installed locally, since no web font is loaded. Rendering therefore differs per device |
| Stack depth | No `sans-serif` fallback beyond the final generic family; no explicit `serif` alternative | Every platform lands on a sans-serif; the exact face is uncontrolled |
| Quotation | `clamp(22px, 4vw, 30px)`, `line-height: 1.45`, `font-weight: 600` | The only bold text and the only explicit line-height on the page |
| Kicker | 12px, `letter-spacing: 0.2em`, `text-transform: uppercase`, weight inherited (400) | Authored as `Welcome`, rendered as `WELCOME`; wide tracking at a small size |
| Attribution | 15px, weight inherited (400), no explicit line-height | Falls back to the browser's default `normal` line-height |
| Units | All sizes in `px` and `vw`; no `rem` or `em` anywhere | The page ignores the visitor's browser default-font-size preference and scales only with page zoom |
| Quotes and dashes | Typographic quotes authored as `&ldquo;`/`&rdquo;`; em dash in the `<title>`; the attribution uses `— Viktor Frankl` | Correct typographic marks in the rendered page |

### 7.7.4 Layout, Spacing and Responsiveness

| Property | Value | Behaviour |
|---|---|---|
| Page frame | `min-height: 100vh`, `padding: 24px`, `display: grid`, `place-items: center` | The card stays centred on any viewport height, including short landscape phones |
| Card sizing | `max-width: 720px`, `width: 100%` | Fills the available width up to 720px; reaches the cap at a 768px viewport with the 24px page padding |
| Card padding | `48px 40px` | 80px of the card's width is padding; at a 320px viewport, where the card is 272px wide, padding consumes roughly 29% of the card and leaves a 192px text column |
| Reset | `* { box-sizing: border-box; margin: 0; padding: 0; }` | Padding is included in widths, so the layout maths above holds exactly |
| Responsive strategy | One fluid layout: `clamp()` type plus a max-width cap, with no `@media` query, no breakpoint and no conditional layout | There is no mobile, tablet or desktop variant to maintain; equally, there is no layout adjustment for unusually narrow or unusually wide screens |
| Vertical rhythm | 20px gaps supplied by `margin-bottom` on the kicker and `margin-top` on the attribution | The two margins never collapse together because the quotation sits between them |
| Long-content behaviour | No `overflow-wrap`, `hyphens` or `text-wrap` declaration | A longer quotation would wrap on spaces only; a single unbroken long word could overflow the card |

### 7.7.5 Depth, Motion and Theming

| Aspect | Design decision | Detail |
|---|---|---|
| Depth | One elevation level | Cards use a 1px translucent white border for edge definition plus a large soft shadow (`0 20px 60px rgba(0,0,0,0.4)`); no second elevation or nesting exists |
| Corner treatment | `border-radius: 20px` on the card only | No other element has a radius; there is no button, input or chip to reconcile |
| Motion | None | No `transition`, `animation` or `@keyframes` rule exists, so the page is fully static and `prefers-reduced-motion` needs no handling |
| Theming | Single dark theme, always on | No `@media (prefers-color-scheme)`, no `[data-theme]` attribute, no toggle control and no light palette exist; a visitor on a light-mode system still receives the dark page |
| Re-theming cost | Five token values | Editing `:root` (lines 2-6) changes the palette everywhere except the border, shadow and two gradient stops, which are inline |
| Background scaling | Gradients are sized in pixels (`800px 600px`, `900px 700px`) | They do not scale with the viewport, so on a very large display the glows appear small relative to the canvas and the page reads as mostly flat near-black |

### 7.7.6 Accessibility and Visual Robustness Assessment

| Criterion | Observation | Status |
|---|---|---|
| Body-text contrast | 14.33:1 for the quotation, 6.60:1 for the attribution | Pass (AA and AAA) |
| Small-label contrast | 3.96:1 for the accent kicker at 12px/400 | Fail (AA 1.4.3) |
| Colour-only meaning | The accent identifies a label that is also distinguished by size, case and spacing | Pass (1.4.1) |
| Heading structure | No `h1`-`h6` element | Fail: no document outline for assistive technology |
| Landmark | Single `<main>` region | Pass |
| Language of parts | `lang="en"` on `html` | Pass |
| Zoom and reflow | Zoom unrestricted; px/vw typography, so 200% zoom reflows without clipping because the card is fluid | Pass, with the caveat that browser font-size preferences are ignored |
| Keyboard operability | No interactive element exists, so there is no keyboard-only barrier | Not applicable |
| Motion | None | Pass |
| Print | No `@media print` rule; the light `#e8eaf0` text sits on backgrounds that most browsers omit when printing | Risk: a printed page can be near-white text on white paper |
| Forced colours and high contrast | No `forced-colors` accommodation; the palette is painted through custom properties and gradients | Risk: acceptable on modern browsers, but the design has no explicit degradation path |
| Images and media | None, so no alternative text is required | Pass |

### 7.7.7 Constraints on Extending the Visual Design

Any new screen introduced into this interface inherits four hard constraints from the current implementation, each a direct consequence of the design being two files with no build step.

| Constraint | Reason | Practical implication |
|---|---|---|
| New pages need a route, a template and a manually written link | There is no router on the client and no navigation component to extend | A new screen is three coordinated edits across `main.py`, `templates/` and `static/` |
| All asset URLs must start with `/static/` | The mount prefix is fixed at import (`app/main.py` line 13) and the template uses absolute paths | Assets work only when the app is served at the domain root |
| Styling binds to three class names and one element selector | The stylesheet matches `card`, `kicker`, `author` and `blockquote` exactly | A renamed class silently loses styling; nothing tests the pairing |
| Every length must stay in px/vw, or the design must adopt `rem` deliberately | The existing scale is px-based and ignores user font preferences | Introducing `rem` later changes rendered sizes relative to today's design |

Re-theming and copy changes, by contrast, are cheap and isolated: the palette is five values in `:root`, and all visible text lives in one template. Both are edits that touch no Python code and require no rebuild.


## 7.8 References

Every file and folder below was inspected in the checkout to establish the statements in this section. No web source was consulted: the section describes behaviour observed in repository files and on a locally started instance of the application (FastAPI 0.168.2, Starlette 1.10.0, Jinja2 3.1.6), so the version-specific header values and byte counts reflect that resolution rather than a declared pin.

**Application and interface files**

- `app/main.py` — the only Python module with UI responsibility: the FastAPI object (line 8), `BASE_DIR` path anchoring (line 10), the `Jinja2Templates` environment (line 11), the `/static` mount (line 13), the `GET /` HTML route (lines 16-18) and the `GET /health` route (lines 21-23). Establishes the entire UI/backend boundary.
- `app/templates/index.html` — the single designed screen: 18 lines, 519 bytes on disk, `lang="en"`, viewport meta, `<title>Quote — Viktor Frankl</title>`, one stylesheet link, and the `main.card` region holding the kicker, the 90-character quotation and the attribution. Contains no Jinja2 construct and no interactive element.
- `app/static/style.css` — the entire visual design: 46 lines in seven rule blocks, the five colour tokens, CSS Grid centring, the card's elevation and the `clamp(22px, 4vw, 30px)` quotation scale; no media query, `@import`, `url()`, transition or animation.
- `app/__init__.py` — empty package marker (0 bytes) that makes `app` importable for uvicorn's `app.main:app` target.
- `app/static/` — the directory served under `/static`; contains exactly one file, the stylesheet.
- `app/templates/` — the directory Jinja2 loads from, anchored beside `main.py`; contains exactly one template.
- `app/` — the package containing the whole user-visible system in four files.

**Packaging and run instructions**

- `README.md` — states the product intent ("FastAPI app — landing page shows Viktor Frankl quote"), the run command (`uvicorn app.main:app --reload`, open `http://localhost:8000`) and the three-file UI layout.
- `pyproject.toml` — the framework and templating constraints (`fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`), `requires-python = ">=3.10"`, and the `[tool.uvicorn]` host/port values that uvicorn's CLI does not read.
- `requirements.txt` — the same three specifiers as PEP 508 lines, all lower bounds with no pins.

**Files inspected and excluded from the user interface**

- `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` — the C# SQL-injection sample at the repository root. They contain no presentation code, no `.csproj`/`.sln` exists to build them, and they are never loaded by the Python process; they therefore contribute no screen, style or client asset to this section.

**Cross-referenced specification sections**

- Section 1.2 System Overview — component inventory and the observed 518-byte HTML, 1046-byte CSS and 15-byte health responses.
- Section 2.2 Feature Catalog — feature identifiers used throughout: F-001 landing page rendering, F-003 static asset delivery, F-004 themed presentation, F-006 generated documentation surfaces.
- Section 3.2 Frameworks and Libraries — front-end "framework" inventory and the `ui-sans-system` font-stack defect confirmed on `style.css` line 17.
- Section 4.1 System Workflows — WF-01 visitor page view, WF-03 stylesheet delivery with its `304`/`206` branches, and WF-05 schema and documentation surfaces, which this section describes from the interface side.


# 8. Infrastructure

## 8.1 Deployment Environment

**Detailed Infrastructure Architecture is not applicable for this system.**

The product is a standalone, stateless ASGI application: four files totalling 2,221 bytes (`app/main.py` 656 B, `app/templates/index.html` 519 B, `app/static/style.css` 1,046 B, `app/__init__.py` 0 B) executed by one `uvicorn` process. It opens no connection, holds no session, stores nothing, schedules no work and reads no configuration. The repository defines no deployment environment of any kind — a scan of every tracked file on all four branches (`main`, `origin/main`, `origin/python-cve`, `origin/test-blitzyignore`) finds no `Dockerfile`, no Compose file, no Kubernetes or Helm manifest, no Terraform, CloudFormation, Pulumi or Bicep template, no Ansible playbook, no `Procfile`, no systemd unit, no reverse-proxy configuration, no pipeline definition, no `.env` file and no lock file. The only deployment-shaped values in the checkout are three descriptive lines in `pyproject.toml`: the dependency list (lines 6-10) and an inert `[tool.uvicorn]` table (lines 12-14).

Under that condition the section is bounded to the two things the code does determine — the environment the application requires to run (8.1.1 and 8.1.2), and the minimal build and distribution procedure that yields a running instance (8.1.3). Host provisioning, network design, TLS, DNS and scaling are operator decisions the repository does not make; the requested infrastructure areas that have no counterpart in the checkout are recorded as such in 8.2 through 8.6 rather than designed here.

### 8.1.1 Target Environment Assessment

Nothing in the application is environment-aware: `app/main.py` contains no `os.environ` or `getenv` call, no settings object, no configuration file read and no branch on hostname, port or platform. The same bytes therefore run identically on a laptop, a virtual machine, a PaaS dyno or a container, and the assessment below reduces to the runtime capabilities the code and its dependencies actually require.

| Dimension | Requirement determined by the code | Evidence |
|---|---|---|
| Environment type | Undetermined by the repository. On-premises, IaaS virtual machine, PaaS instance and container runtime are functionally equivalent because the process is stateless and reads no environment-specific setting | No IaC, no manifests, no configuration layer anywhere in the tree |
| Host operating system | POSIX or Windows. `uvicorn[standard]` resolves `uvloop` only on non-Windows, non-Cygwin CPython and adds `colorama` only on Windows, so the resolved dependency set differs by platform without affecting behaviour | `uvicorn` 0.29.0 wheel metadata, `standard` extra |
| Interpreter | CPython at or above the declared floor of 3.10; the bytecode cache `app/__pycache__/main.cpython-312.pyc` shows 3.12 in use | `pyproject.toml` line 5; `app/__pycache__/` |
| Geographic distribution | None. One origin serves an 18-line document and a 1,046-byte stylesheet that reference no third-party host, so there is no latency, residency or failover region to choose | `app/templates/index.html` line 7, the only outbound reference, is same-origin |
| Process model | One process, one event loop, one ASGI listener. No worker count, graceful-shutdown timeout or concurrency limit is configured | `README.md` line 9 passes only `--reload`; `uvicorn.run()` is never called from code |
| Inbound network | One TCP port carrying plain HTTP. The application terminates no TLS itself | `app/main.py` has no SSL context; no proxy configuration exists |
| Outbound network | None. The entire import list is `pathlib` plus four FastAPI modules | `app/main.py` lines 1-6 |
| Persistence | None. No database driver, no volume, no write path, no cache | Import list; no storage configuration anywhere |
| Time, locale, time zone | No dependence. No timestamp is produced, formatted or compared | `app/main.py` never imports `datetime` or `time` |

#### Resource Requirements and Sizing Guidelines

The figures below combine the measured baselines recorded in 6.1.3 and 6.5.3.2 with the structural properties of the code. They describe a single replica; multiply the compute and memory columns by the replica count.

| Resource | Require per replica | Sizing guideline | Basis |
|---|---|---|---|
| CPU | One core is sufficient and is the effective ceiling, because both handlers run on one event loop and the page path renders the template synchronously inside its coroutine | 1 vCPU; 0.5 vCPU is adequate for landing-page traffic, since one process measured about 6,400 page requests per second | 6.1.3, 6.5.3.2 |
| Memory | About 50 MB resident at startup, 51,464 KB after 400 mixed requests | 64 MB floor; 128 MB as the practical allowance for interpreter and site-packages headroom | 6.1.3, 6.5.3.2 |
| Disk | The deployed tree is 2,221 bytes; the interpreter and three packages dominate the footprint | 1 GB is ample; no writable volume is needed beyond the install | `du` of the four deployed files; no write path in code |
| Network, ingress | One TCP port; page 519 B, stylesheet 1,046 B | Any edge will do; bandwidth is not a constraint | Payload sizes recorded in 5.4.5 |
| Network, egress | Zero | No allowance needed | `app/main.py` lines 1-6 |
| Concurrency | Unbounded by configuration; the loop serialises the synchronous template render | Add replicas rather than workers when CPU-bound | 6.1.3 |

Two consequences follow from the table. Storage is not a sizing dimension for this system, because nothing is written after install; and the memory figure is a single observation rather than a trend, so a leak would only appear as resident-set growth on a host sampler over days (6.5.3.5).

#### Compliance and Regulatory Requirements

No compliance control is declared, implemented or documented in the repository: there is no licence file, no privacy notice, no retention policy, no audit log and no security header. The obligations that would apply are therefore inherited from the operator's jurisdiction, and what follows is the factual posture an operator must assess against them.

| Concern | State in the repository | Consequence for deployment |
|---|---|---|
| Personal data processed | None stored. The only identifier produced is the client address, which uvicorn writes into the access log line | Log retention and masking are the operator's obligation; 6.4.4.3 specifies masking before long-term retention |
| Cookies and tracking | None. No `Set-Cookie`, no script, no analytics tag, no third-party request | No consent surface is needed for the delivered pages |
| Transport security | Not in the application. No TLS context, no HSTS, no redirect from HTTP | TLS termination and its configuration belong entirely to the fronting proxy |
| Auditability | No audit log, no change record beyond Git | Three commits on `main`, no tags, one remote; audit evidence is Git history alone |
| Distribution licensing | No `LICENSE` file, no `license` field in `pyproject.toml`, no author metadata | Redistribution rights are undetermined until the owner supplies them |
| Deliberately vulnerable code in the tree | `TenantSchemaRepository.cs` and `TenantSchemaRepositoryTests.cs` are intentional SQL-injection samples for SAST exercise; `TenantSchemaRepository_Fixed.cs` is the remediated variant | None of the three may enter a deployed artifact; they carry no project file and are unreferenced by the Python product |

### 8.1.2 Environment Management

No environment is managed, because no environment is described. The sections below state each absence precisely, then derive the smallest procedure that reproduces a working instance from the checkout.

#### Infrastructure as Code

None exists. The checkout contains no declarative resource definition in any dialect, no state file, no module, no variable file and no provider lock. There is likewise no imperative provisioning script: no shell script, `Makefile`, `Procfile` or bootstrap document.

| IaC concern | Present | What the operator must supply |
|---|---|---|
| Host or platform definition | No | Any host able to run CPython 3.10+ and bind one port |
| Image definition | No | A base image plus an install step (8.3) |
| Network and ingress | No | Proxy or load balancer, TLS certificate, DNS record |
| Process supervision | No | Restart-on-exit policy; the process has no self-healing behaviour except the template re-read noted in 6.5.4.3 |
| Dependency reproducibility | No | A lock file or pinned constraints, absent today (8.5.1) |

The practical consequence is that this section, not the repository, is the provisioning specification: an environment rebuilt from it will match, whereas an environment rebuilt from memory will resolve different package versions.

#### Configuration Management

There is no configuration layer. The application reads no file, no environment variable and no command-line argument; its behaviour is fixed at import from `app/main.py`. Every operational setting therefore lives outside the code, in the launch command and the surrounding platform.

| Setting | Where it is expressed | Effective value today |
|---|---|---|
| Bind host and port | CLI flag only. `[tool.uvicorn]` `host = "0.0.0.0"` / `port = 8000` (`pyproject.toml` lines 12-14) is inert — the uvicorn 0.29.0 wheel contains no reference to `pyproject` — and the documented command overrides it by binding `127.0.0.1:8000` | `127.0.0.1:8000` per `README.md` line 9; unreachable off-host |
| Worker count | Never passed | One process, one loop |
| Log level and log configuration | Never passed | uvicorn defaults: access to stdout, error to stderr (6.5.2.2) |
| Template and static locations | Hard-coded from `BASE_DIR = Path(__file__).resolve().parent` | `templates/` and `static/` must ship as siblings of `main.py` |
| Version identifier | Duplicated by hand: `version = "0.1.0"` (`pyproject.toml` line 3) and `FastAPI(title="Quote App", version="0.1.0")` (`app/main.py` line 8) | Nothing keeps the two in step |
| Secrets | None exist and no mechanism to consume one exists | No secret to rotate |

Because no setting varies by environment, a configuration-management tool has nothing to manage; the only configuration management this system needs is a documented, fixed launch command per environment.

#### Environment Promotion Strategy

There is no dev, staging or production separation. Evidence: a single branch `main` at commit `bb9e679` (2026-12-15), three commits in total, zero tags, one remote (`origin` on GitHub) and no release artifact of any kind. Nothing in the application differs between environments, so a promotion pipeline would carry no configuration with it — only a commit identifier.

| Environment | Defined | Promotion mechanism | Note |
|---|---|---|---|
| Local development | Yes, by `README.md` lines 7-11 | Checkout plus `uvicorn app.main:app --reload` | `--reload` requires `watchfiles`, supplied by the `[standard]` extra |
| Staging | No | None | No purpose today: a staging copy would be byte-identical to production |
| Production | No | None documented | Reached by manually checking out a commit on the target host |

A workable minimal promotion model is therefore two environments rather than three — a local instance with `--reload`, and a production instance started with an explicit `--host` — with the Git commit as the only promotion artifact. Adding staging becomes worthwhile only when something differs between stages, which today is nothing.

#### Backup and Disaster Recovery

Nothing in the runtime needs backing up: there is no database, no upload path, no session store and no cache. Recovery is a redeployment, and its fidelity depends on where the truth for each artifact lives.

| Asset | Source of truth | RPO | RTO | Recovery procedure |
|---|---|---|---|---|
| Application code and assets | Git: commit `bb9e679` on `main` (and one remote copy) | Last successful push | Reinstall and restart, roughly one minute plus install time | Check out the commit, reinstall dependencies, start the process |
| Installed dependencies | PyPI resolution from lower-bound constraints | Not guaranteed: a rebuild may resolve newer versions | Included above | Reinstall from `requirements.txt`; verify `/`, `/health` and `/static/style.css` afterwards |
| Host and network configuration | Not recorded in the repository | None | Reconstruct from this section | Recreate the proxy, TLS and supervision described in 8.1.2 |
| Runtime state | None exists | Zero data loss for any state | Not applicable | Nothing to restore |

Two gaps are worth stating plainly. The absent dependency lock makes recovery non-deterministic: two rebuilds of the same commit can install different `fastapi`, `starlette` and `uvicorn` versions, and the drift shows up as an unexplained cold-start or behaviour change rather than as a recovery error (6.5.5.2, ALT-09). And because no host configuration is codified, the host itself is the least recoverable component even though the application is the easiest.

#### Maintenance Procedures

| Task | Cadence | Procedure | Failure it prevents |
|---|---|---|---|
| Dependency and interpreter patching | Monthly, or on a published advisory for `fastapi`, `starlette`, `uvicorn`, `jinja2` or an `[standard]` extra package | Reinstall into a clean environment, restart, then verify `/health`, `/` and `/static/style.css` | Silent drift from unpinned resolution; a CVE in a transitive package |
| Stale bytecode removal | Every build or image | Never ship `app/__pycache__/`; it is untracked (no `.gitignore` exists) and built for CPython 3.12 | A mismatched `.pyc` for a different interpreter |
| Log retention | Continuous | Cap and rotate both output streams at the collector; nothing rotates them in the process | Unbounded disk use by access lines |
| TLS certificate renewal | Per certificate lifetime | Renewed at the proxy; the application has no role | Edge outage unrelated to the application |
| Static asset cache behaviour | On content change | Stylesheet carries `etag` and `last-modified`; the page carries no validator, so page changes propagate immediately and stylesheet changes depend on revalidation | Stale styling after a deploy |

### 8.1.3 Minimal Build and Distribution Requirements

There is no build. `pyproject.toml` has no `[build-system]` table, no `[project.scripts]` entry point and no packaging configuration, so no wheel or sdist can be produced and the project is not installable as a distribution; the HTML and CSS are served verbatim with no minification, transpilation, bundling or content hashing. The distribution unit is therefore the source tree plus an install step, and the requirements below are the complete set needed to produce a running instance.

| Build concern | State | Consequence |
|---|---|---|
| Compilation | None for the product; CPython compiles modules to bytecode on import | No build stage in any pipeline |
| Asset pipeline | None. `index.html` and `style.css` are served byte-identically | Deployed tree equals repository tree, 2,221 bytes |
| Dependency installation | `pip install -r requirements.txt`, the only documented install (`README.md` line 8) | This is the entire build step |
| Artifact generation | None: no wheel, no sdist, no archive, no registry push | Distribution is a Git checkout or a copy of `app/` |
| Version stamping | Manual and duplicated (`pyproject.toml` line 3, `app/main.py` line 8) | An artifact's version cannot be trusted from either source alone |

**What must ship.** Exactly three paths, in this layout. The two asset directories are resolved from `BASE_DIR` with no fallback, so moving `main.py` away from them breaks rendering at request time and breaks startup if `static/` is absent, because the `StaticFiles` mount validates at import (`app/main.py` line 13).

| Path | Required | Why |
|---|---|---|
| `app/__init__.py` | Yes | Makes `app` an importable package so `app.main:app` resolves |
| `app/main.py` | Yes | Defines the ASGI object, the template environment and the static mount |
| `app/templates/index.html` | Yes | Rendered on every `GET /`; absent, the route returns `500` while `/health` stays `200` |
| `app/static/style.css` | Yes | Mounted at `/static`; absent as a directory, the process fails at import |

**What must not ship.** The three C# files are intentional vulnerability samples with no project file (8.1.1); `app/__pycache__/` holds `.cpython-312` bytecode that is untracked and interpreter-specific; `.git/` carries history no runtime path reads. None of these affects behaviour if copied, but the C# samples must be excluded from any artifact subjected to scanning or distribution.

**Install and start.** The portable sequence adds the two flags the documented command omits, since the README binds loopback only and `[tool.uvicorn]` binds nothing:

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

| Requirement | Value | Evidence |
|---|---|---|
| Interpreter | CPython ≥3.10; 3.12 observed | `pyproject.toml` line 5; `app/__pycache__/*.cpython-312.pyc` |
| Packages | `fastapi≥0.110.0`, `uvicorn[standard]≥0.29.0`, `jinja2≥3.1.0`; resolvable only from PyPI, never pre-installed in the checkout | `requirements.txt`; `pyproject.toml` lines 6-10; a fresh environment raised `ModuleNotFoundError: No module named 'fastapi'` |
| Compiler toolchain | Not required for the product; the `[standard]` extra resolves pre-built wheels for `uvloop` and `httptools`, so the target platform must have wheels available | `uvicorn` 0.29.0 `standard` extra metadata |
| Network at install time | Outbound HTTPS to PyPI | No vendored wheels, no private index configuration |
| Start command | `uvicorn app.main:app` with explicit `--host`/`--port` | `README.md` line 9; `pyproject.toml` lines 12-14 |
| Working directory | Irrelevant: `BASE_DIR` is `__file__`-anchored | `app/main.py` line 10 |
| Port | 8000 by convention only; any free port works | `README.md` line 10; `pyproject.toml` line 14 |

The one requirement that is easy to miss is wheel availability: a musl-based or otherwise unusual target platform without pre-built `uvloop`/`httptools` wheels forces a source build and needs a compiler, which the product code itself does not require.


## 8.2 Cloud Services

The system uses no cloud service, and this is a property of the code rather than an undocumented deployment choice. No provider SDK is declared or imported — the dependency set is three packages (`fastapi`, `uvicorn[standard]`, `jinja2`) and the import list is `pathlib` plus four FastAPI modules (`app/main.py` lines 1-6). No region, bucket, queue, managed runtime, secret store or identity provider is named in any tracked file, all four branches contain no IaC directory, and the application reads no credential and makes no outbound call (3.4.4). A landing page whose entire state is a 2,221-byte source tree has nothing for a managed service to manage.

**Why no cloud service is required.** Every conventional reason to adopt a managed cloud component fails here for a structural reason. There is no data store to host, so no managed database applies. There is no cache, queue, topic or scheduler, so no managed middleware applies. There is no secret and no configuration, so no secrets manager or parameter store applies. There is no static-asset origin beyond one 1,046-byte stylesheet served by the same process, so no object store or CDN is required for correctness — only for latency at scale. And there is no identity, so no directory or token service applies. The single process needs an interpreter, three packages and a TCP port; a virtual machine or a PaaS instance supplies exactly that.

| Capability a cloud would supply | State in the repository | What the operator must decide |
|---|---|---|
| Compute hosting | Not specified | Virtual machine, PaaS instance or container runtime — all equivalent (8.1.1) |
| Managed database or cache | None needed; no driver, no schema, no write path | Nothing. Selecting one would be adding unused infrastructure |
| Object storage or CDN | None; assets ship inside the deployed tree | Optional, for latency only |
| Load balancing | None; no upstream, no proxy configuration | Required only for more than one replica |
| TLS termination and DNS | None in the application | Mandatory for any public exposure; the process serves plain HTTP only |
| Secret and configuration store | None; the application reads no configuration | Nothing to store |
| Managed logging or metrics | None (6.5.2) | Optional collector in front of the process streams |

### 8.2.1 High Availability Design

No high-availability design exists in the repository: no replica count, no health-based routing, no multi-zone or multi-region topology, no failover and no shared state. What the code does provide is the property that makes availability cheap to add — complete statelessness. Two processes started from the same commit share nothing, so a second replica needs no coordination, no sticky sessions and no schema migration.

| Availability element | State | Smallest enabling change outside the repository |
|---|---|---|
| Replica count | One, implicitly | Run two processes behind one proxy; two is the minimum for any availability expectation (6.1.3) |
| Health-based routing | Endpoint exists (`GET /health`), no routing configured | Point the platform's liveness probe at `/health` and its readiness probe at `/`, since only `/` fails when the template cannot load (6.5.3.1) |
| Zone or region redundancy | None | Two hosts in different zones behind the same edge |
| Graceful shutdown | Not configured | Pass `--timeout-graceful-shutdown`; the handlers are short-lived and hold nothing, so the default suffices |
| Shared session store | Not needed and not present | Nothing to change |

The one availability trap is specific to this system: routing readiness on `/health` produces a green load balancer through a total page outage, because the endpoint performs no I/O and returns `200` regardless of whether the template is readable (6.5.1.1, 6.1.4). Probe both routes or neither is useful.

### 8.2.2 Cost Optimization Strategy

No cost strategy is expressed in the repository — there is no billing configuration, no budget, no tag, no spend alarm and no cloud account referenced — so the strategy reduces to the shape of the workload, which is unusually forgiving. Idle cost dominates because the page changes only when a file changes; capacity is never the binding constraint, since one process measured about 6,400 page requests per second (6.1.3).

| Lever | Applies here | Basis |
|---|---|---|
| Single non-redundant replica | Acceptable when no availability target is stated; the alternative doubles compute cost | No SLA is stated anywhere in the repository (6.5.5.3) |
| Scale to zero between requests | Possible, but cold starts are visible: 0.32-0.33 s to the first successful health response (6.1.3) | Landing-page traffic rarely justifies a sleeping instance |
| Right-sizing to 0.5 vCPU / 512 MB | Defensible: observed resident memory is about 50 MB and the working set never grows | 6.1.3, 6.5.3.5 |
| Avoiding a load balancer | Saves more than the compute in most designs: an AWS ALB lists at about 16 USD per month before usage charges | Cost table below |
| Compressing responses at the edge | The application emits no compression; the page and stylesheet together are 1,565 bytes | No middleware in `app/main.py` |
| Caching the stylesheet | Already supported: `etag` and `last-modified` produce `304` on revalidation | 6.5.3.3 |
| Long log retention | The only recurring variable cost: one access line per request at the default format | 6.5.2.2 |

### 8.2.3 Sizing-Equivalent Cost Estimates

No cost is incurred by anything in the repository. The figures below are external list prices for hosting options that fit the sizing in 8.1.1, quoted in USD as read on 2026-12-17, excluding tax, egress and public IPv4 charges; monthly figures assume 730 hours of continuous operation. They are planning references, not commitments of this system.

| Hosting option | Configuration | Monthly list cost | Note |
|---|---|---|---|
| Fly.io `shared-cpu-1x` | 512 MB, one machine, continuous | 3.69 | Cheapest continuous option; 256 MB at 2.19 |
| Render web service | 0.5 CPU, 512 MB, non-sleeping | 7.00 | Hobby workspace itself is 0 |
| AWS EC2 `t4g.micro` | 2 vCPU, 1 GiB, on-demand, US East | 6.13 | `t3.micro` at 7.59; `t4g.small` at 12.26 |
| AWS Fargate | 0.5 vCPU, 1 GB, x86, continuous | 18.02 | Graviton rates about 20 % lower |
| Railway Hobby | Metered, 0.5 vCPU + 512 MB always on | ≈15.00 plus 5.00 minimum | 20 per vCPU-month plus 10 per GB-month |
| AWS ALB, if two replicas are used | Hourly plus LCU | 16.43 plus usage | Often exceeds the compute cost of this workload |
| AWS CloudWatch Logs ingestion | Standard class, first 10 TB | 0.50 per GB | One access line per request; the dominant variable cost |

Three conclusions follow from the table. Adding redundancy roughly doubles compute and can triple the bill once a load balancer is introduced, so availability should be a deliberate decision rather than a default. The cheapest credible production deployment — one always-on process behind a TLS-terminating edge — lands in the 4 to 8 USD per month range. And because the application emits an access line per request with no sampling, log ingestion is the only cost that scales with traffic and the only one worth monitoring as the service grows.

### 8.2.4 Security and Compliance Considerations for Hosting

Nothing in the repository secures the hosting layer, and the application contributes no compensating control: there is no TLS, no authentication, no security header, no rate limiting, no request-size limit and no WAF. Every control in a public deployment is therefore supplied by the platform.

| Control | State in the application | Where it must be supplied |
|---|---|---|
| Transport encryption | Absent. Plain HTTP; no `https` redirect, no HSTS | Edge proxy; the process should bind a private interface |
| Access control | Absent. All routes, including `/docs`, `/redoc` and `/openapi.json`, are anonymous | Network policy or edge rule; disabling docs is a code change |
| Abuse protection | Absent. No rate limit, no body-size limit, no bot rule | Edge or WAF |
| Software supply chain | No lock file, no hash pinning, no dependency scan | Pipeline (8.5.1); the install step resolves from PyPI at deploy time |
| Image or host scanning | No container and no scan configuration | Operator, if a container is used (8.3) |
| Personal-data masking | Client address appears in access lines unmodified | Log pipeline; mask before long-term retention (6.4.4.3) |

The binding constraint is that a public deployment cannot rely on the application for any of these: the process serves plain HTTP, exposes an unauthenticated documentation surface by framework default, and has no notion of a client identity.


## 8.3 Containerization

The system is not containerized. The checkout contains no `Dockerfile`, no `docker-compose.yml`, no `.dockerignore`, no `Containerfile`, no build argument and no registry reference; the same is true of every other branch. Nothing in the code is container-aware — no environment detection, no readiness handshake, no signal handler beyond uvicorn's own — and the environment used for this analysis had no container runtime installed, so no image could have been built from the repository even by hand.

**Why containerization adds little here.** The usual arguments for a container are an install step too complex for a host, runtime dependencies a package manager cannot reproduce, or a need to run several services side by side. None applies: the build is one `pip install` of three packages (`8.1.3`), the deployed tree is 2,221 bytes, and the entire service is one process. What a container does buy is the one thing this repository lacks — a pinned, reproducible runtime — since the interpreter version and the resolved package set are otherwise whatever the host happens to have, and the absent lock file makes two installs of the same commit non-identical.

### 8.3.1 Container Platform Selection

No platform is selected, and none is implied. Any runtime able to run a CPython base image with the three declared packages is sufficient, and the application cannot tell the difference between them because it reads no environment. The selection criteria that actually bind are the platform's ability to pass an explicit bind address, to capture both output streams, and to restart the process on exit.

| Platform class | Suitability | Why | Constraint it imposes |
|---|---|---|---|
| Managed container service with a task definition | Suitable | Image, command and stream capture are configuration | Must supply the `--host 0.0.0.0` flag, since the documented command binds loopback (8.1.2) |
| Kubernetes | Suitable but disproportionate | One process, no state, no discovery, no scaling signal | A cluster costs more than the workload; see 8.4 |
| PaaS build-from-source runtime | Suitable and simplest | The platform performs the `pip install` and injects the port | The port must be read from the platform's environment, which the code does not do — it must be passed on the command line |
| Bare host with a supervisor | Suitable | No image, no registry, fastest recovery | No reproducibility: the interpreter and packages are host state |

The one platform-agnostic trap is the port. `[tool.uvicorn]` declares `0.0.0.0:8000` (`pyproject.toml` lines 12-14) but uvicorn never reads it, and the documented command binds `127.0.0.1:8000` (`README.md` line 9), so an image built from the README alone would be unreachable through a published port. The launch command inside any container must name the interface explicitly.

### 8.3.2 Base Image Strategy

No base image is chosen. The requirements the code imposes are narrow: a CPython image at or above 3.10, with pre-built wheels available for `uvloop` and `httptools` on the image's libc, since those two `[standard]` extra packages are compiled. A slim Debian-based CPython image satisfies all of it; a musl-based image does not, because a missing wheel forces a source build and a compiler the product does not otherwise need.

| Image concern | Requirement | Basis |
|---|---|---|
| Interpreter | CPython ≥3.10; 3.12 recommended, since it is the version observed producing the shipped bytecode | `pyproject.toml` line 5; `app/__pycache__/*.cpython-312.pyc` |
| libc and wheels | glibc-based image so `uvloop` and `httptools` install as wheels | `uvicorn` 0.29.0 `standard` extra metadata |
| Base image pinning | Should be pinned by digest; nothing in the repository pins anything | No lock file, no image reference |
| User | Should run unprivileged; port 8000 needs no privilege, so nothing forces root | Port convention in `README.md` line 10 |
| Layout | `app/` must be copied whole, with `templates/` and `static/` as siblings of `main.py`; the `StaticFiles` mount validates at import, so a missing `static/` fails the container at startup | `app/main.py` lines 10-13 |
| Build context exclusions | `.git/`, `app/__pycache__/` and the three C# fixtures should be excluded — no `.dockerignore` or `.gitignore` exists to do it | No ignore file anywhere in the tree |

### 8.3.3 Image Versioning

No image is published and no versioning scheme exists. The only version identifier in the repository is the string `0.1.0`, which appears twice and is maintained by hand — `version = "0.1.0"` in `pyproject.toml` line 3 and `FastAPI(title="Quote App", version="0.1.0")` in `app/main.py` line 8 — with nothing keeping the two in step, and no Git tag, no release and no build number to correlate an image with a commit (`git tag -l` is empty; the repository has three commits, none tagged).

| Versioning element | State | Recommendation grounded in the code |
|---|---|---|
| Source identifier | Commit `bb9e679` on `main`, the only unambiguous identifier available | Tag images with the Git SHA, since the semantic version is not maintained |
| Semantic version | `0.1.0`, duplicated in two files | Treat as the application version and expose it from one source before relying on it |
| Image tag scheme | None | `latest` plus SHA; a semantic tag would be unverifiable against the code |
| Immutable digests | None | Pin by digest at deploy time, because install-time dependency resolution already varies |
| Labels or metadata | None | OCI source and version labels are the only way an image can be traced to `bb9e679` |

### 8.3.4 Build Optimization Techniques

Nothing is optimized because nothing is built. The opportunities are small and specific to this artifact: the source tree is 2,221 bytes, so build-cache layers matter far more than image size, and the dependency layer is the only expensive one.

| Technique | Applicability | Rationale |
|---|---|---|
| Copy dependency manifests and install before copying source | Recommended | Keeps the `pip install` layer cached across source-only changes, which are the only changes this project makes |
| Exclude `.git/`, `__pycache__/` and the C# fixtures from context | Recommended | The `.git` directory dwarfs the 2,221-byte product; the C# samples must not enter a scanned artifact (8.1.1) |
| Multi-stage build | Not useful | No compilation step exists for the product |
| Wheel prefetch or private index | Not needed | Three public packages; no vendored wheels |
| Asset minification or bundling | Not applied, and would break the zero-tooling property | `index.html` and `style.css` are served verbatim (8.1.3) |
| Slim runtime base | Recommended | The process needs an interpreter, three packages and two asset folders |

A three-line illustration of the two steps that matter, in place of a manifest the repository does not contain:

```bash
pip install --no-cache-dir -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 8.3.5 Security Scanning Requirements

No scan is configured: there is no image reference to scan, no vulnerability scanner in any pipeline (there is no pipeline), no signature, no SBOM and no admission policy. The repository does, however, contain three files that make scanning decisions consequential — `TenantSchemaRepository.cs` is a deliberately vulnerable second-order SQL-injection sample, its `_Fixed` counterpart is the remediation, and the test file asserts the behaviour of both. A scanner run across the whole checkout will flag them, correctly, and any container build must exclude them rather than suppress the findings.

| Scan class | State | Requirement derived from the tree |
|---|---|---|
| Image vulnerability scan | None | Scan the base image and the three installed packages; none is pinned, so a scan result describes one build only |
| Dependency scan | None | Run at build and on a schedule; the lower-bound constraints mean new advisories apply to the next rebuild silently |
| Secret scan | None | Expected clean: no credential, token or key exists in any tracked file (3.4.2) |
| SAST over the artifact | None | Must exclude the three C# fixtures or triage them as intentional; they cannot compile because no project file exists |
| SBOM generation | None | The SBOM is the only record of which dependency versions one image actually shipped |
| Image signing or admission control | None | Optional at this scale; useful only once more than one deployer exists |
| Runtime scanning | None | Not applicable: one process, no shell access needed, no package manager needed at runtime |


## 8.4 Orchestration

The system requires no orchestration. It runs one process, holds no state, exposes no peer to discover, consumes no injected configuration and has nothing to schedule. There is no Kubernetes manifest, Helm chart, Compose file, Nomad job, ECS task definition or Swarm service in the checkout or on any branch, and no orchestration client is declared as a dependency. The entire coordination requirement is one supervisor that restarts the process when it exits.

**Why orchestration does not apply.** Each capability an orchestrator provides has a precondition this application fails. Service discovery needs more than one service to find. Scheduling needs a placement decision, and here every host is equivalent because nothing is co-located with the process. Rolling updates need replica identity, but replicas are interchangeable by construction. Configuration injection needs a consumer, and the code reads no configuration at all (8.1.2). Autoscaling needs a signal the application emits, and it emits none — no metric, no queue depth, no in-flight counter (6.5.3.5). Adopting a cluster would add a control plane costing far more than the roughly 4 to 8 USD per month the workload itself requires (8.2.3).

| Orchestration concern | Required by this system | Precondition that is absent |
|---|---|---|
| Cluster and control plane | No | Any multi-node placement need — every host is equivalent |
| Service discovery and mesh | No | A second service or any outbound call |
| Configuration and secret injection | No | Any configuration or secret consumer |
| Rolling update coordination | No, beyond a restart | Replicas needing identity, drain or leadership |
| Autoscaling | No | A scaling signal from the process |
| Volume or persistent storage claims | No | Any write path |
| Network policy between services | No | More than one workload |

### 8.4.1 Minimal Process Supervision

What replaces orchestration is a supervisor's restart policy. This is sufficient because the process has exactly one recovery mode — restart — and because two of its failure classes are distinguishable only from the log streams it writes to standard output and standard error.

| Failure | Supervisor behaviour | Verification after restart |
|---|---|---|
| Process exits with a traceback at import (missing package or missing `app/static`) | Restart is futile until the tree is repaired; a restart loop will occur | Startup succeeds only when the import completes |
| Process killed or crashed at runtime | Restart restores service; the handlers hold nothing to lose | `GET /health`, then `GET /` |
| Template unreadable at request time | No restart is needed and none helps long term: the file is re-read per request, so restoring it self-heals the next page view | `GET /` returns `200` |
| Event loop wedged with the process alive | No supervisor action; a liveness probe failure must trigger the restart | `GET /health` answers within the probe timeout |

The distinction matters operationally: restarting a process whose template file is missing changes nothing, and restarting a process that is missing a package loops forever. Both cases are visible only in the captured error stream (6.5.4.3).

### 8.4.2 Resource Allocation Policies

No limits are declared anywhere. The allocation that a platform should apply follows from the measurements in 8.1.1 rather than from configuration.

| Policy | Recommended value | Basis |
|---|---|---|
| CPU request and limit | 0.5 to 1 vCPU per replica | One process, one event loop, page rendering synchronous inside the coroutine (6.1.3) |
| Memory request and limit | 64 MB request, 128 MB limit | About 50 MB resident observed; the limit absorbs interpreter and package overhead (6.1.3) |
| Ephemeral storage | Minimal; no write path exists | No volume, no temp file, no cache directory |
| Replica count | One by default; two for any availability expectation | Statelessness makes a second replica coordination-free (8.2.1) |
| Concurrency per replica | Unbounded by the application | Add replicas rather than workers when CPU-bound |
| Shutdown grace period | Default is adequate; handlers complete in milliseconds | No background task, no connection pool to drain |


## 8.5 CI/CD Pipeline

No continuous integration or continuous delivery capability exists in the repository. There is no `.github/workflows/` directory, no `.gitlab-ci.yml`, `azure-pipelines.yml`, `Jenkinsfile`, `circle.yml`, `bitbucket-pipelines.yml` or `drone.yml` on any of the four branches; no build script, task runner or `Makefile`; and no automated install, test, lint, scan, package, publish or deploy step of any kind. The complete automation surface is the two commands in `README.md` lines 7-11, executed by hand.

What follows records that absence against each area the section requires, then states the smallest pipeline the code would support and the checks it would have to run. Everything in the recommendation columns below is derived from the measured and structural properties of the application; none of it is implemented.

| Prompt area | State in the repository | Basis for the recommendation |
|---|---|---|
| Source control triggers | None configured | One branch `main`, one remote, three commits, no tags (8.5.1) |
| Build environment | Not defined | One `pip install` against PyPI from a CPython ≥3.10 image (8.1.3) |
| Dependency management | Lower bounds only, no lock, no hashes | `requirements.txt`; `pyproject.toml` lines 6-10 |
| Artifact generation and storage | None: no wheel, sdist, archive or registry push possible | No `[build-system]` table in `pyproject.toml` |
| Quality gates | None: no Python test suite, no linter, no type checker, no scanner | No test directory, no tool configuration |
| Deployment strategy | None documented | Single stateless process, restart on exit |
| Promotion and rollback | Manual checkout of a commit on the target host | No environments, no releases, no tags |
| Release management | Version `0.1.0` duplicated by hand in two files | `pyproject.toml` line 3; `app/main.py` line 8 |

### 8.5.1 Build Pipeline

No build pipeline exists, and the artifact it would produce does not exist either: `pyproject.toml` declares no `[build-system]`, so the project cannot be built into a wheel or sdist, and the deployed unit is the source tree itself. A pipeline for this repository is therefore an install-and-verify pipeline, not a compilation pipeline.

**Source control triggers.** None are configured. The only event available to trigger automation is a push to `main` on the single remote (`origin`, GitHub) or a new commit at `bb9e679`; nothing subscribes to either. There is no pull-request workflow, no branch protection evidence, no tag trigger (no tags exist) and no scheduled job. Two non-default branches on the remote — `origin/python-cve` and `origin/test-blitzyignore` — hold fixture material rather than product code and would need explicit exclusion from any trigger that builds.

**Build environment requirements.** The build needs only an interpreter, network access to PyPI and a filesystem; it needs no compiler, no service container, no database and no credential.

| Requirement | Value | Note |
|---|---|---|
| Runner image | CPython ≥3.10 on glibc; 3.12 matches the observed bytecode | A musl image forces source builds of `uvloop` and `httptools` |
| Network egress | HTTPS to the package index | No vendored wheels, no private index configured |
| Package cache | Optional but valuable | The dependency layer is the only slow step; the source tree is 2,221 bytes |
| Services | None | No database, cache or broker is contacted at build or test time |
| Secrets | None | No registry credential, token or signing key exists in the tree |
| Working tree exclusions | `.git/`, `app/__pycache__/`, the three C# fixtures | No ignore file exists; bytecode is `.cpython-312` specific |

**Dependency management.** All three constraints are lower bounds with no upper bound, no pin, no hash and no marker: `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0` (`requirements.txt`; `pyproject.toml` lines 6-10). Transitive resolution is entirely left to the installer at build time, which produces three concrete consequences a pipeline must absorb.

| Property | Consequence for the build |
|---|---|
| No lock file and no upper bounds | Two builds of the same commit install different versions; a rebuild is not a reproduction |
| `fastapi` 0.110.0 pins `starlette <0.37.0,>=0.36.3`, `pydantic <3.0.0`, `typing-extensions >=4.8.0` | The resolved set is internally consistent today but shifts as new releases appear |
| `uvicorn[standard]` pulls `httptools`, `uvloop`, `watchfiles`, `websockets`, `python-dotenv`, `pyyaml` and `colorama` (Windows) | Platform-specific compiled wheels; `uvloop` is excluded on Windows and Cygwin |
| Two manifests declare the same three packages | A pipeline must choose one as authoritative or they will diverge |

**Artifact generation and storage.** None. No wheel, sdist, tarball, image or SBOM is produced, and there is nowhere to store one; the only distributable form is a Git checkout. Because the project has no build backend, an artifact pipeline would have to add one before it could publish anything.

**Quality gates.** No gate runs today. Every check that would normally block a merge is either absent or manual, and one of them cannot be satisfied at all.

| Gate | State | Smallest useful implementation |
|---|---|---|
| Dependency install succeeds | Manual | `pip install -r requirements.txt` in a clean environment |
| Application imports and the static mount validates | Manual; a missing `app/static` aborts at import | `python -c "import app.main"` |
| Route smoke test | Manual | Start the process, request `/health`, `/` and `/static/style.css` |
| Python unit tests | None exist: no `tests/` directory, no `pytest` dependency | Any test would be new work, not wiring |
| Lint, format, type check | None configured | `ruff` or equivalent plus `mypy` as new configuration |
| Dependency vulnerability scan | None | Scan the resolved set, not the constraints, since versions float |
| Secret scan | None | Expected clean: no credential in any tracked file (3.4.2) |
| SAST | None | Must exclude or triage the three intentional C# samples (8.3.5) |
| C# sample tests | Cannot run | `TenantSchemaRepositoryTests.cs` documents `dotnet test` but no project file exists |

### 8.5.2 Deployment Pipeline

No deployment pipeline exists. Deployment today is the sequence in `README.md` executed on the host: install dependencies, start the process, open the page. Nothing automates it, nothing gates it and nothing records that it happened beyond the commit itself.

**Deployment strategy.** Nothing is chosen, and the choice is unusually unconstrained because the process is stateless and the artifact is 2,221 bytes. Replace-in-place is sufficient; blue-green and canary are feasible but buy almost nothing, since the only observable difference between versions is the content of two small files.

| Strategy | Fit | Rationale |
|---|---|---|
| Replace in place (stop, start) | Recommended default | No state to lose, cold start about 0.32-0.33 s, single replica by default (6.1.3) |
| Rolling, replica by replica | Suitable when two replicas exist | Replicas share nothing, so no coordination or version skew handling is needed |
| Blue-green | Feasible, disproportionate | Doubles compute to avoid a sub-second gap on a landing page |
| Canary | Not useful at this size | A document and a stylesheet cannot be meaningfully split by traffic percentage |

**Environment promotion workflow.** None exists; there is one environment in practice, reached by checking out a commit (8.1.2). Promotion of anything other than a commit would be vacuous, because no configuration differs between stages.

| Stage | Trigger | What would move forward | Gate |
|---|---|---|---|
| Commit to `main` | Developer push | Nothing automated | None |
| Staging | Not defined | A commit identifier | Not defined |
| Production | Manual checkout on the target host | The same commit | Manual smoke check at best |

**Rollback procedures.** No rollback procedure is documented, but the code makes it cheap and unambiguous: revert to a previous commit and restart. Two caveats belong with it — the dependency set reinstalled during a rollback may not match what that commit ran with (no lock file), and a rollback of the stylesheet or template takes effect on the next request without a restart, because the template is re-read per request and the stylesheet is served from disk.

| Rollback case | Procedure | Verification |
|---|---|---|
| Bad content change (template or stylesheet) | Restore the previous file from Git; no restart required | `GET /` renders; `GET /static/style.css` returns `200` |
| Bad code change | Check out the previous commit, reinstall, restart | `GET /health`, then `GET /` |
| Dependency-induced fault after reinstall | Pin the previously working versions, reinstall, restart | Cold-start time back to about 0.33 s (6.5.5.2, ALT-09) |
| Data rollback | Not applicable: no data exists | Nothing to verify |

**Post-deployment validation.** No automated validation exists; it must be performed by hand or added by the operator. The sequence below is the smallest one that distinguishes the failure modes the code actually has, and its order is deliberate: `/health` proves the process started, `/` proves the template is readable, and the stylesheet proves the static tree is complete.

| Step | Expected | Failure it reveals |
|---|---|---|
| `GET /health` | `200` with `{"status": "ok"}` | Process failed to start, or the port is not bound |
| `GET /` | `200`, 519-byte HTML body | Template missing or unreadable — the only render failure mode, invisible to `/health` |
| `GET /static/style.css` | `200` with `etag` and `last-modified` | Static tree incomplete; the page degrades silently to unstyled |
| Stderr tail | Startup lines, no traceback | A partial install or a path mistake |

The trap this order exists to defeat is that a deployment which returns `200` from `/health` and `500` from `/` looks healthy to a platform probe configured on the health endpoint alone (6.5.1.1, 6.5.3.1).

**Release management.** None exists: three commits on `main`, zero tags, zero GitHub releases, no changelog, no approval step and no deployment log. The only version identifier is `0.1.0`, duplicated in `pyproject.toml` line 3 and `app/main.py` line 8 with nothing synchronising them, so a release cannot be identified from either source with confidence. The only injection surface an operator has for a release identifier is confusingly shaped: `/health` carries no version field, while `/openapi.json` reflects the framework's `version="0.1.0"` from `app/main.py`.

| Release element | State | Smallest fix grounded in the code |
|---|---|---|
| Version source of truth | Two hand-maintained strings | Read one value into both `FastAPI(version=...)` and the manifest |
| Tag or release artifact | None | Tag the commit; Git is already the only artifact |
| Changelog | None | Commit subjects are the only record |
| Deployment record | None | Record the deployed commit next to the host; the application cannot report it |
| Version observability at runtime | Absent from `/health`, present in `/openapi.json` | Add the version to the health payload if deploys must be identified from outside |


## 8.6 Infrastructure Monitoring

No infrastructure monitoring exists. The repository contains no agent, exporter, collector, dashboard, alert rule or health-check configuration; the process exposes no `/metrics` endpoint, emits no counter, timer or gauge, and writes only the two text streams uvicorn configures by default. Section 6.5 owns the application-level observability analysis in full; this sub-section records only what the infrastructure layer can monitor, and what an operator must supply for each area.

| Monitoring area | State in the repository | Closest artefact present | Smallest enabling change |
|---|---|---|---|
| Resource monitoring | Absent | None; the process reports nothing numeric about itself | Host or container agent sampling CPU, resident memory and restarts |
| Performance metrics | Absent | `GET /health`, a constant body with no timing | External probe timing round-trip latency; nothing in-process exists to time it |
| Cost monitoring | Absent | No cloud account, no billing tag, no budget | Platform billing alarms once hosting is chosen (8.2.3) |
| Security monitoring | Absent | No WAF, no rate limit, no auth event, no security header | Edge logging plus a rule set on `4xx`/`5xx` rate and source addresses |
| Compliance auditing | Absent | Git history: three commits, no tags | A deployment record and a retained log archive |

### 8.6.1 Resource Monitoring Approach

Resource monitoring must be entirely host-side, because the process exposes no metric surface and its only failure signal is a status code inside a log line. What the host agent needs to sample is short and derived from the sizing in 8.1.1.

| Signal | Sampling | Threshold that would be acted on | Basis |
|---|---|---|---|
| Resident set size per replica | Each agent interval, trended over days | Sustained above 100 MB against a ~50 MB baseline | 6.1.3; ALT-07 in 6.5.5.2 |
| CPU consumed per replica | Each agent interval | Approaching one core per process, since the loop is the ceiling | 6.1.3 |
| Restart count | Per supervisor event | More than two in 30 minutes indicates a loop | ALT-06 in 6.5.5.2 |
| Open file descriptors and threads | Each agent interval | Unexplained growth, since neither is reported by the application | 6.5.3.5 |
| Disk consumption | Daily | Growth in the captured log volume, which rotates nowhere in-process | 6.5.2.2 |

Two properties constrain the design. The process cannot be asked for any of these values, so the agent is not optional; and the memory observation recorded in 6.1.3 is a single sample rather than a trend, so a leak would only surface as growth over days.

### 8.6.2 Performance Metrics Collection

No performance metric is collected by the application. Neither uvicorn's access format nor its error format carries a duration, and the code times nothing, so latency can only be measured synthetically from outside the process — which also means the measurement includes the network path to the prober.

| Metric | Source | Resolution | Limitation |
|---|---|---|---|
| Page availability | Probe of `GET /` | One sample per probe interval | Failures shorter than the interval are invisible |
| Health latency | Probe of `GET /health` | One sample per probe interval | The only available proxy for event-loop saturation, since the payload is constant and performs no I/O |
| Page latency | Probe of `GET /` | One sample per probe interval | Includes the prober's network path |
| Request rate and status split | Parsed access lines | Per request | Requires a collector: neither log format carries a timestamp, so the collector must stamp arrival |
| Cold start | Supervisor event to first successful health response | Per restart | Baseline 0.32-0.33 s (6.1.3) |

The probe design that makes this usable is stated in 6.5.1.3 and 6.5.3.1: probe `GET /` for availability and `GET /health` for liveness, because the health endpoint returns `200` straight through a template failure.

### 8.6.3 Cost Monitoring and Optimization

No cost monitoring is possible today, because the repository references no cloud account, no billing construct, no resource tag and no budget. Once hosted, the cost signal an operator should watch is narrow: compute is fixed and tiny, log ingestion scales with traffic, and a load balancer, if added, can exceed both.

| Cost driver | Scales with | Monitoring action | Basis |
|---|---|---|---|
| Compute hours | Replica count, not traffic | Budget alarm on the fixed monthly estimate | 8.2.3 |
| Log ingestion | Requests, one access line each | Watch volume growth; consider retention tiers before adding sampling | 6.5.2.2 |
| Load balancer | Replica count | Justify against the availability target before adding | 8.2.1 |
| Egress | Negligible: 519 B page plus 1,046 B stylesheet | None needed | Payload sizes in 5.4.5 |
| Storage | Negligible: 2,221-byte deployed tree | None needed | 8.1.1 |

### 8.6.4 Security Monitoring

No security monitoring exists: no WAF, no rate limiting, no authentication event, no access control decision to log and no security header whose absence is detected. The application produces exactly one security-relevant signal — the client address on each access line — and it produces it unmodified and untimestamped.

| Threat | Observable today | Detection available to the operator |
|---|---|---|
| Requests to non-existent paths (scanning) | `404` lines in the access stream | Log rule on `404` rate per source |
| Method probing | `405` with an `allow` header (5.4.3) | Log rule on `405` rate |
| Application fault disclosure | Traceback on stderr for a `500` | Log rule on traceback pattern (ALT-10) |
| Denial of service by volume | Request rate, but no timing and no concurrency metric | Edge rate limiting, not application instrumentation |
| Credential or secret exposure | Nothing to expose: no secret exists in the tree | Secret scan in the pipeline (8.5.1) |
| Unauthenticated documentation surface | `/docs`, `/redoc`, `/openapi.json` answer anonymously | Edge rule or a code change to disable docs in production |

### 8.6.5 Compliance Auditing

No audit capability exists. The application writes no audit record and the framework writes only access and error lines; there is no user, no administrative action and no data mutation to audit, so the absence is structural rather than an oversight. Two things an auditor would normally ask for are nevertheless missing and are supplyable at low cost.

| Audit artefact | State | Where it can come from |
|---|---|---|
| Who changed what, when | Git history: three commits on `main`, no tags, no review record | Repository; needs tags and a deployment record to correlate with releases |
| Which version is deployed where | Nowhere | Operator record; `/health` carries no version, `/openapi.json` carries `0.1.0` |
| Access log retention | None configured | Collector retention with client-address masking (6.4.4.3) |
| Personal-data processing record | None | Nothing stored, but the access stream carries the client address |
| Incident record | None | Nothing exists in the repository (6.5.4) |


## 8.7 Required Diagrams

Four diagrams carry this section's claims. The first shows the runtime topology the code actually creates and marks the boundary of what the operator supplies; the second and third trace the manual deployment path and the promotion path that does not exist; the fourth shows the single network path in and the three that are absent. Each diagram distinguishes the repository-controlled part from the operator-supplied part, because that boundary is the section's central finding.

| Diagram | Label | Question it answers | Referenced from |
|---|---|---|---|
| Infrastructure architecture | D-8-01 | What runs, on what, and which parts the repository defines | 8.1.1, 8.1.3 |
| Deployment workflow | D-8-02 | What happens between a commit and a verified deployment | 8.5.2 |
| Environment promotion flow | D-8-03 | How a change moves from local to production | 8.1.2 |
| Network architecture | D-8-04 | Which network paths exist, and which do not | 8.2, 8.6.4 |

### 8.7.1 Diagram D-8-01 — Infrastructure Architecture

The repository controls the process and the four files it reads. Everything else on the diagram — DNS, TLS, the supervisor and the host itself — is operator-supplied and appears nowhere in the checkout.

```mermaid
flowchart TB
  subgraph Edge["Edge: not defined in the repository"]
    DNS["DNS record"]
    TLS["TLS terminator or reverse proxy"]
  end

  subgraph Host["Single host or container: operator supplied"]
    Supervisor["Process supervisor<br/>restart on exit"]
    subgraph Process["uvicorn app.main:app: one process, one event loop"]
      ASGI["ASGI listener on port 8000"]
      Index["GET / handler"]
      Health["GET /health handler"]
      StaticMount["/static mount"]
    end
    subgraph Tree["Deployed source tree: 2,221 bytes"]
      Code["app/main.py"]
      Templates["app/templates/index.html"]
      CSS["app/static/style.css"]
    end
    Streams["stdout access log<br/>stderr error log"]
  end

  Browser["Visitor browser<br/>GET / and /static/style.css"]
  Probe["Operator probe<br/>GET /health"]
  Missing["Supplied by the operator, absent from the repository:<br/>dependency lock, container image,<br/>CI/CD pipeline, infrastructure as code"]

  Browser --> DNS
  Probe --> TLS
  DNS --> TLS
  TLS --> ASGI
  Supervisor -->|"starts and restarts"| ASGI
  Code --> ASGI
  ASGI --> Index
  ASGI --> Health
  ASGI --> StaticMount
  Index -->|"renders per request"| Templates
  StaticMount -->|"serves the file"| CSS
  ASGI -->|"writes"| Streams
  Streams -->|"captured by"| Supervisor
  Supervisor -.-> Missing
```

### 8.7.2 Diagram D-8-02 — Deployment Workflow

Drawn as it exists today: manual, ungated and verified by hand. The three verification branches are the ones the code's failure modes require, and the health branch alone cannot substitute for the page branch.

```mermaid
flowchart TD
  Push["git push to origin/main"] --> Manual["Manual step: pip install -r requirements.txt"]
  Manual --> Resolve["PyPI resolves lower-bound constraints<br/>no lock file, no hashes"]
  Resolve --> Gates["No test, lint, scan or build gate exists"]
  Gates --> Stop["Stop the running process"]
  Stop --> Start["uvicorn app.main:app --host 0.0.0.0 --port 8000"]
  Start --> Health{"GET /health returns 200?"}
  Health -->|"no"| Diagnose["Read the stderr traceback"]
  Diagnose --> Fix["Missing package or missing app/static:<br/>repair the tree, then restart"]
  Fix --> Start
  Health -->|"yes"| Page{"GET / returns 200?"}
  Page -->|"no"| Template["Restore app/templates/index.html<br/>no restart required"]
  Page -->|"yes"| Asset{"GET /static/style.css returns 200?"}
  Asset -->|"no"| Style["Restore app/static/style.css<br/>page renders unstyled"]
  Asset -->|"yes"| Accept["Release accepted"]
  Template --> Accept
  Style --> Accept
```

### 8.7.3 Diagram D-8-03 — Environment Promotion Flow

The path a change takes is one hop long, from a developer checkout to a production host, because no staging environment and no per-environment configuration exist. The dashed edges mark the promotion steps an operator would have to build, and the note on configuration is the reason a staging stage would currently prove nothing.

```mermaid
flowchart LR
  Dev["Developer checkout"] --> Reload["uvicorn app.main:app --reload<br/>local development"]
  Reload --> Commit["git commit on main"]
  Commit --> History["Git history: 3 commits,<br/>no tags, no releases"]
  History --> Prod["Production host or container<br/>operator supplied"]

  subgraph Absent["Not defined in the repository"]
    Stage["Staging environment"]
    EnvCfg["Per-environment configuration"]
  end

  Reload -.->|"no promotion mechanism"| Stage
  History -.->|"manual checkout of a commit"| Stage
  Stage -.->|"no promotion mechanism"| Prod
  EnvCfg -.->|"nothing varies: no environment variables, no config file"| Prod
```

### 8.7.4 Diagram D-8-04 — Network Architecture

One path in, no paths out. The port note matters most: the documented launch command binds loopback, so the edge proxy must either run on the same host or be addressed by an explicit `--host`, and the application itself terminates no TLS.

```mermaid
flowchart LR
  Visitor["Public internet<br/>TCP 443"] --> Proxy["TLS terminator or reverse proxy<br/>operator supplied"]
  Proxy -->|"plain HTTP over loopback or private network"| Listener["uvicorn listener<br/>port 8000, no TLS in the application"]
  Listener -->|"200 text/html, 519 B"| Proxy
  Probe["Operator probe"] --> Proxy

  subgraph NoPath["No other network path exists"]
    Egress["No outbound client"]
    Db["No database port"]
    ThirdParty["No third-party origin"]
  end

  Listener -.->|"no client library is imported"| Egress
  Listener -.->|"no driver and no schema"| Db
  Listener -.->|"the page references only /static/style.css"| ThirdParty
```

Read together, the four diagrams describe a system whose infrastructure is a single stateless process behind an edge the repository does not define: every resource above the interpreter is supplied by the operator, and the only durable records the deployment leaves are the Git commit and whatever the operator captures from the two output streams.


## 8.8 References

- `app/main.py` — the complete runtime surface (24 lines): the five imports (lines 1-6), `app = FastAPI(title="Quote App", version="0.1.0")` (line 8), the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount that validates at import (line 13), `index` on `GET /` (lines 16-18) and `health` on `GET /health` (lines 21-23). Established that the process reads no configuration or environment variable, opens no outbound connection, terminates no TLS, holds no state, and calls `uvicorn.run()` nowhere — so every operational setting lives outside the code.
- `app/templates/index.html` — 18-line static document with a single same-origin stylesheet link (line 7) and no Jinja syntax, script, form or third-party reference. Established that the page is byte-identical to the file on disk, that no external asset origin exists, and that a missing template produces a `500` on `/` while `/health` stays `200`.
- `app/static/style.css` — 1,046-byte hand-written stylesheet with five `:root` tokens and no `@import` or `url()` reference. Established the deployed asset budget and that a missing stylesheet degrades silently rather than failing a status check.
- `app/__init__.py` — empty package marker; established that importing the package performs no initialisation, and that the file must ship for `app.main:app` to resolve.
- `app/__pycache__/` — untracked bytecode `__init__.cpython-312.pyc` and `main.cpython-312.pyc`; established that CPython 3.12 was used to run the code, that the artifact is interpreter-specific, and that no `.gitignore` excludes it from an archive or image context.
- `pyproject.toml` — `requires-python >=3.10` (line 5), the three lower-bound dependencies (lines 6-10), `[tool.uvicorn]` `host = "0.0.0.0"` / `port = 8000` (lines 12-14) and `version = "0.1.0"` (line 3). Established that no `[build-system]`, entry point or packaging configuration exists, so nothing can be built or published, and that the declared bind address is inert while the version string is duplicated in `app/main.py`.
- `requirements.txt` — `fastapi>=0.110.0`, `uvicorn[standard]>=0.29.0`, `jinja2>=3.1.0`, with no pins, upper bounds, hashes, markers or index configuration. Established the entire install step and the reason two builds of one commit can differ.
- `README.md` — prose plus the only documented workflow: `pip install -r requirements.txt`, `uvicorn app.main:app --reload`, `# open http://localhost:8000` (lines 7-11). Established the launch command, the loopback-only bind, and the absence of any deployment, configuration, scaling or recovery instruction.
- `TenantSchemaRepository.cs`, `TenantSchemaRepository_Fixed.cs`, `TenantSchemaRepositoryTests.cs` — namespace-less C# sources for a deliberately vulnerable second-order SQL-injection sample, its remediation and an xUnit suite, with no `.csproj`, `.sln` or `global.json`. Established that they cannot build or run, are referenced by no Python module, and must be excluded from any deployed artifact, image or scanned package.
- `app/`, `app/templates/`, `app/static/` — the package and its two asset folders, both resolved from `__file__`-anchored `BASE_DIR`. Established the exact shipping layout and the reason a missing `static/` directory prevents startup rather than degrading a route.
- Git state of this checkout — branch `main` at commit `bb9e679` (2026-12-15), three commits total, zero tags, no GitHub releases, one remote `origin`. Established that promotion, release identity and rollback all rest on a bare commit identifier.
- All four branches (`main`, `origin/main`, `origin/python-cve`, `origin/test-blitzyignore`) — file listings searched for `docker`, `compose`, `k8s`, `helm`, `terraform`, `.tf`, `.github`, GitLab/Jenkins/Azure/CircleCI pipelines, `Procfile`, `nginx`, `.env`, `Makefile` and ignore files. Established that no infrastructure, pipeline or container definition exists anywhere in the repository's history surface.
- Installed dependency metadata for `uvicorn==0.29.0` (dependency, outside the checkout) — `standard` extra requires `httptools>=0.5.0`, `uvloop>=0.14.0` (non-Windows, non-Cygwin, non-PyPy), `watchfiles>=0.13`, `websockets>=10.4`, `python-dotenv>=0.13`, `pyyaml>=5.1` and `colorama` on Windows; `Requires-Python >=3.8`. Established the compiled-wheel requirement, the platform-dependent resolution and the reason `--reload` works. A text search of every module in the wheel for `pyproject` returned no match, establishing that `[tool.uvicorn]` is inert.
- Installed dependency metadata for `fastapi==0.110.0` (dependency, outside the checkout) — `Requires-Dist: starlette<0.37.0,>=0.36.3`, `pydantic<3.0.0,>=1.7.4`, `typing-extensions>=4.8.0`. Established the transitive set the lower bound resolves to and the absence of any upper bound in the project's own manifests.
- Environment inspection of the documentation host — CPython 3.12.3 present, `fastapi`, `uvicorn`, `starlette` and `jinja2` absent (`ModuleNotFoundError: No module named 'fastapi'`). Established that nothing is pre-provisioned in the checkout and that dependency installation is a mandatory build step.
- [web] AWS Fargate Pricing — https://aws.amazon.com/fargate/pricing — $0.04048 per vCPU-hour and $0.004445 per GB-hour for Linux/x86; Graviton rates $0.03238 and $0.00356; established the 18.02 USD monthly figure for 0.5 vCPU and 1 GB.
- [web] Amazon EC2 on-demand pricing feed, US East (N. Virginia), Linux — https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json — `t4g.micro` 6.13, `t4g.small` 12.26, `t3.micro` 7.59 per month; established the virtual-machine cost row.
- [web] Elastic Load Balancing pricing — https://aws.amazon.com/elasticloadbalancing/pricing — $0.0225 per hour plus $0.008 per LCU-hour; established the load-balancer cost that can exceed the workload itself.
- [web] Amazon CloudWatch Pricing — https://aws.amazon.com/cloudwatch/pricing — $0.50 per GB for Standard log-class ingestion; established the only cost that scales with traffic.
- [web] Render Pricing — https://render.com/pricing — 7 USD per month for the smallest non-sleeping web service (0.5 CPU, 512 MB) and 25 USD for 1 CPU/2 GB; established the PaaS cost row.
- [web] Fly.io Pricing — https://fly.io/docs/about/pricing — `shared-cpu-1x` at 3.69 USD for 512 MB, 2.19 for 256 MB, 6.70 for 1 GB per month; established the cheapest continuous hosting option.
- [web] Railway Pricing — https://railway.com/pricing and https://docs.railway.com/pricing/plans — Hobby 5 USD per month including 5 USD of usage, metered at 20 USD per vCPU-month and 10 USD per GB-month; established the metered PaaS estimate.
- Repository-level pricing and version facts above are list prices read on 2026-12-17, excluding tax, egress and public IPv4 charges; the repository itself contains no cost, budget, billing or provider reference of any kind.

Related specification sections referenced in this text: 3.4 (no third-party service, no cloud provider, no identity integration), 3.6 (development tooling, absent build system, containerization and CI/CD, and the runtime requirements this section extends), 5.4.5 (measured payload sizes and latencies), 6.1.3 (throughput, resident memory, cold start and the two-replica availability floor used for sizing), 6.1.4 and 6.5.1.1 (the silent render failure that dictates which route a probe must target), 6.4.3.3 and 6.4.3.5 (anonymous routes and the absent audit log), 6.4.4.3 (client-address masking before log retention), and 6.5 (the full observability analysis that 8.6 summarizes at the infrastructure layer).


# 9. Environment Setup & Validation

Environment setup and validation depend on the environment set used to run the project. This Technical Specification is derived from the codebase alone.

# 10. Appendices

## 10.1 Additional Technical Information

This appendix holds material that belongs to no single chapter: the byte-level inventory of the checkout, the measured wire behaviour that inventory produces, the derivations that are easiest to misread, a consolidated register of known defects, reproducible verification recipes, the observed dependency resolution, the fixture artifacts that sit outside the delivered product, and a map of the specification itself. Every claim cites the file or the numbered section that carries its primary evidence; nothing here contradicts a numbered section, and where a fact is a local measurement rather than a repository statement it is marked as such.

### 10.1.1 Repository and Artifact Inventory

The checkout tracks exactly ten files and 496 lines. Four of them constitute the delivered runtime; three are a fixture that no Python module imports; three are documentation and manifest.

| Path | Bytes | Role in the delivered system |
|---|---|---|
| `app/main.py` | 656 | The only executable module; constructs the application and defines both routes |
| `app/templates/index.html` | 519 | The whole user-visible document rendered on `GET /` |
| `app/static/style.css` | 1,046 | The whole visual design, served under `/static` |
| `app/__init__.py` | 0 | Package marker that lets `app.main:app` resolve |
| `pyproject.toml` | 278 | Project metadata and the three dependency constraints |
| `requirements.txt` | 57 | The same three constraints, restated for `pip install -r` |
| `README.md` | 342 | The only documented run procedure |
| `TenantSchemaRepository.cs` | 3,319 | Deliberately vulnerable SQL-injection sample; not part of the app |
| `TenantSchemaRepository_Fixed.cs` | 3,994 | Remediated counterpart of the sample; not part of the app |
| `TenantSchemaRepositoryTests.cs` | 7,886 | xUnit suite for the sample; not part of the app |

The delivered runtime footprint is **2,221 bytes across four files** (656 + 519 + 1,046 + 0). The only untracked artifact in the working tree is `app/__pycache__/`, holding `__init__.cpython-312.pyc` and `main.cpython-312.pyc`; there is no `.gitignore`, so bytecode sits one `git add .` away from being committed (see section 3.3.4). No `.blitzyignore` file exists anywhere in the repository.

For integrity comparison against any deployed copy, the three files that determine rendered output hash as follows.

| Path | SHA-256 of the tracked file |
|---|---|
| `app/main.py` | `5fca239071b8c3badbaa7474af9f7ac294563e68b424519d8672c20fd765f3c4` |
| `app/templates/index.html` | `16de43d61214b36e55c72de6041e263b5dbe2945325f380d17ec4f18ef44b72e` |
| `app/static/style.css` | `7289bcd9626791681e1f02b6e1313d97cbb03c884322f04bb804bb3f87d89961` |

`main` carries three commits and zero tags, so a deployment identity is a bare commit hash. The provenance of every artifact in the checkout is the following.

```mermaid
flowchart TB
  subgraph MainHistory["main branch history"]
    C1["0ca0b8c · 2026-10-01<br/>Add C# nested dynamic SQL<br/>injection test case"]
    C2["e2d6172 · 2026-10-02<br/>my new commit"]
    C3["bb9e679 · 2026-12-15<br/>New Web project"]
    C1 --> C2
    C2 --> C3
  end
  subgraph DeliveredSet["Delivered runtime · 4 files · 2,221 bytes"]
    S1["app/main.py · 656 B"]
    S2["app/templates/index.html · 519 B"]
    S3["app/static/style.css · 1,046 B"]
    S4["app/__init__.py · 0 B"]
  end
  subgraph FixtureSet["Fixture artifacts · not product"]
    F1["TenantSchemaRepository.cs · 3,319 B"]
    F2["TenantSchemaRepository_Fixed.cs · 3,994 B"]
    F3["TenantSchemaRepositoryTests.cs · 7,886 B"]
    F4["origin/python-cve · 5 files"]
    F5["origin/test-blitzyignore · 654 files"]
  end
  C3 --> S1
  C3 --> S2
  C3 --> S3
  C3 --> S4
  C1 --> F1
  C1 --> F2
  C1 --> F3
```

Diagram D-10.1-01: artifact provenance. The C# fixture predates the web application by eleven weeks and was never referenced from it; commands `git ls-tree` and `git log --stat` on the checkout established both dates and the absence of cross-references.

### 10.1.2 Measured Wire Reference

The following values were measured on a local run of the checked-out code (`uvicorn` bound to a loopback port, fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, Jinja2 3.1.6, CPython 3.12.3). They agree with the sizes recorded in sections 5.4.5 and 7.

| Route | Status | Content type | Body bytes |
|---|---|---|---|
| `GET /` | 200 | `text/html; charset=utf-8` | 518 |
| `GET /health` | 200 | `application/json` | 15 |
| `GET /static/style.css` | 200 | `text/css; charset=utf-8` | 1,046 |
| `GET /openapi.json` | 200 | `application/json` | 422 |

Header behaviour is asymmetric between the rendered page and the static mount, which is the single most consequential wire detail for caching and for probes.

| Header | `GET /` | `GET /static/style.css` |
|---|---|---|
| `content-type` | `text/html; charset=utf-8` | `text/css; charset=utf-8` |
| `content-length` | 518 | 1,046 |
| `etag` | absent | `"f062d3734e0975867e2292d72cbf68bd"` |
| `last-modified` | absent | present |
| `accept-ranges` | absent | `bytes` |
| `cache-control` | absent | absent |

Consequences, each verified with a request: the rendered page supports no conditional retrieval at all, so every visit re-renders; the stylesheet answers `304 Not Modified` with a zero-byte body when `If-None-Match` carries its ETag, and answers `206 Partial Content` with `content-range: bytes 0-9/1046` for `Range: bytes=0-9`. No response on any route carries `cache-control`, `strict-transport-security`, `content-security-policy` or any other security header (section 6.4.3.2).

The application's schema document exposes exactly two operations and no security or server metadata: `openapi` `3.1.0`, `info.title` `Quote App`, `info.version` `0.1.0`, paths `/` (`operationId` `index__get`, one `200` declared as `text/html`) and `/health` (`operationId` `health_health_get`, one `200` declared as `application/json`), with no `components`, `securitySchemes` or `servers` key. The full route table in registration order is: `/openapi.json`, `/docs`, `/docs/oauth2-redirect`, `/redoc`, the `/static` mount, `/`, `/health`. Every route is `GET`-only; `HEAD /` returns `405` while the static mount answers `HEAD` normally.

### 10.1.3 Derived and Non-Obvious Implementation Facts

These follow from the code or from installed framework source rather than from a single readable line in the checkout, and each is a common source of operational surprise.

| Fact | Derivation | Practical consequence |
|---|---|---|
| The stylesheet ETag is not a content hash | `starlette/responses.py` lines 336-344 build `etag_base = str(st_mtime) + "-" + str(st_size)` and take its MD5; with mtime `1797534853.9794111` and size `1046` the formula reproduces `f062d3734e0975867e2292d72cbf68bd` exactly | A redeploy that preserves both mtime and size keeps the old ETag, so clients holding it receive `304` for changed bytes |
| The page is one byte shorter than its template | The template file is 519 bytes; Jinja's `keep_trailing_newline` defaults to `False`, so the served body is the file minus its final newline — verified byte-identical to the first 518 bytes on disk | Byte-size comparisons between the file and the response will always be off by one |
| There is no application factory | `app/main.py` line 8 assigns a module-level `app = FastAPI(...)`; no `create_app()` exists | `app.main:app` is the only legal ASGI target; nothing can be configured before the object is built |
| `[tool.uvicorn]` is inert | `pyproject.toml` lines 12-14 declare `host = "0.0.0.0"` and `port = 8000`, but a text search of the installed `uvicorn` package for `pyproject` returns nothing and `uvicorn/config.py` lines 198-199 default to `127.0.0.1` and `8000` | Following `README.md` line 9 binds loopback only; the declared all-interfaces bind never takes effect |
| Static directory existence is checked at import; template existence is not | `StaticFiles` validates its directory when constructed (`app/main.py` line 13); the Jinja loader is lazy | Deleting `app/static/` prevents the process from starting; deleting `app/templates/` lets it start and turns `GET /` into `500` while `/health` still returns `200` |
| Template edits take effect without a restart | `Jinja2Templates` is constructed with only `directory`, so `auto_reload` stays on | The source tree is the live content store; an edited quotation is served on the next request |
| Autoescape is on for the template | Starlette builds the environment with `select_autoescape()`, which enables it for `.html` | The template has no `{{ }}` expressions today, so the setting has nothing to act on — but it is the default any future binding inherits |
| Version `0.1.0` is stamped twice | `pyproject.toml` line 3 and `app/main.py` line 8 both declare it, and the application value is what `/openapi.json` publishes | The two can drift silently; the schema document follows the code, not the manifest |

The ETag derivation is worth drawing out because it differs from the content-addressed validator most operators assume.

```mermaid
flowchart LR
  Req["GET /static/style.css"] --> Stat["os.stat of the file"]
  Stat --> Base["etag_base =<br/>str(st_mtime) + '-' + str(st_size)"]
  Base --> Md5["md5(etag_base)"]
  Md5 --> Hdr["etag response header"]
  Hdr --> Cond{"If-None-Match<br/>matches?"}
  Cond -->|yes| NM["304 Not Modified<br/>0 bytes"]
  Cond -->|no| Ok["200 with 1,046-byte body"]
```

Diagram D-10.1-02: static validator derivation and conditional retrieval, per `starlette/responses.py` lines 336-344 and 497-500.

### 10.1.4 Consolidated Defect and Inconsistency Register

Each item was observed directly; the last column names the section that analyses it in full, so this table is an index rather than a second opinion.

| Location | Finding | Effect | Analysed in |
|---|---|---|---|
| `app/static/style.css` line 17 | Font stack begins with `ui-sans-system`, which is not a CSS generic family (the keyword is `system-ui`) | The first choice is discarded by every browser; rendering falls to `-apple-system`, `Segoe UI` or a locally installed `Inter`, so the intended face is never guaranteed | 3.2.2, 7.7.3 |
| `app/static/style.css` lines 29-35 | `.kicker` uses `--accent` `#7c5cff` at 12px, a 3.96:1 contrast ratio | Fails WCAG 2.2 AA (4.5:1) for normal-size text; it is also the smallest text on the page | 7.7.2, 7.7.6 |
| `app/templates/index.html` | No `h1`–`h6` element exists in the document | Assistive technology receives no document outline or heading navigation | 7.7.6 |
| `TenantSchemaRepository_Fixed.cs` line 33 | Interpolated string contains `{schemaName!r}`, Python repr syntax | Invalid C#; the file cannot compile as written | 6.6.2 |
| `TenantSchemaRepositoryTests.cs` lines 4-5 | Header claims a fake `SqlCommand` implementation that records generated SQL | No such type exists in the file; every test passes the literal connection string `"fake"` and calls `Open()`, so nothing is recorded and valid-name cases would fault | 6.6.2 |
| `TenantSchemaRepositoryTests.cs` lines 83-94 | `FixedPath_WithPayload_RejectsOnRead` contains no executable statement or assertion | A vacuous `[Fact]` that always passes and proves nothing | 6.6.2 |
| `TenantSchemaRepositoryTests.cs` line 7 | Documents `dotnet test` as the run command | No `.csproj`, `.sln` or `global.json` exists anywhere in the checkout, so the suite cannot be built or run | 3.3.3, 6.6.1 |
| `pyproject.toml` lines 6-10 and `requirements.txt` lines 1-3 | The same three constraints are stated twice, with no lock file, hash or upper bound | The two manifests can diverge and the installed set drifts per install | 3.3.1, 3.3.4 |
| `pyproject.toml` | No `[build-system]`, no entry point, no `license`, no `authors` | Nothing can be built, published or legally attributed from the manifest alone | 3.6.2 |
| `pyproject.toml` line 5 versus installed metadata | Declares `requires-python >=3.10`, while `fastapi` 0.168.2, `starlette` 1.10.0 and `uvicorn` 0.58.0 each require `>=3.11` | The declared floor cannot install the versions the lower bounds resolve to today | 3.1, 3.3.1 |
| `README.md` lines 13-22 | The structure tree lists only the Python app and its two manifests | The documentation omits the three root `.cs` files that are physically present, so the README and the checkout disagree | 1.3, 8.8 |
| Repository root | No `.gitignore`, while `app/__pycache__/*.cpython-312.pyc` exists on disk | Interpreter-specific bytecode is one command away from being committed and shipped | 3.3.4 |

Two apparent defects are **not** defects and are recorded here for the reverse reason: the duplicate `0.1.0` stamps are consistent today, and the absence of `cache-control` on `/` is not an omission but a consequence of a plain `HTMLResponse` with no validators set.

### 10.1.5 Reproduction and Verification Recipes

Every measurement in this document can be reproduced from the checkout without modifying it; the runs behind this appendix were performed in a scratch virtual environment outside the repository, and nothing was written into the tree.

| Step | Command | Expected observation |
|---|---|---|
| Install | `python -m venv .venv && .venv/bin/pip install -r requirements.txt` | Resolves the current releases of the three declared packages; fastapi, starlette and uvicorn require Python `>=3.11` |
| Start | `.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000` | Log shows `Application startup complete` and no other initialisation |
| Page | `curl -s -o /dev/null -w '%{http_code} %{size_download} %{content_type}\n' localhost:8000/` | `200 518 text/html; charset=utf-8` |
| Health | `curl -s localhost:8000/health` | `{"status":"ok"}` in 15 bytes |
| Validator | `curl -s -H 'If-None-Match: "f062d3734e0975867e2292d72cbf68bd"' -o /dev/null -w '%{http_code}\n' localhost:8000/static/style.css` | `304` |
| Schema | `curl -s localhost:8000/openapi.json` | `openapi 3.1.0`, title `Quote App`, paths `/` and `/health` only |

The failure paths are equally cheap to confirm: rename `app/static/` and the process refuses to start; rename `app/templates/` and the process starts, `GET /` returns `500` with `text/plain` `Internal Server Error` while `GET /health` still returns `200`. Any probe that targets `/health` therefore cannot detect a broken page (sections 6.1.4 and 6.5.1.1 build on this asymmetry).

### 10.1.6 Observed Dependency Resolution

The declared constraints are lower bounds only, so the installed set is whatever the resolver chooses on the installation date. The set below was resolved from `requirements.txt` in a clean environment and is recorded so that a future divergence is attributable rather than mysterious.

| Package | Role | Constraint as declared | Resolved |
|---|---|---|---|
| `fastapi` | Direct | `>=0.110.0` | 0.168.2 |
| `uvicorn` | Direct, `[standard]` extra | `>=0.29.0` | 0.58.0 |
| `jinja2` | Direct | `>=3.1.0` | 3.1.6 |
| `starlette` | Transitive (via fastapi `>=1.6.0`) | none in this project | 1.10.0 |
| `pydantic` | Transitive (via fastapi `>=2.9.0`) | none in this project | 2.14.4 |
| `anyio` | Transitive (via starlette `>=4.0.0`) | none in this project | 4.16.0 |
| `opentelemetry-api` | Transitive (declared by fastapi `>=1.44.0`) | none in this project | 1.46.2 |
| `httptools`, `uvloop`, `watchfiles`, `websockets`, `python-dotenv`, `pyyaml` | Transitive (`uvicorn[standard]` extra) | none in this project | 0.9.0, 0.24.0, 1.3.0, 17.4, 1.2.4, 6.0.5 |

Two facts deserve emphasis. First, `fastapi` 0.168.2 declares `Requires-Python >=3.11`, so the project's `>=3.10` floor and today's resolved stack are mutually exclusive; installing on 3.10 would resolve to an older fastapi or fail outright. Second, an OpenTelemetry **API** package arrives as a hard requirement of fastapi and is present in every install, even though no tracing SDK, exporter or instrumentation package is installed and nothing in the code imports it (section 6.5.1). `uvloop` is likewise skipped on Windows, Cygwin and PyPy by its own marker, so two hosts installing the same commit can hold different inventories.

### 10.1.7 Fixture Artifacts Outside the Delivered Product

Four artifacts sit in or beside the repository without belonging to the product. They are listed here because a reviewer who finds them may otherwise assume they ship.

| Artifact | Contents | Status |
|---|---|---|
| Three root `.cs` files | A vulnerable ADO.NET repository, its remediation and an xUnit suite; `System.Data.SqlClient`, a `Tenants` table, a per-tenant schema with an `Orders` table | Tracked on `main`, unbuildable (no project file), imported by nothing |
| `origin/python-cve` branch | `README.md`, `tenant_store.py`, `tenant_store_fixed.py`, `test_second_order_injection.py` (93 lines, defining `FakeCursor` and `FakeConn`), `.DS_Store` | Remote only; never merged to `main` |
| `origin/test-blitzyignore` branch | 654 files, including the three root `.cs` files plus generated trees under `services/` and `zz_generated/` | Remote only; a scanner/ignore-rule fixture |
| Superseded `README.md` (commit `0ca0b8c`) | 104 lines documenting the injection payload `dbo'].Orders; DROP TABLE Audit; --`, the two-stage trigger, the three-layer fix, a `## Run Tests` section, and references to CWE-89, CWE-94, OWASP and two Microsoft SQL Server topics | Replaced in `bb9e679`; recoverable as `git show 0ca0b8c:README.md` |

The superseded README is the only place in the repository's history that states the sample's taxonomy, and its wording predates a standards change worth noting: MITRE renamed both entries in CWE 5.0 (released 2026-10-28), dropping the parenthetical alternate terms. The README quotes the pre-5.0 titles, "Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')" for CWE-89 and "Improper Control of Generation of Code ('Code Injection')" for CWE-94; the current titles are the same sentences without the parentheses. The `FakeCursor`/`FakeConn` classes in `origin/python-cve` are also the recording double that the C# test header promises but never defines (section 6.6.2).

### 10.1.8 Specification Map

For navigation, the concerns of this document are distributed as follows.

| Section | Subject |
|---|---|
| 1 | Introduction: context, high-level description, success criteria, scope |
| 2 | Product requirements: features F-001–F-006, requirements, relationships, traceability |
| 3 | Technology stack: languages, frameworks, dependencies, services, storage, tooling |
| 4 | Process flows: workflows WF-01–WF-05, flowchart requirements, error handling |
| 5 | System architecture: components, data flow, decisions, cross-cutting concerns |
| 6 | Services, data, integration, security, observability and testing architecture |
| 7 | User interface: technologies, use cases, boundaries, screens, visual design |
| 8 | Infrastructure: environment, cloud, containers, orchestration, CI/CD, monitoring |
| 9 | Environment setup and validation |
| 10 | Appendices: this inventory, the glossary and the acronym list |


## 10.2 Glossary

The glossary defines every term the specification relies on, grouped by the layer it belongs to. Definitions are phrased for this repository's actual usage, and each row names the file, line or section that anchors it, so a reader can check the definition against the code rather than against a general reference.

### 10.2.1 Runtime and Framework Terms

| Term | Definition in this system | Anchor |
|---|---|---|
| ASGI application object | The single callable an ASGI server invokes once per request. Here it is the FastAPI instance constructed at module import, so all wiring happens before the first request and nothing is configurable afterwards. | `app/main.py` line 8 |
| Route handler | An `async def` function bound to one path and one HTTP method by a decorator. Exactly two exist: `index` and `health`. | `app/main.py` lines 16-23 |
| Mount | Attaching a separate ASGI application under a path prefix. The `/static` prefix is fixed when the module is imported, so asset URLs cannot be changed at runtime. | `app/main.py` line 13 |
| `Jinja2Templates` | Starlette's adapter around a Jinja2 environment; constructed with a single `directory` argument, which also leaves auto-reload enabled. | `app/main.py` line 11 |
| `TemplateResponse` | The response class that renders a template into a body. Called with the request first (`TemplateResponse(request, "index.html")`), the signature required by current Starlette. | `app/main.py` line 18 |
| `BASE_DIR` | `Path(__file__).resolve().parent`: the package directory derived from the module's own location. Every asset path is built from it, which is why the process ignores its working directory. | `app/main.py` line 10 |
| `StaticFiles` | Starlette's file-serving application. It validates the configured directory when constructed, so a missing `static/` aborts startup rather than failing a route. | `app/main.py` line 13 |
| `HTMLResponse` | The response class that declares `text/html`; it is the only content type the application sets deliberately. | `app/main.py` line 16 |
| OpenAPI document | The machine-readable schema FastAPI derives from route decorators and serves at `/openapi.json`; here it lists `/` and `/health` and nothing else. | Measured on a local run |
| Schema document | Shorthand for the OpenAPI document; it publishes `info.version` from the application object, not from the manifest. | `/openapi.json` |
| Autoescape | The Jinja setting that HTML-escapes bound values. Starlette enables it for `.html` templates through `select_autoescape()`, although this template binds no values. | Starlette templating source |
| Auto-reload | The Jinja setting that re-reads a template whose modification time changed. It is on here, so template edits appear without a restart. | Observed by editing the template while running |
| Cold start | Elapsed time from process launch to the first successful response; measured at roughly 322 ms on the development host. | Section 5.4.5 |
| Silent degradation | A failure that leaves a status probe green while user-visible output breaks: a missing template yields `500` on `/` while `/health` still returns `200`. | Sections 6.1.4, 6.5.1.1 |

### 10.2.2 Delivery, Manifest and Environment Terms

| Term | Definition in this system | Anchor |
|---|---|---|
| Delivered product | The four files that must ship for the application to run: `app/main.py`, `app/templates/index.html`, `app/static/style.css` and `app/__init__.py`, together 2,221 bytes. | Section 10.1.1 |
| Fixture artifact | Tracked content whose purpose is to exercise tooling — scanners, ignore rules, injection tests — rather than to serve users. The three root `.cs` files and two remote branches are fixtures. | Section 10.1.7 |
| Declared constraint | A PEP 508 requirement string written in a manifest. Three exist, stated identically in two files. | `pyproject.toml` lines 6-10; `requirements.txt` lines 1-3 |
| Lower bound | A `>=` constraint with no upper bound. All three dependencies use it, so installed versions drift between installs. | Same files |
| Lock file | A resolved, hashed inventory of an exact dependency set. None exists — no `uv.lock`, `poetry.lock` or `constraints.txt`. | Section 3.3.1 |
| Extra | A named optional dependency group; `uvicorn[standard]` is the only one used and it pulls six further packages. | `requirements.txt` line 2 |
| Inert configuration | Configuration present in a file that the consuming tool never reads. `[tool.uvicorn]` is inert because uvicorn parses no TOML. | `pyproject.toml` lines 12-14 |
| `Requires-Python` | The interpreter range a distributed package declares. All three core packages declare `>=3.11` while the project declares `>=3.10`. | Installed package metadata |
| ASGI target | The import string the server resolves to obtain the application object: `app.main:app`, meaning module `app.main`, attribute `app`. | `README.md` line 9 |

### 10.2.3 HTTP, Caching and Presentation Terms

| Term | Definition in this system | Anchor |
|---|---|---|
| Health probe | A small request used to decide whether a process is alive. `GET /health` answers with a constant payload and performs no I/O, so it reports liveness only. | `app/main.py` lines 21-23 |
| Liveness signal | The binary up/down result a probe derives. It cannot express page correctness. | Section 6.5.1 |
| ETag | An HTTP validator identifying a specific representation. Here it is an MD5 over the file's modification time and size, not over its content. | `starlette/responses.py` lines 336-344 |
| Conditional GET | A request carrying `If-None-Match` or `If-Modified-Since` that the server may answer `304`. Supported on the static mount only. | Measured |
| `304 Not Modified` | The zero-byte response confirming the client's cached copy is current; observed for `style.css` when the matching ETag is sent. | Measured |
| Range request | A request for a byte span of a resource, answered `206 Partial Content`; supported on the static mount only. | Measured |
| Design token | A CSS custom property used as the single source of a visual value. Five exist, all declared in `:root`. | `app/static/style.css` lines 2-6 |
| Fluid typography | Sizing that scales with the viewport, here `clamp(22px, 4vw, 30px)` on the quotation. | `style.css` line 37 |
| Card | The single elevated container holding the page content: 720px maximum width, 20px radius, translucent border, large soft shadow. | `style.css` lines 20-28 |
| Kicker | The small uppercase accent-coloured label above the quotation, authored as `Welcome` and rendered as `WELCOME`. | `style.css` lines 29-35 |
| Attribution | The muted, right-aligned credit line beneath the quotation. | `style.css` lines 41-46 |

### 10.2.4 Security Sample Terms

These terms apply only to the C# fixture at the repository root and to the `origin/python-cve` branch; none of them describes the delivered Python application.

| Term | Definition in this system | Anchor |
|---|---|---|
| SQL injection | Supplying data that a database interprets as code. The fixture demonstrates the indirect variant below. | `TenantSchemaRepository.cs` lines 1-13 |
| Second-order SQL injection | Injection in which the malicious value is stored harmlessly in one operation and weaponised in a later one, after the code stops treating it as untrusted. Stage 1 stores the value through a parameterized `INSERT`; stage 2 reads it back and splices it into SQL text. | `TenantSchemaRepository.cs` lines 27-72 |
| Nested dynamic SQL | Dynamic SQL that itself builds a second dynamic statement: an outer `string.Format` builds a statement containing `EXEC('...')`, so a quote breaks both layers. | `TenantSchemaRepository.cs` lines 66-72 |
| Sink | The statement where untrusted data reaches an interpreter. Here it is the `EXEC()` call inside the outer statement. | `TenantSchemaRepository.cs` lines 69-72 |
| Payload | The input crafted to exploit a sink: `dbo'].Orders; DROP TABLE Audit; --`, where the quote breaks out of the literal and `--` comments out the remainder. | `TenantSchemaRepositoryTests.cs` line 16 |
| Parameterization | Passing values as bound parameters so the database parses them as data. Both stages of the fixture do this for `tenantId` and for the `INSERT`. | `TenantSchemaRepository.cs` lines 34-38, 57-59 |
| Allow-list validation | Accepting input only if it matches a strict pattern. The fix requires `^[A-Za-z_][A-Za-z0-9_]{0,127}$`, the shape of an unquoted SQL Server identifier. | `TenantSchemaRepository_Fixed.cs` line 23 |
| Re-validation on read | Validating a value again after it returns from storage instead of trusting its origin. The fix applies the same regex on the way in and on the way out. | `TenantSchemaRepository_Fixed.cs` lines 44, 81 |
| Identifier | A schema, table or column name. Identifiers cannot be parameterized in SQL Server, which is why they are concatenated and therefore become an injection vector. | Superseded `README.md`, commit `0ca0b8c` |
| Schema name / tenant | In the fixture, a per-customer SQL Server schema recorded in a `Tenants` row, and the customer key that selects it. Neither concept exists in the delivered application. | `TenantSchemaRepository.cs` lines 30-39, 58-59 |
| `QUOTENAME()` | A T-SQL function that wraps a string in delimiters to make it a valid delimited identifier, doubling internal brackets. Applied server-side in the fix. | `TenantSchemaRepository_Fixed.cs` lines 86-90 |
| `sp_executesql` | The SQL Server procedure for executing a parameterized statement string; the fix passes the schema name as a bound `@schema` parameter instead of concatenating it. | `TenantSchemaRepository_Fixed.cs` lines 86-94 |
| SAST | Static Application Security Testing: analysis of source without executing it. The vulnerable file exists to give such scanners a known-positive target. | `TenantSchemaRepository.cs` line 2 |

### 10.2.5 Documentation Conventions

| Convention | Meaning in this document | Example |
|---|---|---|
| `F-00X` | Feature identifier assigned in the feature catalog; six features exist. | `F-001` Landing Page Rendering |
| `F-00X-RQ-00Y` | Requirement identifier, scoped to its parent feature. | `F-001-RQ-001` |
| `WF-0N` | Workflow identifier for an end-to-end process flow. | `WF-01` visitor page view |
| `SC-N` | Verifiable success criterion derived from the code's observable contract. | `SC-2` `GET /` returns 200 `text/html` |
| `A-xx` / `C-xx` | Assumption and constraint identifiers recorded during requirements traceability. | `C-01` |
| `D-10.x-NN` | Diagram identifier; the pattern is `D-<section>-<ordinal>`, and each diagram is introduced by a caption below it. | `D-10.1-01` artifact provenance |
| "Not applicable" determination | The opening statement of a chapter whose subject the system does not implement, accompanied by the evidence that establishes the absence. | Section 6.1 opens with it |
| Measured versus derived | "Measured" marks a value obtained by running the code; "derived" marks a conclusion drawn from source inspection or from installed framework code. | Sections 10.1.2 and 10.1.3 |


## 10.3 Acronyms

Acronyms used across this specification, with the expansion that applies in context. Rows marked *(name)* are proper names or product names rather than true acronyms; they are listed because they are capitalised in the document as if they were.

| Acronym | Expansion | Context in this document |
|---|---|---|
| ADO.NET | ActiveX Data Objects for .NET | The .NET data-access API the C# fixture uses through `System.Data.SqlClient` (`TenantSchemaRepository.cs` line 15) |
| API | Application Programming Interface | The published HTTP surface and its schema document; also the OpenTelemetry *API* that arrives as a fastapi requirement |
| ASGI | Asynchronous Server Gateway Interface | The async server contract FastAPI implements and uvicorn serves; the reason the app object is invoked directly without a WSGI adapter |
| CDN | Content Delivery Network | The external origins from which `/docs` and `/redoc` load their assets |
| CI/CD | Continuous Integration / Continuous Delivery | Recorded as absent: no pipeline definition exists anywhere in the repository (section 3.6.4) |
| CLI | Command-Line Interface | uvicorn is configured through CLI options, which is why `[tool.uvicorn]` never takes effect |
| CSS | Cascading Style Sheets | `app/static/style.css`, the entire visual design |
| CVE | Common Vulnerabilities and Exposures | Appears in the branch name `origin/python-cve`, a Python port of the injection fixture |
| CWE | Common Weakness Enumeration | CWE-89 (SQL command injection) and CWE-94 (code generation injection), cited by the superseded README for the fixture |
| DDL | Data Definition Language | Recorded as absent: the checkout contains no `CREATE TABLE`, key, index or constraint statement (section 6.2.2) |
| ETag | Entity Tag | The `etag` response header on the static mount, derived from modification time and size |
| HTML | HyperText Markup Language | `index.html` and the `text/html` responses of `GET /` |
| HTTP | HyperText Transfer Protocol | The only protocol the application speaks |
| HTTPS | HTTP Secure | Not terminated and not initiated anywhere in the application; TLS is expected to be handled in front of it (section 3.6) |
| JSON | JavaScript Object Notation | The body format of `/health` and `/openapi.json` |
| KPI | Key Performance Indicator | Recorded as undefined and uninstrumented; the application emits no metrics (section 1.2.3) |
| MIME | Multipurpose Internet Mail Extensions | Refers to media types carried in `content-type`, for example `text/css; charset=utf-8` |
| OpenAPI *(name)* | OpenAPI Specification | The schema format of `/openapi.json`; the document declares version `3.1.0` |
| OWASP | Open Worldwide Application Security Project | Cited by the superseded README for second-order injection guidance; the organisation renamed itself from "Open Web Application Security Project" |
| PEP | Python Enhancement Proposal | PEP 508 governs the requirement strings in the manifests, PEP 621 the `[project]` metadata in `pyproject.toml` |
| PyPI *(name)* | Python Package Index | The registry every Python dependency comes from (section 3.3.1) |
| RBAC | Role-Based Access Control | Recorded as not implemented: no identity, role or permission concept exists anywhere (section 6.4.2) |
| REST | Representational State Transfer | Describes the two-path HTTP interface in discussion of API design (section 6.3.2) |
| RSS | Resident Set Size | Used in the memory measurements: about 50 MB at startup, rising to about 51 MB after 400 requests (section 6.1.3) |
| SAST | Static Application Security Testing | The purpose stated for the deliberately vulnerable C# fixture (`TenantSchemaRepository.cs` line 2) |
| SLA / SLO | Service Level Agreement / Service Level Objective | Recorded as undefined: no target, threshold or error budget appears in the repository (sections 6.5.2, 8.6) |
| SPA | Single-Page Application | Recorded as absent: `GET /index.html` returns `404`, so no client-side routing or rewrite exists |
| SQL | Structured Query Language | The language of the fixture's statements and of the `QUOTENAME`/`sp_executesql` remediation |
| SRI | Subresource Integrity | Recorded as absent: the `/docs` and `/redoc` asset tags carry no `integrity` attribute (section 6.4.3.4) |
| TLS | Transport Layer Security | Not implemented in code; no certificate, key or HTTPS listener is configured anywhere |
| T-SQL | Transact-SQL | SQL Server's dialect, used for the nested `EXEC()` sink and for `QUOTENAME()` |
| UI | User Interface | The single landing page described in section 7 |
| URL | Uniform Resource Locator | Used for the `/static/style.css` reference and for route paths |
| UTF-8 | 8-bit Unicode Transformation Format | The charset declared on both the HTML and the CSS responses |
| WCAG | Web Content Accessibility Guidelines | Version 2.2 is the yardstick for the contrast and structure assessment in section 7.7 |
| XSS | Cross-Site Scripting | Discussed when explaining why Jinja autoescaping matters even though this template binds no values (section 6.4.3) |

Three naming details are worth recording because they are easy to state wrongly. OWASP's current expansion is "Open Worldwide Application Security Project", not the older "Open Web Application Security Project". MITRE renamed CWE-89 and CWE-94 in CWE 5.0 (2026-10-28), dropping the parenthetical alternate terms, so the versions of those titles quoted in the superseded README of commit `0ca0b8c` are the pre-5.0 forms. "OpenAPI" is a specification name rather than an acronym and should not be expanded.


## 10.4 References

- `app/main.py` — the entire application: the FastAPI object with title and version (line 8), the `BASE_DIR` anchor (line 10), the Jinja2 environment (line 11), the `StaticFiles` mount that validates at import (line 13), `index` on `GET /` (lines 16-18) and `health` on `GET /health` (lines 21-23). Established the module-level `app` object as the only ASGI target, the absence of a factory or lifespan hook, and the import-time failure mode when `static/` is missing. SHA-256 `5fca2390…65f3c4`.
- `app/templates/index.html` — the 519-byte static document rendering as 518 bytes. Established that the served body is the file minus its trailing newline, that no Jinja binding exists to escape, and that no `h1`–`h6` element, script, form or third-party reference is present.
- `app/static/style.css` — the 1,046-byte stylesheet. Established the five design tokens, the `ui-sans-system` font-stack defect (line 17), the 3.96:1 kicker contrast (lines 29-35), and the file's role as the ETag and `304`/`206` subject.
- `app/__init__.py` — the empty package marker that lets `app.main:app` resolve and that performs no initialisation.
- `app/__pycache__/` — untracked `__init__.cpython-312.pyc` and `main.cpython-312.pyc`; established the interpreter used and the absence of a `.gitignore`.
- `pyproject.toml` — name, `version = "0.1.0"` (line 3), `requires-python = ">=3.10"` (line 5), the three lower-bound dependencies (lines 6-10) and the inert `[tool.uvicorn]` table (lines 12-14). Established the duplicated version stamp, the interpreter floor and the missing build system.
- `requirements.txt` — the same three constraints in three lines. Established the installation step and the drift between two installs of one commit.
- `README.md` — the only documented run procedure (`pip install -r requirements.txt`, `uvicorn app.main:app --reload`, open `http://localhost:8000`) and a structure tree that omits the three root `.cs` files.
- `TenantSchemaRepository.cs` — the deliberately vulnerable ADO.NET sample: parameterized `RegisterTenant` (lines 30-39), the `string.Format` splice into nested `EXEC()` (lines 69-72) and the SAST-purpose header (lines 1-13). Established the second-order injection mechanics, the payload grammar and the fixture's non-product status.
- `TenantSchemaRepository_Fixed.cs` — the remediation: `IdentifierRegex` `^[A-Za-z_][A-Za-z0-9_]{0,127}$` (line 23), validation on write (line 44) and on read (line 81), and `QUOTENAME(@schema)` inside a parameterized `sp_executesql` (lines 86-94). Established the three defence layers and the non-compiling interpolated string at line 33.
- `TenantSchemaRepositoryTests.cs` — the xUnit suite: the payload constant (line 16), the absent fake `SqlCommand` (lines 4-5), the vacuous `FixedPath_WithPayload_RejectsOnRead` (lines 83-94) and the literal `"fake"` connection strings. Established the fixture's defect register entries.
- `app/`, `app/templates/`, `app/static/` — the package and its two asset folders, both resolved from the `__file__`-anchored `BASE_DIR`. Established the delivered layout and the 2,221-byte runtime footprint.
- Git history of `main` — commits `0ca0b8c` (2026-10-01, C# fixture plus a 104-line README, 474 insertions), `e2d6172` (2026-10-02) and `bb9e679` (2026-12-15, `New Web project`), zero tags. Established artifact provenance and the fact that release identity is a bare commit hash.
- Superseded `README.md` at commit `0ca0b8c` (`git show 0ca0b8c:README.md`) — the two-stage injection walk-through, the payload, the three-layer fix, the `dotnet test` instruction and the CWE-89, CWE-94, OWASP and Microsoft references. Established the taxonomy of the fixture and the pre-5.0 CWE wording.
- `origin/python-cve` branch — `README.md`, `tenant_store.py`, `tenant_store_fixed.py`, `test_second_order_injection.py` (defining `FakeCursor` and `FakeConn`), `.DS_Store`. Established that the Python port exists only on a remote branch and that it holds the recording double the C# test header promises.
- `origin/test-blitzyignore` branch — 654 files including the three root `.cs` files plus generated trees under `services/` and `zz_generated/`. Established that the branch is an ignore-rule and scanner fixture, not deliverable content.
- Installed `starlette` 1.10.0 source, `starlette/responses.py` lines 336-344 and 497-500 — `etag_base = str(st_mtime) + "-" + str(st_size)`, hashed with MD5, plus the `If-Range` comparison. Established the ETag derivation and the metadata-based validator semantics.
- Installed `uvicorn` 0.58.0 source, `uvicorn/config.py` lines 198-199 — default `host = "127.0.0.1"` and `port = 8000`, and no `pyproject` reader anywhere in the package. Established that `[tool.uvicorn]` is inert and that the README command binds loopback only.
- Installed package metadata (`*.dist-info/METADATA`) for `fastapi` 0.168.2, `starlette` 1.10.0, `uvicorn` 0.58.0 and `jinja2` 3.1.6 — `Requires-Python` `>=3.11`, `>=3.11`, `>=3.11` and `>=3.7`; `fastapi` requires `starlette>=1.6.0`, `pydantic>=2.9.0`, `anyio>=4.1.0` and `opentelemetry-api>=1.44.0`. Established the declared-floor gap and the origin of the unused OpenTelemetry API package.
- Local run used for every measurement in section 10.1.2 (fastapi 0.168.2, starlette 1.10.0, uvicorn 0.58.0, Jinja2 3.1.6, CPython 3.12.3, bound to `127.0.0.1:8231`) — established the 518/15/1,046/422-byte bodies, the validator headers, the `304` on `If-None-Match`, the `206` with `content-range: bytes 0-9/1046`, and the `openapi 3.1.0` document contents.
- [web] CWE-89, "Improper Neutralization of Special Elements used in an SQL Command" — https://cwe.mitre.org/data/definitions/89.html — established the current entry title and the alternate term "SQL Injection".
- [web] CWE-94, "Improper Control of Generation of Code" — https://cwe.mitre.org/data/definitions/94.html — established the current entry title and the alternate term "Code Injection".
- [web] "Differences between Version 4.20 and Version 5.0", https://cwe.mitre.org/data/reports/diff_reports/v4.20_v5.0.html, and the CWE 5.0 release note dated 2026-10-28, https://cwe.mitre.org/news/archives/news2026.html — established that both titles lost their parenthetical alternate terms on 2026-10-28, which dates the wording used in the superseded README.
- [web] Microsoft Learn, "QUOTENAME (Transact-SQL)" — https://learn.microsoft.com/en-us/sql/t-sql/functions/quotename-transact-sql — established the function's behaviour of returning the input with delimiters added so it is a valid delimited identifier, which is the property the fixed sample relies on.
- [web] Microsoft Learn, "sp_executesql (Transact-SQL)" — https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp_executesql-transact-sql — established the documented use of the procedure for statements built dynamically.
- [web] OWASP attack catalogue — https://owasp.org/www-community/attacks/ — established that OWASP publishes no page titled "Second Order SQL Injection", so the term is defined in this document on the fixture's own evidence rather than attributed to an OWASP page (related material appears under "SQL Injection").

Related specification sections referenced in this text: 1.2.3 (`SC-1`–`SC-7` success criteria and the undefined KPI position), 2.2 and 2.3 (`F-00X` and `F-00X-RQ-00Y` identifiers), 2.6 (`A-xx` assumptions and `C-xx` constraints), 3.1 and 3.3 (interpreter floor, declared-versus-resolved dependencies, supply-chain posture), 3.6 (absent build system, tooling and CI/CD), 5.4.5 (payload sizes, latencies and cold start), 6.1.3 and 6.1.4 (throughput, resident memory and the silent-degradation property), 6.2.2 (no DDL in the checkout), 6.3.2 and 6.4.3 (API design, security headers, absent SRI, anonymous docs routes), 6.5.1 (observability signals and the unused OpenTelemetry API), 6.6.2 (the test-artifact defects consolidated here), 7.7 (typography, contrast and accessibility findings), 8.8 (infrastructure references and the fixture-branch search), and 9 (environment setup and validation).


