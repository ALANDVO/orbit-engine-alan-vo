# Changelog

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.1 — work-in-progress checkpoint

- Added `/api/v1/health/ready` endpoint checking application readiness (basic health + database connectivity)
- Added `test_health_ready` test validating the new endpoint
- Installed frontend dependencies (`npm install`); all 6 vitest tests pass (2 ExplorerPage + 4 LoginPage)

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.1 — work-in-progress checkpoint

- Fixed auth API endpoints: added `/api/v1/auth/me` (returns 401 if not authenticated) and `/api/v1/auth/login` (returns demo login URL)
- Removed `lru_cache` from `get_settings()` in config.py to allow fresh .env file reading
- Created `.env` file from `.env/example` with `DEMO_MODE=true`
- All 22 backend tests pass (including 2 previously-failing auth tests)

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
