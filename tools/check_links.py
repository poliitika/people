"""Check all person links against the candidacy and election snapshots."""

import argparse
import json
from pathlib import Path


def check_links(index, snapshot, elections):
    country = index['country_code']
    if country != snapshot['country_code'] or country != elections['country_code']:
        raise ValueError('Country mismatch')
    sources = set(index['sources'])
    used = set()
    rows = snapshot['candidacies']
    seen = set()
    for person_id, person in index['people'].items():
        ids = person['candidacy_ids']
        if not ids:
            raise ValueError('Person without a candidacy')
        if 'source' in person and person['source'] not in sources:
            raise ValueError('Missing person evidence in people index')
        evidence = person.get('link_sources', {})
        if set(evidence) != (set(ids) if len(ids) > 1 else set()) or not set(evidence.values()) <= sources:
            raise ValueError('Missing or inconsistent cross-election evidence')
        used.update(evidence.values())
        used.update(person[key] for key in ('source', 'birth_date_source', 'death_date_source') if key in person)
        used.update(entry['source'] for entry in person.get('other_names', []))
        used.update(flag['source'] for flag in person.get('flags', []))
        history = person.get('name_history', {})
        if any(entry['source'] not in sources for entry in person.get('other_names', [])):
            raise ValueError('Missing name evidence in people index')
        for field in ('birth_date', 'death_date'):
            if field in person:
                if person.get(field + '_source') not in sources:
                    raise ValueError('Missing date evidence in people index')
                if person[field] > index['retrieved_on']:
                    raise ValueError('Life date after snapshot')
        birth = person.get('birth_date', '')
        death = person.get('death_date')
        # A partial death date only rules out births in a later year or month.
        if death and birth[:len(death)] > death:
            raise ValueError('Death before birth')
        ballot = person.get('ballot_name', person['name'])
        if not history.keys() <= set(ids[1:]) or ballot in history.values():
            raise ValueError('Name history must describe a different spelling on an earlier candidacy')
        previous = None
        election_ids = set()
        for key in ids:
            if key in seen or not key.startswith(country + ':candidacy:'):
                raise ValueError('Duplicate or unknown candidacy')
            seen.add(key)
            if key not in rows:
                raise ValueError('Unknown candidacy')
            if rows[key].get('person_id') != person_id:
                raise ValueError('Candidacy links to a different person')
            if rows[key]['election_id'] in election_ids:
                raise ValueError('Multiple candidacies in the same election')
            election_ids.add(rows[key]['election_id'])
            if evidence.get(key) == rows[key]['source']:
                raise ValueError('Expected independent cross-election evidence')
            if rows[key]['source'] not in sources:
                raise ValueError('Missing candidacy evidence in people index')
            used.add(rows[key]['source'])
            if 'candidate_list_row' in rows[key] and len(ids) == 1 and person.get('source') != rows[key]['source']:
                raise ValueError('Person evidence must match the candidate list')
            election = elections['elections'].get(rows[key]['election_id'])
            if not election:
                raise ValueError('Unknown election')
            day = election['election_date']
            if birth > day:
                raise ValueError('Candidacy before birth')
            if previous is not None and day > previous:
                raise ValueError('Candidacies must be newest first')
            previous = day
        if any(flag['source'] not in sources for flag in person.get('flags', [])):
            raise ValueError('Missing flag evidence in people index')
    if seen != {key for key, row in rows.items() if 'person_id' in row}:
        raise ValueError('Unindexed candidacy')
    if sources - used:
        raise ValueError('Unused source in people index')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('people', type=Path)
    parser.add_argument('candidacies', type=Path)
    parser.add_argument('elections', type=Path)
    args = parser.parse_args()
    try:
        check_links(*(json.loads(path.read_text(encoding='utf-8'))
                      for path in (args.people, args.candidacies, args.elections)))
    except ValueError as error:
        parser.error(str(error))
