# Contributions and corrections

Use invented examples only. Do not send real names, IDs, personal links, rosters or source dumps in issues, pull requests, fixtures, logs or commits. The [2023 index](RK2023.md) is not an invitation to submit identifiable data. See [Estonia](ESTONIA.md) for the open decisions.

- A person requires at least one verified public electoral candidacy. An office, party membership, nomination or name match is insufficient. Never obtain party membership lists or process national personal identification codes, including hashes.
- Assign a random UUIDv4 once after identity review. Never derive it from source fields, regenerate it on refresh or reuse a retired ID. Give each candidacy its own separate ID. Do not merge identical names or split a person solely because a ballot name changed. Exclude uncertain links rather than guessing.
- Keep `candidacy_ids` newest first by polling date. Set `name` to the display form and preserve the exact latest spelling in `ballot_name` if different. Use explicit source fields for name parts. Record `other_names` only with separate public electoral evidence in `sources`; never infer legal names, familiar forms or pseudonyms. When updating the latest ballot, preserve every earlier differing spelling in `name_history` under the exact candidacy ID. Omit an empty history. A spelling difference does not establish a legal change or its date.
- For multiple candidacies, supply `link_sources` for exactly the linked IDs. Each URL must be in the index's `sources` and distinct from the ordinary result cited by that candidacy. Check the [electoral evidence](COVERAGE.md) as a whole; two unrelated pages showing the same name do not establish identity. Remove the map when only one candidacy remains.
- Cite the official candidacy evidence in `sources` in both snapshots. Preserve `retrieved_on` for note-only changes. For questions about an otherwise verified record, use `flags` with `checked_on`, a nonblank English `comment`, an HTTPS `source` in `sources` and optionally `field` naming an existing person field listed in the schema. Do not put personal information in comments.
- Propose schema changes with a synthetic test. A future personal correction needs a private channel, not a public issue. Suspend a disputed link and review both datasets and downstream copies before restoring it.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
