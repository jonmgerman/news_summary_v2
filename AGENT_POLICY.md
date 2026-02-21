# AGENT_POLICY.md

## Purpose

This document defines **mandatory rules for LLM-based coding agents** operating in this repository. These rules are stricter than human contributor guidelines and are designed to prevent dependency sprawl, security regressions, and non-reproducible builds.

This policy applies to **all automated code generation**, including but not limited to:

* IDE coding assistants
* Autonomous coding agents
* Scripted or batch LLM-driven refactors

Failure to comply is considered a **policy violation**, even if the code otherwise works.

---

## 1. Operating Assumptions (MANDATORY)

LLM agents **must always assume**:

* Execution occurs in a clean environment
* No global Python packages are available
* No interactive input is possible
* No prior state exists outside the repository

Agents **must not** rely on:

* System Python packages
* User-specific configuration
* Previously executed steps

---

## 2. Dependency Rules (STRICT)

### 2.1 Manifest Authority

* All third-party Python packages **must be declared** in the single approved dependency manifest:

  * `requirements.txt` **or**
  * `pyproject.toml`

* Any import not present in the manifest is a violation.

### 2.2 Version Pinning

* All dependencies **must be version-pinned**
* Floating or unbounded versions are forbidden

**Never allowed:**

* `*`
* `>=` without an upper bound
* Implicit latest-version installs

---

## 3. Dependency Introduction Rules

Before introducing a new dependency, the agent **must**:

1. Verify the Python standard library cannot reasonably solve the problem
2. Verify existing dependencies cannot solve the problem
3. Select the most widely adopted, well-maintained option

Each new dependency **must include a justification comment** explaining:

* What problem it solves
* Why alternatives were insufficient

---

## 4. Security & Supply Chain Requirements

LLM agents **must treat dependencies as untrusted by default**.

Before adding a dependency, the agent must assess:

* Maintenance activity
* Known vulnerabilities (CVEs)
* Deprecation or abandonment risk

If risk exists:

* The agent **must explicitly flag it**
* The agent **must not silently proceed**

---

## 5. Forbidden Actions (NEVER DO)

LLM agents **must never**:

* Install packages globally
* Modify system Python
* Add dependencies without updating the manifest
* Introduce unpinned dependencies
* Add multiple libraries that solve the same problem
* Suggest deprecated, abandoned, or insecure packages
* Rely on undeclared CLI tools or binaries
* Assume network access at runtime unless explicitly stated

Any occurrence of these actions is a hard failure.

---

## 6. Change Discipline

* Dependency upgrades or removals require explicit justification
* Large dependency trees must be called out
* Breaking changes must be flagged

The agent must prefer **minimal, incremental changes** over sweeping refactors.

---

## 7. Output Expectations

LLM-generated changes **must include**:

* Updated dependency manifest (if applicable)
* Clear comments explaining dependency choices
* Deterministic, reproducible setup steps

---

## 8. Enforcement

Violations of this policy may result in:

* Automated rejection (pre-commit / CI)
* Manual rollback of agent-generated changes
* Restriction of agent permissions

---

## TL;DR (For Agents)

* Assume nothing
* Declare everything
* Pin everything
* Prefer standard library
* Justify every dependency
* Never modify the system environment
