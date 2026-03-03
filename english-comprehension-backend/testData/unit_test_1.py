import unittest
from answer_check import cosineSimilarity  

class TestCosineSimilarity(unittest.TestCase):

    def test_cosine_similarity_greater_equal(self):
        expected_answer = "My name is Devendra."
        bot_answer = "My name is Devendra."
        similarity_score = cosineSimilarity(expected_answer, bot_answer)
        self.assertGreaterEqual(similarity_score, 0.7)
        
    def test_cosine_similarity_less_equal(self):
        expected_answer = "Python is a programming language."
        bot_answer = "Hi Python is a programming language."
        similarity_score = cosineSimilarity(expected_answer, bot_answer)
        self.assertLessEqual(similarity_score, 0.98)

if __name__ == '__main__':
    unittest.main()