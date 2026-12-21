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
        self.index = dict(metadata, people={self.pid: {'candidacy_ids': self.ids}})
        self.snapshot = dict(metadata, candidacies={
            key: {'person_id': self.pid, 'ballot_name': 'Example', 'source': SOURCE,
                  'election_id': f'ee:election:parliament:{year}', 'district_code': '1', 'independent': True}
            for key, year in zip(self.ids, (2019, 2023))})

    def test_minimal_identity(self):
        schema = validator(ROOT / 'people.schema.json')
        schema.validate(self.index)
        check_links(self.index, self.snapshot)
        person = self.index['people'][self.pid]
        for key, record in [('ee:person:example', person), ('00000000-0000-1000-8000-000000000000', person),
                            (self.pid, dict(person, name='Example')), (self.pid, dict(person, national_id='forbidden')),
                            (self.pid, {'candidacy_ids': []}), (self.pid, {'candidacy_ids': self.ids * 2})]:
            self.assertFalse(schema.is_valid(dict(self.index, people={key: record})))

    def test_split_namesakes_and_remove_last_link(self):
        # Two identical ballot names are not evidence that these are the same person.
        first, second = self.ids
        other = str(uuid4())
        self.snapshot['candidacies'][second]['person_id'] = other
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot)
        self.index['people'][self.pid]['candidacy_ids'] = [first]
        self.index['people'][other] = {'candidacy_ids': [second]}
        check_links(self.index, self.snapshot)

        del self.snapshot['candidacies'][second]
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot)
        del self.index['people'][other]
        check_links(self.index, self.snapshot)
        self.assertEqual(self.snapshot['candidacies'][first]['person_id'], self.pid)

    def test_unlinked_result_is_not_a_person(self):
        first, second = self.ids
        row = self.snapshot['candidacies'][first]
        del row['person_id']
        row['ballot_number'] = '101'
        with self.assertRaises(ValueError):
            check_links(self.index, self.snapshot)
        self.index['people'][self.pid]['candidacy_ids'] = [second]
        check_links(self.index, self.snapshot)

    def test_unverified_links(self):
        for ids in [[], self.ids[:1], self.ids * 2, ['ee:candidacy:' + str(uuid4())]]:
            with self.assertRaises(ValueError):
                check_links(dict(self.index, people={self.pid: {'candidacy_ids': ids}}), self.snapshot)
        for patch in [{'country_code': 'lv'}, {'sources': ['https://example.org/other']}]:
            with self.assertRaises(ValueError):
                check_links({**self.index, **patch}, self.snapshot)
        self.snapshot['candidacies'][self.ids[0]]['person_id'] = str(uuid4())
        with self.assertRaisesRegex(ValueError, 'different person'):
            check_links(self.index, self.snapshot)

    @unittest.skipUnless(CANDIDACIES.is_file(), 'Check out candidacies alongside people')
    def test_candidacy_schema(self):
        validator(CANDIDACIES).validate(self.snapshot)
        check_links(self.index, self.snapshot)
