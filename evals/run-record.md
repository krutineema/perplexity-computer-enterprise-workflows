
# Live Execution Record

**Status:** Successfully executed and evaluated  
**Execution date:** 11 December 2026  
**Platform:** Perplexity Computer  
**Skill:** vulnerability-impact-assessment

## Evaluation Results

| Measure | Actual |
|---|---|
| Execution date | 11 December 2026 |
| Execution environment | Perplexity Computer — project-scoped Custom Skill |
| Computer mode | Not recorded |
| Classification accuracy | 5/5 (100% on the synthetic test dataset) |
| Asset coverage | 5/5 |
| Distinct CVEs assessed | 1 |
| Affected assets | 2 |
| Not affected assets | 2 |
| Unknown status | 1 |
| Structured output generation | Passed |
| Primary vendor advisory verification | Passed |
| Full citation verification | Partial |
| Manual baseline time | Not measured |
| Computer elapsed time | Not recorded |
| Reviewer correction time | Not measured |
| Computer credits consumed | Not recorded |

## Deterministic Evaluation

Command executed:

```bash
python3 evals/check.py results/impact_register.csv
```

Actual output:

```text
Classification accuracy: 5/5
Manual review of citations and version applicability remains required.
```

## Observations

- Successfully installed and executed a reusable, project-scoped
  Custom Skill in Perplexity Computer.
- Generated both required output artefacts:
  - `results/impact_register.csv`
  - `results/assessment.md`
- Correctly distinguished affected and fixed software versions.
- Correctly distinguished affected and unaffected package identities.
- Returned UNKNOWN when the installed version was unavailable,
  rather than making an unsupported assumption.
- Reported deduplicating vulnerability research while retaining
  individual asset assessments.
- Identified inventory-completeness and dependency limitations.
- Distinguished vulnerability applicability from deployment-specific
  exploitability and enterprise risk.
- Preserved human review as a prerequisite for operational decisions.

## Evidence Verification

All five classifications were cross-checked against the official
Apache Log4j security advisory:

https://logging.apache.org/log4j/2.x/security.html

No classification discrepancies were identified.

The supplementary NVD and CISA references have not been fully
independently verified.

## Evaluation Limitations

- The evaluation covers only five synthetic inventory records
  and one CVE. It is not a generalised accuracy benchmark.
- Two assets have identical package, version and CVE combinations,
  limiting the diversity of test cases.
- Expected classifications were potentially accessible within
  the uploaded project sources. Independent evaluation without
  answer leakage cannot therefore be guaranteed.
- Execution repeatability has not yet been tested.
- No manual baseline, credit consumption or execution-time
  measurements were captured.
- No production systems or real customer data were involved.

## Future Evaluation

- Isolate expected results from the Computer execution environment.
- Expand coverage to multiple CVEs, packages and version boundaries.
- Include ambiguous and conflicting advisory evidence.
- Repeat executions to assess consistency.
- Measure execution time, credit consumption and reviewer effort.
- Compare results against a manual assessment baseline.

## Conclusion

The proof of concept successfully demonstrates reusable,
evidence-grounded vulnerability assessment using Perplexity
Computer, structured output generation, deterministic evaluation
and human-review controls.

Further evaluation is required before considering production adoption.
