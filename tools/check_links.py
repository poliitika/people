"""Check two already schema-validated snapshots for the same country."""

import argparse
import json
from pathlib import Path


def check_links(index, snapshot, elections=None):
    country = index['country_code']
    if country != snapshot['country_code']:
        raise ValueError('Country mismatch')
    sources = set(index['sources'])
    rows = snapshot['candidacies']
    seen = set()
    for person_id, person in index['people'].items():
        if not person['candidacy_ids']:
            raise ValueError('Person without a candidacy')
        ids = person['candidacy_ids']
        evidence = person.get('link_sources', {})
        if set(evidence) != (set(ids) if len(ids) > 1 else set()) or not set(evidence.values()) <= sources:
            raise ValueError('Missing or inconsistent cross-election evidence')
        history = person.get('name_history', {})
        if any(entry['source'] not in sources for entry in person.get('other_names', [])):
            raise ValueError('Missing name evidence in people index')
        ballot = person.get('ballot_name', person['name'])
        if not history.keys() <= set(person['candidacy_ids'][1:]) or ballot in history.values():
            raise ValueError('Name history must describe a different spelling on an earlier candidacy')
        previous = None
        election_ids = set()
        for key in ids:
            if key in seen or not key.startswith(country + ':candidacy:') or key not in rows:
                raise ValueError('Duplicate or unknown candidacy')
            if rows[key].get('person_id') != person_id:
                raise ValueError('Candidacy links to a different person')
            if rows[key]['election_id'] in election_ids:
                raise ValueError('Multiple candidacies in the same election')
            election_ids.add(rows[key]['election_id'])
            if evidence.get(key) == rows[key]['source']:
                raise ValueError('Expected independent cross-election evidence')
            if rows[key]['source'] not in sources:
                raise ValueError('Missing candidacy evidence in people index')
            if elections is not None:
                election = elections['elections'].get(rows[key]['election_id'])
                if not election or elections['country_code'] != country:
                    raise ValueError('Unknown election')
                day = election['election_date']
                if previous is not None and day > previous:
                    raise ValueError('Candidacies must be newest first')
                previous = day
            seen.add(key)
        if any(flag['source'] not in sources for flag in person.get('flags', [])):
            raise ValueError('Missing flag evidence in people index')
    if seen != {key for key, row in rows.items() if 'person_id' in row}:
        raise ValueError('Unindexed candidacy')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('people', type=Path)
    parser.add_argument('candidacies', type=Path)
    parser.add_argument('elections', type=Path, nargs='?', help='Check newest-first order against election dates')
    args = parser.parse_args()
    check_links(json.loads(args.people.read_text(encoding='utf-8')),
                json.loads(args.candidacies.read_text(encoding='utf-8')),
                json.loads(args.elections.read_text(encoding='utf-8')) if args.elections else None)
