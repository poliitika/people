import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

if not (Path(__file__).resolve().parents[2] / 'candidacies/tools/validate.py').is_file():
    raise unittest.SkipTest('Check out candidacies alongside people for import tests')

from import_rk2023 import ELECTION, NS, import_pair


CANDIDATE = '''<candidate><forename>Test</forename><surname>Example</surname>
<registrationNumber>{}</registrationNumber><votes>{}</votes><districtNumber>1</districtNumber>
<elected>{}</elected>{}</candidate>'''
REPORT = f'''<OutputReport xmlns="{NS[1:-1]}">
<electionCode>RK_2023</electionCode><reportType>RESULTS</reportType><electionType>RK</electionType>
<electionDate>2023-03-05</electionDate><data><electionResult><statistics><votes>7</votes>
<confirmedPollingStationsCount>1</confirmedPollingStationsCount><totalPollingStationsCount>1</totalPollingStationsCount>
<eVotesCounted>true</eVotesCounted></statistics><votesAndMandates>
<party><name>Test List</name><votes>7</votes><numberOfMandates>1</numberOfMandates>
<candidates>{CANDIDATE.format(101, 7, 'true', '<mandateType>PERSONAL</mandateType>')}</candidates></party>
<independentCandidates><votes>0</votes><numberOfMandates>0</numberOfMandates>
<candidates>{CANDIDATE.format(102, 0, 'false', '')}</candidates></independentCandidates>
</votesAndMandates></electionResult></data></OutputReport>'''.encode()
ELECTIONS = {'country_code': 'ee', 'elections': {ELECTION: {
    'election_date': '2023-03-05', 'voting_districts': 1, 'candidates': 2, 'valid_ballots': 7,
    'seats': 1, 'mandates_by_type': {'personal': 1, 'district': 0, 'compensation': 0},
    'districts': {'1': {'candidates': 2, 'elected_candidates': 1}}, 'results': {
        'parties': {'ee:reg:00000001': {'name': 'Test List', 'votes': 7, 'seats': 1, 'candidates': 1}},
        'independents': {'votes': 0, 'seats': 0, 'candidates': 1}}}}}


class ImportTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.output = Path(tmp.name) / 'private'

    def test_namesakes_zero_votes_and_repeat(self):
        result = import_pair(REPORT, ELECTIONS, self.output)
        self.assertEqual((result['people'], result['candidacies'], result['votes']), (2, 2, 7))
        self.assertNotIn('Example', json.dumps(result))
        before = {p: p.read_bytes() for p in self.output.iterdir()}
        self.assertEqual(len(before), 2)
        self.assertFalse(any(p.stat().st_mode & 0o077 for p in [self.output, *before]))
        with patch('import_rk2023.uuid4', side_effect=AssertionError):
            self.assertEqual(import_pair(REPORT, ELECTIONS, self.output), result)
            with self.assertRaises(ValueError):
                import_pair(REPORT.replace(b'Example', b'Changed'), ELECTIONS, self.output)
        self.assertEqual(before, {p: p.read_bytes() for p in self.output.iterdir()})

    def test_legacy_pair_is_verified_in_memory_only(self):
        result = import_pair(REPORT, ELECTIONS, self.output)
        p, c = self.output / 'people.json', self.output / 'candidacies.json'
        index, snapshot = json.loads(p.read_bytes()), json.loads(c.read_bytes())
        for row in snapshot['candidacies'].values():
            self.assertNotIn('ballot_name', row)
            self.assertEqual(row.pop('elected'), row['ballot_number'] == '101')
            self.assertEqual(row.pop('elected_source'), row['source'])
            self.assertEqual(row.pop('mandate_type', None), 'personal' if row['ballot_number'] == '101' else None)
            row['ballot_name'] = index['people'][row['person_id']].pop('name')
            self.assertEqual(row['ballot_name'], 'Test Example')
        p.write_text(json.dumps(index))
        c.write_text(json.dumps(snapshot))
        before = p.read_bytes(), c.read_bytes()
        self.assertEqual(import_pair(REPORT, ELECTIONS, self.output), result)
        self.assertEqual(before, (p.read_bytes(), c.read_bytes()))

    def test_source_parts_and_display_case(self):
        raw = REPORT.replace(b'>Test<', '>ÕIE ANN<'.encode()).replace(b'>Example<', b'>TEST-LIND<')
        result = import_pair(raw, ELECTIONS, self.output)
        index = json.loads((self.output / 'people.json').read_bytes())
        self.assertEqual(index['name_pattern'], '{given_name} {family_name}')
        for person in index['people'].values():
            self.assertEqual(person['name'], 'Õie Ann Test-Lind')
            self.assertEqual(person['ballot_name'], 'ÕIE ANN TEST-LIND')
            self.assertEqual(person['given_name'], 'Õie Ann')
            self.assertEqual(person['family_name'], 'Test-Lind')
            self.assertNotIn('middle_name', person)
        self.assertEqual(import_pair(raw, ELECTIONS, self.output), result)
        with self.assertRaises(ValueError):
            import_pair(raw.replace(b' ANN</forename><surname>', b'</forename><surname>ANN '), ELECTIONS, self.output)

    def test_incomplete_or_wrong_results_leave_no_files(self):
        for old, new in [(b'102', b'101'), (b'RK_2023', b'RK_2019'), (b'true', b'false'),
                         (b'<elected>true', b'<elected>false'), (b'<elected>false', b'<elected>true'),
                         (b'PERSONAL', b'COMPENSATION'), (b'<elected>false', b'<elected>unknown'),
                         (b'Example', b'Example1'), (b'<votes>7', b'<votes>6'),
                         (b'<districtNumber>1', b'<districtNumber>2'), (b'<data>', b'<!DOCTYPE x><data>')]:
            with self.subTest(field=old), self.assertRaises(ValueError):
                import_pair(REPORT.replace(old, new), ELECTIONS, self.output)
            self.assertFalse(self.output.exists())

    def test_missing_half_is_not_recreated(self):
        import_pair(REPORT, ELECTIONS, self.output)
        (self.output / 'people.json').unlink()
        with self.assertRaises(FileNotFoundError):
            import_pair(REPORT, ELECTIONS, self.output)
        self.assertFalse((self.output / 'people.json').exists())
