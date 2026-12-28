import json
from pathlib import Path
import unittest
from uuid import uuid4

from jsonschema import Draft202012Validator, FormatChecker

from check_links import check_links


ROOT = Path(__file__).resolve().parents[1]
CANDIDACIES = ROOT.parent / 'candidacies/candidacies.schema.json'
SOURCE = 'https://example.org/evidence'


def validator(path):
    schema = json.loads(path.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


class PeopleTest(unittest.TestCase):
    def setUp(self):
        self.pid = str(uuid4())
        self.ids = [f'ee:candidacy:{uuid4()}' for _ in range(2)]
        metadata = {'country_code': 'ee', 'retrieved_on': '2026-12-21', 'sources': [SOURCE]}
        self.elections = {'country_code': 'ee', 'elections': {
            f'ee:election:parliament:{year}': {'election_date': f'{year}-03-01'} for year in (2019, 2023)}}
        evidence = 'https://example.org/repeat-results'
        self.index = dict(metadata, people={self.pid: {'name': 'Example', 'candidacy_ids': self.ids,
                                                     'link_sources': dict.fromkeys(self.ids, evidence)}})
        self.index['sources'] = [SOURCE, evidence]
        self.snapshot = dict(metadata, candidacies={
            key: {'person_id': self.pid, 'source': SOURCE,
                  'election_id': f'ee:election:parliament:{year}', 'district_code': '1', 'independent': True}
            for key, year in zip(self.ids, (2023, 2019))})

    def test_minimal_identity(self):
        schema = validator(ROOT / 'people.schema.json')
        schema.validate(self.index)
        check_links(self.index, self.snapshot, self.elections)
        person = self.index['people'][self.pid]
        for key, record in [('ee:person:example', person), ('00000000-0000-1000-8000-000000000000', person),
                            (self.pid, dict(person, name=' ')), (self.pid, dict(person, national_id='forbidden')),
                            (self.pid, {'candidacy_ids': self.ids}), (self.pid, dict(person, name_history={})),
                            (self.pid, dict(person, candidacy_ids=[])), (self.pid, dict(person, candidacy_ids=self.ids * 2))]:
            self.assertFalse(schema.is_valid(dict(self.index, people={key: record})))

    def test_biography_cannot_replace_candidacy(self):
        schema = validator(ROOT / 'people.schema.json')
        person = {'name': 'Example', 'candidacy_ids': [], 'source': SOURCE,
                  'birth_date': '1890', 'birth_date_source': SOURCE}
        self.index['people'][str(uuid4())] = person
        self.assertFalse(schema.is_valid(self.index))
        with self.assertRaisesRegex(ValueError, 'without a candidacy'):
            check_links(self.index, self.snapshot, self.elections)

    def test_candidate_list_and_unused_sources(self):
        first, second = self.ids
        del self.snapshot['candidacies'][second]
        row = self.snapshot['candidacies'][first]
        del row['district_code'], row['independent']
        row['candidate_list_row'] = 1
        person = self.index['people'][self.pid]
        person.update(candidacy_ids=[first], source=SOURCE)
        del person['link_sources']
        with self.assertRaisesRegex(ValueError, 'Unused source'):
            check_links(self.index, self.snapshot, self.elections)
        self.index['sources'] = [SOURCE]
        check_links(self.index, self.snapshot, self.elections)
        person['source'] = 'https://example.org/other'
        with self.assertRaisesRegex(ValueError, 'person evidence'):
            check_links(self.index, self.snapshot, self.elections)
        self.index['sources'].append(person['source'])
        with self.assertRaisesRegex(ValueError, 'candidate list'):
            check_links(self.index, self.snapshot, self.elections)

    def test_name_patterns(self):
        schema = validator(ROOT / 'people.schema.json')
        for pattern in ('{family_name}{given_name}', '{family_name}, {given_name} {middle_name}', '{given_name}'):
            schema.validate(dict(self.index, name_pattern=pattern))
        for pattern in ('{name}', '{given_name} {given_name}', '{given_name} {family_name} {given_name}', ''):
            self.assertFalse(schema.is_valid(dict(self.index, name_pattern=pattern)))

    def test_sourced_life_dates(self):
        schema = validator(ROOT / 'people.schema.json')
        person = self.index['people'][self.pid]
        for field in ('birth_date', 'death_date'):
            for value in ('1980', '1980-02', '1980-02-29'):
                for qualifier in ('approximate', 'probable'):
                    record = {**person, field: value, field + '_source': SOURCE, field + '_qualifier': qualifier}
                    index = dict(self.index, people={self.pid: record})
                    schema.validate(index)
                    check_links(index, self.snapshot, self.elections)
            for invalid in ('', '0000', '1980-00', '1980-13', '1981-02-29', '1980-2-3', '1980?', 1980):
                self.assertFalse(schema.is_valid(dict(self.index, people={self.pid: {
                    **person, field: invalid, field + '_source': SOURCE}})))
            for fields in ({field: '1980'}, {field + '_source': SOURCE}, {field + '_qualifier': 'probable'},
                           {field: '1980', field + '_source': SOURCE, field + '_qualifier': 'guess'}):
                self.assertFalse(schema.is_valid(dict(self.index, people={self.pid: {**person, **fields}})))
            record[field + '_source'] = 'https://example.org/unlisted'
            with self.assertRaisesRegex(ValueError, 'date evidence'):
                check_links(index, self.snapshot, self.elections)

    def test_life_date_order_respects_precision(self):
        person = self.index['people'][self.pid]
        person.update(birth_date='1980-02-29', birth_date_source=SOURCE, death_date_source=SOURCE)
        for death in ('1980', '1980-02', '1980-02-29', '2026-12'):
            person['death_date'] = death
            check_links(self.index, self.snapshot, self.elections)
        for death in ('1979', '1980-01', '1980-02-28', '2026-12-22', '2027'):
            person['death_date'] = death
            with self.assertRaisesRegex(ValueError, 'before birth|after snapshot'):
                check_links(self.index, self.snapshot, self.elections)
        person.update(birth_date='2020', death_date='2026')
        with self.assertRaisesRegex(ValueError, 'Candidacy before birth'):
            check_links(self.index, self.snapshot, self.elections)

    def test_name_parts_and_sourced_alternatives(self):
        person = self.index['people'][self.pid]
        person.update(name='Example A Test', given_name='Example', middle_name='A', family_name='Test',
                      ballot_name='EXAMPLE A TEST', name_history={self.ids[1]: 'Example A Test'})
        schema = validator(ROOT / 'people.schema.json')
        for kind in ('legal', 'known_as', 'pseudonym'):
            person['other_names'] = [{'type': kind, 'name': 'Example', 'source': SOURCE}]
            schema.validate(self.index)
            check_links(self.index, self.snapshot, self.elections)
        other = person['other_names'][0]
        other['source'] = 'https://example.org/unlisted'
        with self.assertRaisesRegex(ValueError, 'name evidence'):
            check_links(self.index, self.snapshot, self.elections)
        del other['source']
        self.assertFalse(schema.is_valid(self.index))
        del person['other_names']
        person['name_history'][self.ids[1]] = person['ballot_name']
        with self.assertRaisesRegex(ValueError, 'Name history'):
            check_links(self.index, self.snapshot, self.elections)

    def test_name_history_follows_election_dates_and_verified_links(self):
        latest, earlier = self.ids
        person = self.index['people'][self.pid]
        person['name_history'] = {earlier: 'Earlier spelling'}
        schema = validator(ROOT / 'people.schema.json')
        schema.validate(self.index)
        check_links(self.index, self.snapshot, self.elections)
        for history in ({earlier: ' '}, {'wrong-key': 'Alias'}):
            person['name_history'] = history
            self.assertFalse(schema.is_valid(self.index))
        for key, name in [(latest, 'Old'), ('ee:candidacy:' + str(uuid4()), 'Other'), (earlier, person['name'])]:
            person['name_history'] = {key: name}
            with self.assertRaisesRegex(ValueError, 'Name history'):
                check_links(self.index, self.snapshot, self.elections)
        del person['name_history']
        person['candidacy_ids'].reverse()
        with self.assertRaisesRegex(ValueError, 'newest first'):
            check_links(self.index, self.snapshot, self.elections)

    def test_cross_election_evidence(self):
        person = self.index['people'][self.pid]
        schema = validator(ROOT / 'people.schema.json')
        evidence = person.pop('link_sources')
        self.assertFalse(schema.is_valid(self.index))
        for refs in [{}, {self.ids[0]: SOURCE}, dict(evidence, invalid=SOURCE),
                     dict.fromkeys(self.ids, 'https://example.org/unlisted'), dict.fromkeys(self.ids, SOURCE)]:
            person['link_sources'] = refs
            with self.assertRaisesRegex(ValueError, 'evidence'):
                check_links(self.index, self.snapshot, self.elections)
        person['link_sources'] = evidence
        self.snapshot['candidacies'][self.ids[1]]['election_id'] = 'ee:election:parliament:2023'
        with self.assertRaisesRegex(ValueError, 'same election'):
            check_links(self.index, self.snapshot, self.elections)

    def test_split_namesakes_and_remove_last_link(self):
        # Two identical ballot names are not evidence that these are the same person.
        first, second = self.ids
        other = str(uuid4())
        self.snapshot['candidacies'][second]['person_id'] = other
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot, self.elections)
        self.index['people'][self.pid]['candidacy_ids'] = [first]
        del self.index['people'][self.pid]['link_sources']
        self.index['sources'] = [SOURCE]
        self.index['people'][other] = {'name': 'Example', 'candidacy_ids': [second]}
        check_links(self.index, self.snapshot, self.elections)

        del self.snapshot['candidacies'][second]
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot, self.elections)
        del self.index['people'][other]
        check_links(self.index, self.snapshot, self.elections)
        self.assertEqual(self.snapshot['candidacies'][first]['person_id'], self.pid)

    def test_unlinked_result_is_not_a_person(self):
        first, second = self.ids
        row = self.snapshot['candidacies'][first]
        del row['person_id']
        row['ballot_number'] = '101'
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot, self.elections)
        self.index['people'][self.pid]['candidacy_ids'] = [second]
        del self.index['people'][self.pid]['link_sources']
        self.index['sources'] = [SOURCE]
        check_links(self.index, self.snapshot, self.elections)

    def test_unverified_links(self):
        for ids in [[], self.ids[:1], self.ids * 2, ['ee:candidacy:' + str(uuid4())]]:
            with self.assertRaises(ValueError):
                index = dict(self.index, people={self.pid: {'name': 'Example', 'candidacy_ids': ids}})
                check_links(index, self.snapshot, self.elections)
        for patch in [{'country_code': 'lv'}, {'sources': ['https://example.org/other']}]:
            with self.assertRaises(ValueError):
                check_links({**self.index, **patch}, self.snapshot, self.elections)
        self.snapshot['candidacies'][self.ids[0]]['person_id'] = str(uuid4())
        with self.assertRaisesRegex(ValueError, 'different person'):
            check_links(self.index, self.snapshot, self.elections)

    @unittest.skipUnless(CANDIDACIES.is_file(), 'Check out candidacies alongside people')
    def test_candidacy_schema(self):
        validator(CANDIDACIES).validate(self.snapshot)
        check_links(self.index, self.snapshot, self.elections)
