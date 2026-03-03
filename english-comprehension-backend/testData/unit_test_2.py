import unittest
from updateData import read_json_file
from englishTest import obtain_result

class TestObtainResult(unittest.TestCase):
    def test_obtain_result(self):
        array1 = read_json_file()
        json_to_compare = {'data':{
    'topic': 'poetry',
    'passage': 'Free verse is a form of poetry that does not follow a specific rhyme scheme or meter. Unlike traditional forms with strict structural elements, free verse allows poets greater freedom in expressing their thoughts and emotions. Poets using free verse focus on the natural cadence of language, relying on rhythm and word choice to create a unique and impactful poetic style. This form of poetry became popular in the 20th century as poets sought to break away from conventional constraints.',
    'question': 'How does the absence of a rhyme scheme contribute to the impact of free verse?',
    'answer': 'The absence of a rhyme scheme in free verse contributes to its impact by allowing poets greater freedom and flexibility in expression, breaking away from traditional constraints and fostering a more organic flow of language.'
}}

        result = obtain_result(array1, json_to_compare)
        expected_result=[{'correct_answer': 'The absence of a rhyme scheme in free verse contributes to its impact by allowing poets greater freedom and flexibility in expression, breaking away from traditional constraints and fostering a more organic flow of language.', 'user_answer': 'The absence of a rhyme scheme in free verse contributes to its impact by allowing poets greater freedom and flexibility in expression, breaking away from traditional constraints and fostering a more organic flow of language.', 'similarity_score': 1.0000000000000009, 'next_question': '', 'marks': 2}, {'Total Number': 2}]
        self.assertEqual(result, expected_result)  
if __name__ == '__main__':
    unittest.main()

