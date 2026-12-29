# Estonia: impact assessment for candidate records

**Publication update, 2026-12-21:** The project owner directed publication of the [named election results and 2023 index](COVERAGE.md). The owner subsequently requested cross-election links. The [coverage report](COVERAGE.md#cross-election-evidence) documents the published subset and the additional linkage and misidentification risks. The design recommendation below was not followed. Public Git history and downstream copies can persist after corrections. The original risk assessment and open actions remain documented below; they do not describe the current distribution controls.

**Original design review, 2026-12-21. Decision: keep development synthetic.** No approval to collect, link or release real records. The controller must complete the open actions below before changing that decision. See the [legal assessment](ESTONIA.md) for the applicable provisions, sources and limitations.

**Subsequent implementation note, 2026-12-21:** The project subsequently performed a [one-election local import](RK2023.md) and stored earlier election results separately without person links. See the [actual inventory](COVERAGE.md). This document records the pre-import assessment; its references to no processing or retention are historical. The local records include ballot numbers and vote counts as well as names, districts, list or independent status and evidence. No controller sign-off is documented here. Resolve the open actions, including retention, before further processing.

**Scope update, 2026-12-26.** The [current inventory](COVERAGE.md#birth-and-death-dates) includes birth and death dates. Exact birth dates increase the risk of linkage to other records. A wrong death date can misrepresent a living person. Review necessity, notice, retention, correction and redistribution separately for these fields. The original assessment below did not cover this enrichment. From v0.2.0 through v0.7.1 the index also admitted public figures without verified candidacies. The [scope review](ROADMAP.md#scope-review) documents this departure from the electoral rule. The earlier assessment did not cover these additional jurisdictions or processing purposes.

**Scope correction, 2026-12-28.** The active [index](COVERAGE.md#linked-records) now requires reciprocal evidence of a candidacy in each country. The four newly linked candidate reports cover municipal councils and the European Parliament. Each new link locates an existing candidate in the same report already cited for identity. It adds no electoral group, vote, mandate or connection between elections. The locator makes records easier to find. Review that linkage risk, the need for precise dates, publication, correction channels and retention separately. We [withdrew the affected releases](ROADMAP.md#scope-review) and started a new repository with the verified snapshot. Earlier clones, caches and backups may still contain the wider inventory. This change does not resolve the controller decisions below.

**Election results, 2026-12-28.** The [parliamentary results](COVERAGE.md#parliamentary-results) now distinguish the initial winners. We linked [308 winning results from 1992 through 2019](COVERAGE.md#cross-election-evidence) to existing IDs using parliamentary tables and candidate reports from other elections. We verified [all seven European Parliament winners in 2024](COVERAGE.md#european-parliament-2024) against the 2023 Riigikogu candidate report and linked the results to their existing IDs. These links make repeat candidacies easier to find across election types. No new people or dates were added. The questions about disclosure, retention and corrections remain open.

**European Parliament, 2026-12-29.** The [2004–2019 review](COVERAGE.md#european-parliament-20042019) linked 24 initial mandates to 15 existing IDs and two new ones. The same evidence supported ten earlier parliamentary results. We retained the two new birth dates to distinguish people across official ballots. The additional links make older electoral activity easier to trace. Namesakes and variant spellings require separate checks. We used election-time facts only and excluded unrelated profile fields. Reuse of historical sources, the need to publish exact dates, retention and corrections remain open controller decisions.

**Local council results, 2026-12-29.** The [2021 and 2025 review](COVERAGE.md#municipal-councils-in-2021-and-2025) verified 3,401 initial wins. We preserved 1,643 existing links and linked 1,752 more results to existing IDs. The six remaining wins have no person links. We added no people or dates. Council codes, ballot numbers and individual votes help locate the correct result when numbers repeat. They also make identification easier, especially in small communities. We recorded only the election-time nomination type or ballot party. We excluded local alliance names and membership information. The controller still needs to assess public redistribution, retention, notice and correction procedures.

## Purpose, scope and alternatives

The proposed users are readers verifying election results, analysts and journalists. The proposed population is people who actually stood in Estonia's nine parliamentary elections from 1992 to 2023, including unsuccessful and independent candidates. The 9,435 candidacies include repeat appearances. Do not fetch a roster to estimate unique people. Treat the potential political associations, long duration and proposed cross-election matching as high risk regardless of the precise count.

| Question | Least information needed | Decision |
| --- | --- | --- |
| How did a list or district perform? | Election, district, list and official totals | Use `elections`, no person index. Check small groups before release: an independent total may refer to a single candidate. |
| Where can a reader verify a particular candidacy? | Official election or district results page | Direct readers to the authority. Do not mirror a name directory. |
| Did the same person stand more than once? | Documented identity, official candidacy evidence and links between elections | Only this question needs cross-election identity. No bulk matching or automatic name joins. Private review is not yet approved. |
| Can anyone download complete political histories? | Not necessary for the above purposes | Reject identifiable Git history, release assets, public APIs and search indexes. Removing a tag cannot recall clones. |

### Minimum fields for a possible future restricted review

- An election occurrence has its own random UUID, election ID, district code, one ballot group and reviewed official evidence. The ballot name is needed only for a named verification. The current schema models that specific case, not anonymous statistics. Individual vote totals are optional and excluded from identity matching.
- A separate random person UUID and the local candidacy IDs are sufficient for the index. No second name field, government ID, hash of an ID, birth data, address, contact, job, education, party membership, inferred beliefs or biography. Do not copy raw pages, attachments or identifiers embedded in URLs. A UUID or link is not anonymous.
- Store the country, snapshot date and only the evidence needed for retained facts. Flags are for verified records with a disputed fact, not uncertain identities. Review text and URLs manually; schema validation cannot detect sensitive content inside an allowed field.

## Proposed data flow and risks

No personal-data pipeline is running. The proposed flow is: verify source and legal basis **before access** → review a minimal official fact in a restricted workspace → check election, list and district → separately verify any identity link → validate the two snapshots → restrict, correct or delete. No automatic import, external processor or public recipient is authorised. Proposed controls below are not deployed controls.

Ratings describe likelihood / severity for the person, then residual risk **if** the proposed controls work. High severity includes false political attribution, discrimination or loss of control over a permanent profile.

| Harm | Initial likelihood / severity | Required control and check | Residual risk |
| --- | --- | --- | --- |
| A namesake inherits another person's history | Medium / high | Independent corroboration and second review; omit unresolved joins. Test splitting an incorrect link while preserving unrelated IDs. | Medium: consistency tests do not establish identity. |
| A candidacy is read as membership or a current political opinion | High / high | Election-time context only; no membership inference, scoring or targeting. Review actual presentation and recipients. | Medium in restricted use; high in unrestricted reuse. |
| Non-candidates or irrelevant private details enter the system | Medium / high | Reject unsuitable sources before retrieval. Allowlisted fields, no raw downloads, logs or member directories; inspect free text and URLs. | Medium until source controls are verified. |
| Bulk disclosure, scraping or targeting | High / high | No real data in Git, issues, CI or releases. For any future review require access restrictions, encryption and a tested incident response. Default Git ignores only prevent accidental staging under `data/`. | High for public files; restricted use untested. |
| A correction is lost or deleted records reappear | Medium / high | Freeze disputed links, update both datasets and remove unused evidence. Verify deletion and restore procedures including backups and recipients. | High for uncontrolled copies; medium for controlled storage after testing. |

## Retention and rights procedure to test before approval

1. At the design stage no real records had been retained. Before any pilot, set a documented end date and deletion deadline for working files, evidence, restricted logs and backups. No default indefinite archive. Exclude working data from version control and public support channels.
2. Provide a private contact and Article 14 information or document a specific applicable exception. On a request, verify identity proportionately without requesting a national ID. Restrict contested links immediately; review the evidence and the applicable right. Respond within one month under Article 12(3); notify any justified extension and reasons within that month.
3. For an incorrect join, split only the affected links, keeping the original UUID with the verified person. If evidence is insufficient, remove the link from both snapshots. Remove people with no remaining candidacies, purge unneeded personal references, never recycle IDs and revalidate. If no records remain, withdraw the snapshot instead of inventing an entry.
4. Check downstream copies, backups and restoration; notify recipients as required by Article 19. Test with synthetic data before deployment. Tests here cover link consistency, **not** recipient notification or physical erasure.

## Open decisions and review triggers

The controller must identify itself and a private contact, justify each specific use under Articles 6 and 9 where applicable, document historical notices and reuse terms, define access roles, processors, transfers and retention, and test the controls above. Record the views of affected people or their representatives where appropriate, or why not sought (Article 35(9)); seek DPO advice if designated. No consultation or controller sign-off is recorded. Reassess after those steps and before changes in scope, country, matching, distribution or risk. If the proposed processing still presents high residual risk, consult AKI before proceeding under Article 36. Consultation does not replace a lawful basis.
