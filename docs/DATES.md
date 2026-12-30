# Birth and death dates

These optional fields describe people in the [index](../README.md). Identity and inclusion do not depend on either date.

Read optional `birth_date` and `death_date` as strings. Each requires its own HTTPS source in `birth_date_source` or `death_date_source`. Keep the precision supplied by the source, using `YYYY-MM-DD`, `YYYY-MM` or `YYYY`. For example, an invented record with `"birth_date": "1880"` gives only a year. Never substitute 1 January.

Optional `birth_date_qualifier` and `death_date_qualifier` distinguish `approximate` (around that date) from `probable` (likely but uncertain). Omit the qualifier when the source states the value without qualification. A known year needs no qualifier just because the day is unknown.

See [Estonia](COVERAGE.md#birth-and-death-dates) and [Latvia](LATVIA.md#identity-checks) for current evidence. Preserve the supported common precision when sources conflict, explain the difference in `flags` and omit unsupported values. Missing death evidence leaves vital status unknown. Never infer vital status or a date from last activity.
