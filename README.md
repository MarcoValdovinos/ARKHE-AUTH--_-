# ARKHE-AUTH

**Post-Quantum Human-AI Attribution Protocol with 51/49 Governance**

[![CII Best Practices](https://bestpractices.coreinfrastructure.org/projects/17420/badge)](https://bestpractices.coreinfrastructure.org/projects/17420)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/MarcoValdovinos/ARKHE-AUTH--_-/badge)](https://scorecard.dev/viewer/?uri=github.com/MarcoValdovinos/ARKHE-AUTH--_-) [![deps.dev](https://img.shields.io/badge/deps.dev-arkhe--auth-blue)](https://deps.dev/pypi/arkhe-auth) [![Socket](https://socket.dev/pypi/package/arkhe-auth/badge)](https://socket.dev/pypi/package/arkhe-auth)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## What it does

ARKHE-AUTH is a forensic API for auditing AI agents. It provides:

- **HMAC verification** — tamper-evident records of agent actions
- **Hash chain** — cryptographic proof of ordering and integrity
- **Post-Quantum ready** — ML-DSA-87 and ML-KEM-768 for future-proof signing
- **51/49 governance** — on-chain smart contracts that enforce human-majority decisions

## Problem it solves

Current AI agent frameworks cannot prove *what* an agent did, *when*, or *who* authorized it. ARKHE-AUTH provides cryptographic non-repudiation for every action, anchored to Bitcoin via OpenTimestamps.

## Quick start

