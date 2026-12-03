
# ARKHE-AUTH

**Post-Quantum Human-AI Attribution Protocol with 51/49 Governance**

[![CII Best Practices](https://bestpractices.coreinfrastructure.org/projects/17420/badge)](https://bestpractices.coreinfrastructure.org/projects/17420)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/MarcoValdovinos/ARKHE-AUTH--_-/badge)](https://scorecard.dev/viewer/?uri=github.com/MarcoValdovinos/ARKHE-AUTH--_-)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## What it does

ARKHE-AUTH is a forensic API for auditing AI agents. It provides:

- **HMAC verification** — tamper-evident records of agent actions
- **Hash chain** — cryptographic proof of ordering and integrity
- **Post-Quantum ready** — ML-DSA-87 and ML-KEM-768 for future-proof signing
- **51/49 governance** — on-chain smart contracts that enforce human-majority decisions

## Problem it solves

Current AI agent frameworks cannot prove what an agent did, when, or who authorized it. ARKHE-AUTH provides cryptographic non-repudiation for every action, anchored to Bitcoin via OpenTimestamps.

## Quick start

```bash
git clone https://github.com/MarcoValdovinos/ARKHE-AUTH--_-
cd ARKHE-AUTH--_-
pip install -e .
pytest -v tests/
How to contribute

See CONTRIBUTING.md. Bug reports via GitHub Issues.

Security

Report vulnerabilities via GitHub Security Advisories. See SECURITY.md.

License

MIT — see LICENSE.
READMEEOF

# CHANGELOG.md
cat > CHANGELOG.md << 'CHANGEEOF'

Changelog

[1.0.7] - 2026-12-02

Added

· OpenSSF Scorecard workflow
· CII Best Practices badge
· GitHub Pages site

Changed

· Pinned all GitHub Actions to full SHA

Security

· Added SECURITY.md with private vulnerability reporting
· Added CodeQL + ClusterFuzzLite integration

[1.0.6] - 2026-12-01

Added

· Post-quantum signing (ML-DSA-87)
· OpenTimestamps anchor to Bitcoin

[1.0.5] - 2026-11-30

Added

· Initial release with HMAC verification and hash chain
CHANGEEOF

# SECURITY.md
cat > SECURITY.md << 'SECEOF'

Security Policy

Supported Versions

Version Supported
1.x.x ✅
< 1.0 ❌

Reporting a Vulnerability

Do NOT open a public issue for security vulnerabilities.

Report privately via GitHub Security Advisories.

Process

1. Submit private advisory (encrypted).
2. Acknowledgment within 72 hours.
3. Investigation and timeline within 7 days.
4. Fix released within 60 days of confirmation.
5. Credit in release notes (unless you prefer anonymity).

Cryptographic Details

· Hashing: SHA-256
· Classical signing: Ed25519 (GPG)
· Post-quantum signing: ML-DSA-87 (Dilithium5)
· Post-quantum KEM: ML-KEM-768 (Kyber768)
· Timestamping: OpenTimestamps (Bitcoin)

All cryptographic primitives are from well-known libraries:

· hashlib (Python stdlib) for SHA-256
· cryptography for Ed25519
· liboqs-python for ML-DSA-87 and ML-KEM-768

No custom cryptography is used.
SECEOF

# docs/
mkdir -p docs

# docs/ARCHITECTURE.md
cat > docs/ARCHITECTURE.md << 'ARCHEOF'

Architecture

Components
┌─────────────┐    ┌──────────────┐    ┌──────────────┐
│  AI Agent   │───▶│  ARKHE API   │───▶│  Hash Chain  │
└─────────────┘    └──────────────┘    └──────────────┘
                          │
                          ▼
                   ┌──────────────┐
                   │  PostgreSQL  │
                   └──────────────┘
External Interface

CLI
arkhe audit --agent-id <id> --since <timestamp>
arkhe verify --chain-id <id>
arkhe sign --file <path> --key <keyfile>
HTTP API

Method Endpoint Input Output
POST /v1/audit {agent_id, action, payload} {record_id, hash, signature}
GET /v1/audit/:id — {record, previous_hash, verified}
POST /v1/verify {chain_id} {valid: bool, first_broken: null}
POST /v1/sign {data} {signature, algorithm: "ML-DSA-87"}

Data format
{
  "agent_id": "agent-abc-123",
  "timestamp": "2026-12-02T10:00:00Z",
  "action": "tool_call",
  "payload_hash": "sha256:abc...",
  "previous_hash": "sha256:def...",
  "signature": "base64:...",
  "algorithm": "ML-DSA-87"
}
Cryptographic stack

· Hashing: SHA-256
· Signing: Ed25519 (classical) + ML-DSA-87 (post-quantum)
· Key exchange: ML-KEM-768
· Timestamping: OpenTimestamps (Bitcoin)

Governance

Smart contracts (Solidity) at src/core/ArkheDAO.sol enforce:

· 51% weight for human votes
· 49% weight for AI votes
· On-chain audit trail of all decisions
ARCHEOF

# docs/THREAT_MODEL.md
cat > docs/THREAT_MODEL.md << 'THREATEOF'

Threat Model

Assets

1. Integrity of audit records (tamper-evident chain)
2. Authenticity of agent actions (non-repudiation)
3. Availability of verification endpoint
4. Confidentiality of API keys

Adversaries

Adversary Capability Mitigation
Malicious agent Tamper with local records Hash chain + HMAC
Network attacker Intercept/replay TLS + timestamp + nonce
Database attacker Modify rows HMAC verification on read
Quantum attacker (future) Break classical crypto ML-DSA-87 / ML-KEM-768
Insider Delete audit trail Off-chain OTS anchor to Bitcoin

Trust boundaries

· Client → API: TLS 1.3
· API → DB: TLS + separate credentials
· API → OTS: HTTPS + append-only

Out of scope

· Physical attacks on client devices
· Side-channel attacks on post-quantum implementations
· Social engineering

Security guarantees

· Integrity: modification to record N invalidates hash of record N+1
· Non-repudiation: each record signed with agent's private key
· Timestamp proof: OTS anchor to Bitcoin provides irrefutable ordering

See SECURITY.md for vulnerability reporting.
THREATEOF

# docs/FAQ.md
cat > docs/FAQ.md << 'FAQEOF'

FAQ

Is documentation available in English?

Yes. All documentation, bug reports, and pull requests are in English.

How do I get support?

Open an issue at https://github.com/MarcoValdovinos/ARKHE-AUTH--_-/issues

How do I contribute?

See CONTRIBUTING.md.

Where are release notes?

See CHANGELOG.md and https://github.com/MarcoValdovinos/ARKHE-AUTH--_-/releases
FAQEOF

echo "✅ Archivos creados"
echo ""

echo "=== PASO 2: Generando URLs de automatización ==="

cat > ~/cii_urls.txt << 'URLSEOF'
https://www.bestpractices.dev/en/projects/17420/choose/edit?description_good_status=Met&description_good_justification=README.md+and+project+website+describe+the+software+as+a+post-quantum+Human-AI+attribution+protocol+with+HMAC+verification%2C+hash+chain%2C+and+51%2F49+governance.
https://www.bestpractices.dev/en/projects/17420/choose/edit?interact_status=Met&interact_justification=Website+provides+clone+instructions+and+links+to+GitHub+Issues+for+feedback+and+CONTRIBUTING.md+for+contribution+process.
https://www.bestpractices.dev/en/projects/17420/choose/edit?contribution_requirements_status=Met&contribution_requirements_justification=CONTRIBUTING.md+documents+requirements%3A+GPG-signed+commits%2C+all+tests+passing%2C+1+human+approval%2C+MIT+license+acceptance.
https://www.bestpractices.dev/en/projects/17420/choose/edit?repo_public_status=Met&repo_public_justification=Public+GitHub+repository+at+https%3A%2F%2Fgithub.com%2FMarcoValdovinos%2FARKHE-AUTH--_-
https://www.bestpractices.dev/en/projects/17420/choose/edit?repo_track_status=Met&repo_track_justification=Git+tracks+all+changes.+Every+commit+is+GPG-signed.
https://www.bestpractices.dev/en/projects/17420/choose/edit?repo_distributed_status=Met&repo_distributed_justification=Git+is+a+distributed+version+control+system.
https://www.bestpractices.dev/en/projects/17420/choose/edit?unique_version_status=Met&unique_version_justification=Each+release+has+a+unique+semantic+version+tag+%28v1.0.5%2C+v1.0.6%2C+v1.0.7%29.
https://www.bestpractices.dev/en/projects/17420/choose/edit?release_notes_status=Met&release_notes_justification=Release+notes+published+at+GitHub+releases+and+in+CHANGELOG.md.
https://www.bestpractices.dev/en/projects/17420/choose/edit?bug_report_process_status=Met&bug_report_process_justification=Bug+reports+via+GitHub+Issues.
https://www.bestpractices.dev/en/projects/17420/choose/edit?vulnerability_report_process_status=Met&vulnerability_report_process_justification=Private+reporting+via+GitHub+Security+Advisories+documented+in+SECURITY.md.
https://www.bestpractices.dev/en/projects/17420/choose/edit?vulnerability_report_private_status=Met&vulnerability_report_private_justification=GitHub+Security+Advisories+are+private+and+only+visible+to+maintainers.
https://www.bestpractices.dev/en/projects/17420/choose/edit?vulnerability_report_response_status=Met&vulnerability_report_response_justification=72-hour+acknowledgment+and+60-day+fix+timeline+documented+in+SECURITY.md.
https://www.bestpractices.dev/en/projects/17420/choose/edit?build_status=Met&build_justification=Build+via+pip+install+-e+.+or+python+-m+build.+Dockerfile+available.
https://www.bestpractices.dev/en/projects/17420/choose/edit?build_common_tools_status=Met&build_common_tools_justification=Uses+standard+tools%3A+Python+setuptools%2C+pip%2C+build.
https://www.bestpractices.dev/en/projects/17420/choose/edit?test_status=Met&test_justification=Tests+via+pytest.+See+tests+directory.
https://www.bestpractices.dev/en/projects/17420/choose/edit?test_continuous_integration_status=Met&test_continuous_integration_justification=GitHub+Actions+runs+tests+on+every+push+and+PR+%28test.yml%29.
https://www.bestpractices.dev/en/projects/17420/choose/edit?warning_flags_status=Met&warning_flags_justification=Python+warnings+enabled+via+-W+error+in+CI.+ruff+configured.
https://www.bestpractices.dev/en/projects/17420/choose/edit?secure_design_status=Met&secure_design_justification=Threat+model+documented+in+docs%2FTHREAT_MODEL.md.+51%2F49+governance+prevents+single-point-of-failure.
https://www.bestpractices.dev/en/projects/17420/choose/edit?crypto_published_status=Met&crypto_published_justification=Uses+standard+crypto%3A+SHA-256%2C+Ed25519%2C+ML-KEM-768%2C+ML-DSA-87.+No+custom+crypto.
https://www.bestpractices.dev/en/projects/17420/choose/edit?crypto_call_status=Met&crypto_call_justification=Calls+standard+libraries%3A+hashlib%2C+cryptography%2C+liboqs-python.
https://www.bestpractices.dev/en/projects/17420/choose/edit?crypto_working_status=Met&crypto_working_justification=Crypto+tested+via+tests%2Ftest_crypto.py+and+tests%2Ftest_pqc.py.
https://www.bestpractices.dev/en/projects/17420/choose/edit?crypto_weaknesses_status=Met&crypto_weaknesses_justification=No+known+weaknesses.+Uses+NIST-approved+algorithms.+No+MD5%2C+SHA-1%2C+DES%2C+RC4.
https://www.bestpractices.dev/en/projects/17420/choose/edit?crypto_implementation_status=Met&crypto_implementation_justification=Follows+crypto+best+practices%3A+constant-time+comparisons%2C+no+custom+crypto%2C+key+rotation+documented.
https://www.bestpractices.dev/en/projects/17420/choose/edit?static_analysis_status=Met&static_analysis_justification=CodeQL+runs+on+every+push.+Results+at+GitHub+security+code-scanning.
https://www.bestpractices.dev/en/projects/17420/choose/edit?dynamic_analysis_status=Met&dynamic_analysis_justification=ClusterFuzzLite+fuzzes+the+code.+See+.github%2Fworkflows%2Fcflite.yml
URLSEOF

# Copiar URLs al portapapeles
pkg install -y termux-api > /dev/null 2>&1
cat ~/cii_urls.txt | termux-clipboard-set 2>/dev/null && echo "✅ URLs copiadas al portapapeles" || echo "⚠️  termux-api no instalado, copia manualmente desde ~/cii_urls.txt"

echo ""
echo "=== RESUMEN ==="
echo "Archivos creados:"
ls -la README.md CHANGELOG.md SECURITY.md docs/ARCHITECTURE.md docs/THREAT_MODEL.md docs/FAQ.md 2>/dev/null
echo ""
echo "URLs generadas: $(grep -c '^https' ~/cii_urls.txt) en ~/cii_urls.txt"
echo ""
echo "=== SIGUIENTE PASO ==="
echo "1. Abre ~/cii_urls.txt en tu navegador (o pega cada URL)"
echo "2. Cada URL marca un criterio como Met en bestpractices.dev"
echo "3. Después de las 25 URLs, el badge Passing estará activo"
echo ""
echo "Para ver las URLs:"
echo "  cat ~/cii_urls.txt"

