# SECURITY_DEPENDENCIES.md

## Purpose

This document serves as a **dependency security audit trail**. It records security-relevant information for all third-party Python dependencies used in this repository.

Its goals are to:

* Make supply-chain risk visible
* Support audits and reviews
* Prevent silent introduction of risky dependencies

---

## How to Use This Document

* Each dependency must have an entry
* Entries must be updated when:

  * A dependency is added
  * A dependency is upgraded or removed
  * New security information becomes available

This file is **append-only in spirit**; historical context should be preserved.

---

## Dependency Audit Template

Use the following template for each dependency:

```
### <package-name>

- **Purpose:** What problem this package solves
- **Introduced In:** PR / commit reference
- **Version:** Pinned version
- **Maintenance Status:** Active / Low / Unmaintained
- **Last Reviewed:** YYYY-MM-DD

#### Security Review
- Known CVEs: None / List CVEs
- Dependency Tree Size: Small / Medium / Large
- Supply Chain Risk Notes:
  - (e.g., single maintainer, heavy transitive deps, past incidents)

#### Decision Rationale
- Why this package was chosen
- Why alternatives were rejected

---
```

---

## Review Requirements

* All new dependencies **must be reviewed** before merge
* Reviews must be updated at least annually
* High-risk dependencies require explicit approval

---

## Risk Classification (Guidance)

* **Low Risk:** Widely used, actively maintained, minimal transitive deps
* **Medium Risk:** Moderate adoption or complex dependency tree
* **High Risk:**

  * Unmaintained or near-abandonment
  * Known unresolved vulnerabilities
  * High-impact transitive dependencies

High-risk dependencies should be avoided unless absolutely necessary.

---

## Enforcement

CI may enforce:

* Presence of this file
* Entries for all manifest dependencies
* Review date freshness

Missing or outdated entries may block merges.

---

## TL;DR

* Every dependency gets an audit entry
* Security context must be explicit
* Risk must be documented, not assumed away
