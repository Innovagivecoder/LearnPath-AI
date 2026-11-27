import unittest
from main import Input, rank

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

if __name__ == '__main__':
    unittest.main()
