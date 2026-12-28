"""Check the official RK 2023 results on stdin and create or verify one private snapshot pair."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
import sys
from uuid import uuid4
import xml.etree.ElementTree as ET

from jsonschema import Draft202012Validator, FormatChecker

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parents[1]
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(ROOT))
from check_links import check_links
from candidacies.tools.validate import load, validate


ELECTION = 'ee:election:parliament:2023'
SOURCE = 'https://opendata.valimised.ee/api/RK_2023/RESULTS.xml'
NS = '{https://opendata.valimised.ee/schemas/election-result/rk/v2/}'
MAX_BYTES = 1_000_000


def value(node, field):
    matches = node.findall(NS + field)
    if len(matches) != 1 or len(matches[0]) or not matches[0].text:
        raise ValueError('Missing or ambiguous field')
    return matches[0].text


def name_fields(candidate):
    fields = {}
    for tag, key in [('forename', 'given_name'), ('surname', 'family_name')]:
        part = value(candidate, tag)
        if not part[0].isalpha() or not all(c.isalpha() or c in " -’'.‐‑" for c in part):
            raise ValueError('Unexpected ballot name format')
        # RK 2023 uses all caps. Never recase a supplied mixed-case spelling.
        fields[key] = part.title() if part.isupper() else part
    display = fields['given_name'] + ' ' + fields['family_name']
    ballot = value(candidate, 'forename') + ' ' + value(candidate, 'surname')
    if display != ballot:
        fields['ballot_name'] = ballot
    return dict(name=display, **fields)


def parse(raw, election):
    if len(raw) > MAX_BYTES or b'<!' in raw or b'\x00' in raw:
        raise ValueError('Unexpected XML input')
    root = ET.fromstring(raw.decode('utf-8'))
    if (root.tag != NS + 'OutputReport' or value(root, 'electionCode') != 'RK_2023'
            or value(root, 'electionType') != 'RK' or value(root, 'reportType') != 'RESULTS'
            or value(root, 'electionDate') != election['election_date']):
        raise ValueError('Wrong election or report')
    result, = root.findall(f'{NS}data/{NS}electionResult')
    stats, = result.findall(NS + 'statistics')
    if (value(stats, 'eVotesCounted') != 'true' or int(value(stats, 'votes')) != election['valid_ballots']
            or any(int(value(stats, k)) != election['voting_districts']
                   for k in ('confirmedPollingStationsCount', 'totalPollingStationsCount'))):
        raise ValueError('Incomplete results')
    lists, = result.findall(NS + 'votesAndMandates')
    parties = election['results']['parties']
    names = {p['name']: key for key, p in parties.items()}
    expected = {**parties, None: election['results']['independents']}
    rows = {}
    for group in lists:
        if group.tag == NS + 'party':
            party = names[value(group, 'name')]
        elif group.tag == NS + 'independentCandidates':
            party = None
        else:
            raise ValueError('Unexpected group')
        totals = expected.pop(party)
        candidates, = group.findall(NS + 'candidates')
        if (len(candidates) != totals['candidates'] or int(value(group, 'votes')) != totals['votes']
                or int(value(group, 'numberOfMandates')) != totals['seats']):
            raise ValueError('Inconsistent group totals')
        for candidate in candidates:
            number = value(candidate, 'registrationNumber')
            if (candidate.tag != NS + 'candidate' or not re.fullmatch('[1-9][0-9]{0,3}', number)
                    or number in rows):
                raise ValueError('Invalid or duplicate ballot number')
            elected = value(candidate, 'elected')
            if elected not in ('true', 'false') or (elected == 'true') != bool(candidate.findall(NS + 'mandateType')):
                raise ValueError('Inconsistent election outcome')
            row = dict(election_id=ELECTION, ballot_number=number, person=name_fields(candidate),
                       district_code=value(candidate, 'districtNumber'), votes=int(value(candidate, 'votes')),
                       source=SOURCE, elected=elected == 'true', elected_source=SOURCE)
            if row['elected']:
                row['mandate_type'] = value(candidate, 'mandateType').lower()
            if party is None:
                row['independent'] = True
            else:
                row['party_id'] = party
            rows[number] = row
    if expected or len(rows) != election['candidates'] or sum(r['votes'] for r in rows.values()) != election['valid_ballots']:
        raise ValueError('Incomplete candidate totals')
    return rows


def import_pair(raw, elections, output):
    rows = parse(raw, elections['elections'][ELECTION])
    people_path, candidacies_path = output / 'people.json', output / 'candidacies.json'
    existing = output.exists()
    if existing:
        for path in (output, people_path, candidacies_path):
            if path.is_symlink() or path.stat().st_mode & 0o077:
                raise ValueError('Unsafe snapshot permissions')
        index, snapshot = load(people_path), load(candidacies_path)
        if len(snapshot['candidacies']) != len(rows):
            raise ValueError('Review changed coverage')
        for record in snapshot['candidacies'].values():
            person = index['people'][record['person_id']]
            # Read the original private pair without rewriting files or regenerating IDs.
            if 'ballot_name' in record and 'name' not in person:
                person['name'] = record.pop('ballot_name')
            result = rows.pop(record['ballot_number'])
            fields = result.pop('person')
            outcome = ('elected', 'elected_source', 'mandate_type')
            if not any(k in record for k in outcome):
                record.update({k: result[k] for k in outcome if k in result})
            original = dict(record)
            del original['person_id']
            if result != original or person.get('ballot_name', person['name']) != fields.get('ballot_name', fields['name']):
                raise ValueError('Review changed results before updating')
            if 'given_name' in person and any(person.get(k) != v for k, v in fields.items()):
                raise ValueError('Review changed name parts')
    else:
        meta = dict(country_code='ee', sources=[SOURCE], retrieved_on=date.today().isoformat())
        index = dict(meta, name_pattern='{given_name} {family_name}', people={})
        snapshot = dict(meta, candidacies={})
        for row in rows.values():
            pid, cid = str(uuid4()), 'ee:candidacy:' + str(uuid4())
            index['people'][pid] = {**row.pop('person'), 'candidacy_ids': [cid]}
            snapshot['candidacies'][cid] = dict(person_id=pid, **row)
    validate(snapshot, elections)
    schema = load(TOOLS.parent / 'people.schema.json')
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    if not validator.is_valid(index):
        raise ValueError('Invalid people index')
    check_links(index, snapshot, elections)
    if not existing:
        output.mkdir(mode=0o700)
        for path, data in [(people_path, index), (candidacies_path, snapshot)]:
            with path.open('x', encoding='utf-8') as f:
                path.chmod(0o600)
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.write('\n')
    records = snapshot['candidacies'].values()
    return dict(election_id=ELECTION, people=len(index['people']), candidacies=len(records),
                independent_candidates=sum(bool(r.get('independent')) for r in records),
                district_candidates=dict(sorted(Counter(r['district_code'] for r in records).items())),
                votes=sum(r['votes'] for r in records), source=SOURCE)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Private directory outside version control')
    args = parser.parse_args()
    try:
        if any((p / '.git').exists() for p in (args.output.resolve(), *args.output.resolve().parents)):
            raise ValueError('Version-controlled path')
        report = import_pair(sys.stdin.buffer.read(MAX_BYTES + 1), load(ROOT / 'elections/data/ee.json'), args.output)
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError):
        sys.exit('Import stopped. Check source, totals, existing snapshot and permissions privately. No files replaced.')
    print(json.dumps(report, indent=2))
