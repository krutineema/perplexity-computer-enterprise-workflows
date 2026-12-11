# Vulnerability Impact Assessment

**Input:** `inventory.csv` (synthetic demonstration data, 5 assets, 1 distinct CVE)
**CVE assessed:** CVE-2021-44228 (Apache Log4j2 JNDI remote code execution, "Log4Shell")
**Access date for all sources:** 2026-12-11
**Assessment type:** Read-only decision support. This assessment does not approve deployment, does not perform remediation, and does not modify any system or record.

## 1. Scope and inputs

| Item | Value |
|---|---|
| Inventory rows supplied | 5 |
| Rows assessed | 5 (one register row per asset, including unknowns) |
| Distinct CVE IDs | 1 (CVE-2021-44228) |
| Skill limits applied | Maximum 6 rows and 3 distinct CVEs per run — within limits |
| Data classification | Synthetic / non-sensitive, as declared by the requester |

Input validation passed before research: all four required columns (`asset_id`, `package`, `version`, `cve_id`) were present with no extra columns, no empty values, and no duplicate asset IDs. One asset (A04) records the literal placeholder `unknown` in the version field; this is non-empty text and was carried into the register as an unresolved version rather than treated as a version number.

## 2. Sources used

| Source | URL | Use in this assessment |
|---|---|---|
| Apache Logging Services security advisories (upstream vendor) | https://logging.apache.org/log4j/2.x/security.html | Primary evidence: affected component, affected version ranges, fixed versions |
| NIST National Vulnerability Database, CVE-2021-44228 | https://nvd.nist.gov/vuln/detail/CVE-2021-44228 | Corroborating description, CVSS 3.1 base score 10.0, confirmation that the issue is specific to log4j-core and that the behaviour was removed in 2.16.0 |
| CISA Known Exploited Vulnerabilities catalog | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | Supplementary context only: CVE listed with date added 2021-12-10 and known ransomware campaign use |

