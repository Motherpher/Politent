# Supabase persistence — domain applicability

**Status:** documentation / candidate; no runtime connection or authority granted. **Date:** 2026-12-13.

## Intended use

Versioned electoral observations and geographic references; keep latent estimates, model outputs and observed facts distinct.

A PostgreSQL/PostGIS backend such as Supabase may support approved data and reproducible analysis; no deployment or particular hosting environment is asserted. Domain source authority and existing publication gates remain unchanged.

## Boundaries and acceptance

Store compact structured records, stable IDs, source versions, rights and evidence hashes; keep bulk originals/artifacts in approved file custody. No automatic import, private data publication, browser privileged key, cross-domain writes or new runtime permissions. Require explicit owner approval, scoped roles and RLS, migration tests, capacity and restore review, source traceability and applicable governance before live access. Existing holds remain. Full source/evidence acceptance is separate.
