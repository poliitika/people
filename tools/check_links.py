"""Check two already schema-validated snapshots for the same country."""

import argparse
import json
from pathlib import Path


def check_links(index, snapshot):
    country = index['country_code']
    if country != snapshot['country_code']:
        raise ValueError('Country mismatch')
    sources = set(index['sources'])
    rows = snapshot['candidacies']
    seen = set()
    for person_id, person in index['people'].items():
        if not person['candidacy_ids']:
            raise ValueError('Person without a candidacy')
        for key in person['candidacy_ids']:
            if key in seen or not key.startswith(country + ':candidacy:') or key not in rows:
                raise ValueError('Duplicate or unknown candidacy')
            if rows[key].get('person_id') != person_id:
                raise ValueError('Candidacy links to a different person')
            if rows[key]['source'] not in sources:
                raise ValueError('Missing candidacy evidence in people index')
            seen.add(key)
        if any(flag['source'] not in sources for flag in person.get('flags', [])):
            raise ValueError('Missing flag evidence in people index')
    if seen != {key for key, row in rows.items() if 'person_id' in row}:
        raise ValueError('Unindexed candidacy')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('people', type=Path)
    parser.add_argument('candidacies', type=Path)
    args = parser.parse_args()
    check_links(json.loads(args.people.read_text(encoding='utf-8')),
                json.loads(args.candidacies.read_text(encoding='utf-8')))
