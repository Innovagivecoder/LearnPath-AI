import unittest
from main import Input, rank, DiscoverInput, discover

def course(id, skills, pre=()):
    return {'_id': id, 'title': id, 'skills': skills, 'prerequisites': list(pre), 'duration': 10}

class RecommendationTests(unittest.TestCase):
    def test_prerequisite_order(self):
        result = rank(Input(courses=[course('advanced',['React'],['JS']),course('basic',['JS'])],target=['React']))
        self.assertEqual([x['_id'] for x in result['path']],['basic','advanced'])
    def test_cycle(self):
        result = rank(Input(courses=[course('a',['A'],['B']),course('b',['B'],['A'])],target=['A']))
        self.assertEqual(result['path'],[])
        self.assertEqual(result['uncovered'],['A'])
    def test_completed(self):
        result = rank(Input(courses=[course('a',['A'])],known=['A'],target=['A'],completed=['a']))
        self.assertEqual(result['gaps'],[])
        self.assertEqual(result['recommendations'],[])
    def test_feedback(self):
        base = dict(courses=[course('a',['A'])],target=['A'])
        initial = rank(Input(**base))['recommendations'][0]['score']
        rejected = rank(Input(**base,feedback=[{'course':'a','interaction':'Rejected'}]))['recommendations'][0]['score']
        self.assertLess(rejected,initial)

CAREERS = [
    {'name': 'Robotics Engineer', 'skills': ['Python', 'ROS'], 'tags': ['robots', 'hardware'], 'branches': ['ECE', 'ME']},
    {'name': 'Frontend Developer', 'skills': ['HTML', 'CSS'], 'tags': ['web', 'design'], 'branches': ['CSE']},
]

class DiscoveryTests(unittest.TestCase):
    def test_quiz_drives_ranking(self):
        r = discover(DiscoverInput(careers=CAREERS, answers=[['robots'], ['hardware']]))
        self.assertEqual(r['careers'][0]['name'], 'Robotics Engineer')
    def test_cross_branch_flag_and_no_branch_bias(self):
        r = discover(DiscoverInput(careers=CAREERS, answers=[['robots']], branch='CSE'))
        top = r['careers'][0]
        self.assertEqual(top['name'], 'Robotics Engineer')  # CSE student still gets Robotics
        self.assertTrue(top['crossBranch'])
        self.assertFalse(r['careers'][1]['crossBranch'])
    def test_skills_count_and_missing(self):
        r = discover(DiscoverInput(careers=CAREERS, known=['html', 'CSS']))
        self.assertEqual(r['careers'][0]['name'], 'Frontend Developer')
        self.assertEqual(r['careers'][0]['score'], 1.0)
        self.assertEqual(r['careers'][0]['missing'], [])
    def test_empty_input(self):
        r = discover(DiscoverInput(careers=CAREERS))
        self.assertTrue(all(c['score'] == 0 for c in r['careers']))

if __name__ == '__main__':
    unittest.main()
