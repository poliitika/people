# Contributions and corrections

To correct a published record, [open an issue](https://github.com/poliitika/people/issues/new) or [submit a pull request](https://github.com/poliitika/people/compare). Give the record ID or a link to the entry, identify the disputed field and cite the official source. For a ballot or result error, use [candidacies](https://github.com/poliitika/candidacies/blob/main/docs/CONTRIBUTING.md). One report is enough if both files are affected.

Anyone can report an error without identifying themselves as the candidate. Issues, pull requests and Git history are public. Limit the change to the relevant public facts. Leave out identity documents, personal contact details, private correspondence and raw source files. Use invented examples in tests and keep personal details out of logs.

For a disputed match, suspend the link and check the original electoral evidence. Correct both references or remove the unsupported link. Preserve unrelated IDs, run the [checks](../README.md#checks) and document the outcome on the issue or pull request. Consider [earlier copies and recipients](PUBLICATION.md#corrections-and-retention).

## Who qualifies

- Require an official electoral record showing that the person voluntarily stood for political office in an election decided directly by the electorate. Include unsuccessful and independent candidates. Check the rules for the jurisdiction, office and year, including whether the person agreed to stand. A nomination alone is insufficient.
- Exclude appointments, selection by parliament or a council, diplomatic and judicial posts, and unrelated offices even for a verified candidate. A mayor or president qualifies for that contest only where voters chose the office directly. Do not collect organizational ties or membership histories. Use the ballot label only to describe that contest.
- Verify each country record separately. Link at least one qualifying candidacy in both directions. An electoral list can establish candidacy before the result is known. A biography, a date source or a matching name alone cannot. Keep [unverified records](ROADMAP.md#scope-review) outside the index.
- Assess necessity, legal basis, source terms, retention and corrections before processing or publication. Never obtain party membership lists or process national personal identification codes, including hashes.

## Recording verified candidacies

Follow the [coverage plan](ROADMAP.md#next-steps). Map each election and reconcile the initial seat allocation first. Prioritize identity checks for the elected candidates, then cover the remaining ballot. Keep an unresolved result in the candidacy dataset until identity is verified.

- Assign a random UUIDv4 once after identity review. Never derive it from source fields, regenerate it on refresh or reuse a retired ID. Check the other country files for the same public biography and reuse the UUID for a verified match. Direct Wikidata person URLs in identity and date evidence must agree across files. Give each candidacy its own separate ID. Do not merge identical names or split a person solely because a ballot name changed. Exclude uncertain links rather than guessing.
- Keep `candidacy_ids` newest first by polling date. Set `name` to the display form and preserve the exact latest spelling in `ballot_name` if different. Use explicit source fields for name parts. Record `other_names` only with separate public evidence in `sources`. Never infer legal names, familiar forms or pseudonyms. When updating the latest ballot, preserve every earlier differing spelling in `name_history` under the exact candidacy ID. Omit an empty history. A spelling difference does not establish a legal change or its date.
- For multiple candidacies, supply `link_sources` for exactly the linked IDs. Each URL must be in the index's `sources` and distinct from the ordinary result cited by that candidacy. Check the [electoral evidence](COVERAGE.md) as a whole. Two unrelated pages showing the same name do not establish identity. Remove the map when only one candidacy remains.
- Cite the official candidacy evidence in `sources` in both snapshots. For a person linked only to a candidate list entry, set `source` to that same report. Remove unused sources when removing records or fields. Preserve `retrieved_on` for note-only changes. For questions about an otherwise verified record, use `flags` with `checked_on`, a nonblank English `comment`, an HTTPS `source` in `sources` and optionally `field` naming an existing person field listed in the schema. Do not put personal information in comments.
- For [birth and death dates](DATES.md), verify the person independently of the name and list the field's source in `sources`. Keep only supported precision. Use a qualifier only with evidence, flag conflicting sources and omit unsupported dates. Never infer a death from age or inactivity.
- Propose schema changes with a synthetic test.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
