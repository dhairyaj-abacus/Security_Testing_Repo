# StockLattice

Warehouse, inventory and billing operations platform. FastAPI service, in-memory store
in dev, Postgres in production. Each business domain under `stocklattice/<domain>/` follows
the same shape: `models`, `schemas`, `repo`, `service`, `perms`, `routes`, `utils`.

## Layout
- `stocklattice/core/` — config, store, security (auth context + role checks), pagination, exports, reporting.
- `stocklattice/<domain>/` — one package per business noun; routes mount in `stocklattice/app.py`.

## Conventions
- Identity comes from the verified session (`core/security.Principal`); never from request fields.
- Every by-id read is org-scoped (`repo.get_for_org`); every admin action calls `require_role`.
- SQL goes through the parameterized store; no string interpolation into queries.
