# Perplexity Computer — enterprise vulnerability assessment

A portfolio proof-of-concept design for a reusable Computer Skill. **Live Computer execution has not yet been performed.** The inventory is synthetic and no employer assets are used. Not a production security scanner.

## Problem and design
Security reviewers need to match application components to public vulnerability evidence without confusing severity with applicability. The skill produces an evidence-linked register for human review, with explicit abstention where evidence is insufficient.

```mermaid
flowchart TD
 A[Synthetic inventory CSV] --> B[Computer custom Skill]
 B --> C[Public advisory research]
 C --> D[Package and version matching]
 D --> E[Evidence validation and uncertainty handling]
 E --> F[Impact CSV and assessment report]
 F --> G[Human review]
 F --> H[Local regression evaluator]
```

## Run
1. Open https://www.perplexity.ai/computer with an account that has Computer access.
2. In Skills, select Create skill > Upload a skill and upload `SKILL.md`.
3. Start a Computer task, explicitly select the skill if needed, and attach `fixtures/inventory.csv`.
4. Use the prompt in `examples/run-prompt.md`. Export `impact_register.csv` and `assessment.md` into a new `results/` directory.
5. Run `python3 evals/check.py results/impact_register.csv` from repository root.
6. Manually open each source and verify package identity, version ranges and reasoning. Save actual results and update the status above only after successful live execution.

## Evaluation
The fixture covers affected and fixed versions, package confusion, missing versions and repeated CVE research. Expected labels are based on the Apache Log4j security advisory; verify against https://logging.apache.org/log4j/2.x/security.html and https://nvd.nist.gov/vuln/detail/CVE-2021-44228. The script checks classification accuracy, coverage, duplicates, rationale presence and URL syntax, not citation correctness. A human must verify all citations. Expected labels are kept out of the Computer task to avoid leakage.

## Security and commercial considerations
Read-only public research; no connectors or credentials needed. Never upload real customer inventories without approval. Skill instructions are not an enforced security boundary. No automated remediation or release approval. Limit research scope and measure actual credits, elapsed time, and reviewer correction effort. For a proof of value, compare with a manual assessment of the same inventory; do not extrapolate five rows into enterprise ROI.

## Live Execution Results

Successfully executed the vulnerability assessment workflow using Perplexity Computer with a project-scoped Custom Skill on 11 December 2026.

![Perplexity Computer executing the vulnerability assessment workflow](docs/images/computer-execution.png)

| Evaluation metric | Result |
|---|---|
| Inventory records | 5 |
| Distinct CVEs | 1 |
| Correct classifications | 5/5 |
| Structured output generation | Passed |
| Unknown version handling | Passed |
| Primary vendor advisory verification | Passed |

The workflow generated a structured vulnerability impact register and an evidence-backed assessment report. Classification results were checked using a deterministic Python evaluation script and cross-checked against the Apache security advisory.

### Evaluation limitations

This is a small proof of concept using synthetic inventory data, not a production security assessment or a general accuracy benchmark. Expected results were potentially accessible within the project sources during execution. Future evaluations will use isolated test datasets and broader CVE coverage.

The workflow provides read-only decision support and requires human review before any remediation or deployment decision.

## References
- https://www.perplexity.ai/en-GB/hub/academy/how-to-use-computer-skills
- https://www.perplexity.ai/en-GB/hub/academy/managing-computer-credits