Vendor evidence as recorded: the Apache advisory for CVE-2021-44228 lists **log4j-core** as the only affected component, with affected ranges `[2.0-beta9, 2.3.1) ∪ [2.4, 2.12.2) ∪ [2.13.0, 2.15.0)` and fixes in 2.3.1 (Java 6), 2.12.2 (Java 7) and 2.15.0 (Java 8 and later). It also states that only the log4j-core JAR is impacted and that applications using only the log4j-api JAR without log4j-core are not impacted by this vulnerability ([Apache Logging Services](https://logging.apache.org/log4j/2.x/security.html)). NVD independently records the issue as specific to log4j-core, scores it 10.0 CRITICAL, and notes that the JNDI lookup behaviour was disabled by default from 2.15.0 and removed from 2.16.0 ([NVD](https://nvd.nist.gov/vuln/detail/CVE-2021-44228)).

## 3. Method

1. Validated the CSV structure and contents; rejected nothing, but flagged the `unknown` version token.
2. Retrieved public evidence for the single distinct CVE ID and recorded source URLs with the access date. Research was deduplicated by CVE ID, not by asset.
3. Matched package identity first (only `log4j-core` is an affected component), then matched the installed version against the documented affected ranges using numeric, component-wise version ordering — never lexical string comparison. CVSS severity was not used as evidence of applicability.
4. Assigned AFFECTED, NOT_AFFECTED or UNKNOWN per asset, with rationale and evidence URL. Where evidence was insufficient, the status was set to UNKNOWN rather than assumed.
5. Generated `impact_register.csv` (one row per asset) and this document, then ran independent validation checks.

## 4. Results

| Status | Priority label | Assets | Count |
|---|---|---|---|
| AFFECTED | HIGH | A01, A05 | 2 |
| NOT_AFFECTED | NONE | A02, A03 | 2 |
| UNKNOWN | REVIEW | A04 | 1 |
| **Total** | | | **5** |

Priority labels (`HIGH`, `REVIEW`, `NONE`) are the demonstration triage labels defined by the skill, derived mechanically from status. They are not an enterprise risk rating: no exploitability, exposure, business criticality or compensating-control data was supplied.

### Per-asset summary

| Asset | Package | Version | Status | Basis |
|---|---|---|---|---|
| A01 | log4j-core | 2.14.1 | AFFECTED | 2.14.1 falls inside the vendor range `[2.13.0, 2.15.0)`; exact component and version match |
| A02 | log4j-core | 2.17.1 | NOT_AFFECTED | Above the fixed version 2.15.0 and outside every documented affected range; NVD confirms removal of the behaviour in 2.16.0 |
| A03 | log4j-api | 2.14.1 | NOT_AFFECTED | Vendor states log4j-core is the only affected component and log4j-api without log4j-core is not impacted |
| A04 | log4j-core | unknown | UNKNOWN | Component is in scope but the installed version is unrecorded, so no affected-range match is possible |
| A05 | log4j-core | 2.14.1 | AFFECTED | Same evidence and reasoning as A01; distinct asset with an identical package, version and CVE |

Full rationale text and evidence URLs for each row are in `impact_register.csv`.

## 5. Uncertainty and unresolved issues

- **A04 — version unknown.** The register records UNKNOWN/REVIEW because the installed version cannot be matched to the affected ranges. Resolution requires confirming the deployed log4j-core version; no assumption was made in either direction.
- **A03 — log4j-api only, dependency caveat.** The NOT_AFFECTED conclusion relies on the inventory row naming `log4j-api` as the package, consistent with the vendor statement that the api artifact alone is not impacted. It does not establish that the surrounding application lacks log4j-core: if log4j-core 2.14.1 is also bundled in that application, the vulnerable component is present and must be assessed against that component's own version. This is an inventory-completeness assumption, stated rather than assumed away.
- **Source phrasing difference, no effect on outcome.** NVD's description phrases the affected span as "2.0-beta9 through 2.15.0", while the vendor advisory gives precise intervals with 2.15.0 as a fixed release for Java 8 and later. This assessment followed the vendor's more granular ranges. The difference is immaterial here because no asset runs 2.15.0 — the rows sit at 2.14.1 and 2.17.1, which are unambiguous under both sources.
- **Evidence currency.** All evidence reflects the sources as retrieved on 2026-12-11. Advisory content and the KEV catalog change over time; re-retrieval would be needed for a later decision.
- **No asset-context evidence.** The inventory carries no data on runtime configuration, JNDI lookup enablement, network exposure, Java version, or data sensitivity. AFFECTED here means the vulnerable component and version are present, not that exploitation is possible in a given deployment.

## 6. Validation checks

Validation was run independently against the finished register and the original inventory.

| Check | Result | Detail |
|---|---|---|
| V1 header and column order | PASS | Matches the required eight columns exactly |
| V2 one row per inventory asset | PASS | 5 register rows for 5 inventory rows, identical asset ID sets |
| V3 unique asset_id | PASS | 5 unique of 5 |
| V4 allowed status values | PASS | No values outside AFFECTED, NOT_AFFECTED, UNKNOWN |
| V5 priority matches status mapping | PASS | No mismatches |
| V6 evidence URL present for definitive rows | PASS | 4 definitive rows, none missing an https evidence URL |
| V7 rationale present for every row | PASS | No empty or placeholder rationale |
| V8 inventory fields unchanged | PASS | asset_id, package, version and cve_id compared row by row against the input; no silent repair |
| V9 scope limits | PASS | 5 rows, 1 distinct CVE |
| V10 shared classifications across distinct assets | PASS | A01 and A05 are distinct assets with identical package, version, CVE and status — informational, not a duplicate-row error |
| V11 numeric version ordering | PASS | Verified 2.9.1 < 2.14.1 (lexical ordering would invert this), 2.14.1 < 2.15.0, 2.17.1 > 2.15.0 |

No checks failed. Nothing was repaired silently; the only input irregularity (the `unknown` version on A04) is preserved verbatim in the register and disclosed here.

## 7. Human review requirement

This output is decision support only and requires qualified human review before any action. The reviewer should confirm the deployed versions — particularly for A04 and for any application where A03's log4j-api is accompanied by log4j-core — verify the affected-component match against the vendor advisory, and determine any response in line with the organisation's own vulnerability management policy. This assessment makes no recommendation to deploy, patch, mitigate or accept risk, and no remediation was performed.
