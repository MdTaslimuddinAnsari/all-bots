


import unittest
import json
from updateData import read_json_file, append_to_blank_array

class TestYourModule(unittest.TestCase):

    def setUp(self):
        # You may want to set up any initial conditions or data here
        pass

    def test_read_json_file(self):
        # Test if the function can read the JSON file correctly
        expected_data = read_json_file()

        actual_data = read_json_file()
        self.assertEqual(actual_data, expected_data)

    def test_append_to_blank_array(self):
        # Test if the function appends new data correctly to an empty array
        alldata = []
        data_to_append = [
    {
      "topic": "science",
      "passage": "It's Photosynthesis is a vital process in the plant kingdom where green plants, algae, and some bacteria convert light energy into chemical energy. This process occurs in chloroplasts, the cellular organelles responsible for capturing sunlight. During photosynthesis, carbon dioxide and water are combined to produce glucose and oxygen. This glucose serves as a primary energy source for the plant, while the released oxygen is essential for supporting life on Earth.",
      "questions": [
        {
          "question": "What is photosynthesis?",
          "answer": "Photosynthesis is the process where plants, algae, and some bacteria convert light energy into chemical energy, occurring in chloroplasts."
        },
        {
          "question": "Where does photosynthesis take place?",
          "answer": "Photosynthesis takes place in chloroplasts, the cellular organelles responsible for capturing sunlight."
        },
        {
          "question": "What are the products of photosynthesis?",
          "answer": "The products of photosynthesis are glucose (a primary energy source for the plant) and oxygen."
        },
        {
          "question": "Why is photosynthesis essential for plants?",
          "answer": "Photosynthesis is essential for plants because it provides them with a primary energy source in the form of glucose."
        },
        {
          "question": "How does photosynthesis contribute to supporting life on Earth?",
          "answer": "Photosynthesis contributes to supporting life on Earth by releasing oxygen, which is vital for many living organisms."
        }
      ]
    },
    {
      "topic": "science",
      "passage": "I am dev Newton's laws of motion are fundamental principles that describe the motion of objects. The first law, also known as the law of inertia, states that an object at rest will stay at rest, and an object in motion will stay in motion unless acted upon by an external force. The second law defines the relationship between an object's mass, acceleration, and force applied. The third law states that for every action, there is an equal and opposite reaction.",
      "questions": [
        {
          "question": "What is Newton's first law of motion?",
          "answer": "Newton's first law, the law of inertia, states that an object at rest will stay at rest, and an object in motion will stay in motion unless acted upon by an external force."
        },
        {
          "question": "What does Newton's second law describe?",
          "answer": "Newton's second law describes the relationship between an object's mass, acceleration, and the force applied to it."
        },
        {
          "question": "What is the third law of motion according to Newton?",
          "answer": "Newton's third law states that for every action, there is an equal and opposite reaction."
        },
        {
          "question": "How is inertia related to Newton's laws?",
          "answer": "Inertia is related to Newton's laws through the first law, which describes an object's tendency to stay at rest or in motion."
        },
        {
          "question": "In simple terms, what does Newton's second law state?",
          "answer": "In simple terms, Newton's second law states that the force applied to an object is equal to the mass of the object multiplied by its acceleration."
        }
      ]
    },
    {
      "topic": "nana",
      "passage": "Tu Hai The periodic table is a tabular arrangement of chemical elements, organized based on their atomic number and recurring chemical properties. Elements in the same column, known as groups, share similar characteristics. The rows, called periods, represent the increasing order of atomic numbers. Each element is denoted by its symbol, and the table provides valuable information about an element's properties and relationships with other elements.",
      "questions": [
        {
          "question": "What is the periodic table?",
          "answer": "The periodic table is a tabular arrangement of chemical elements, organized based on their atomic number and recurring chemical properties."
        },
        {
          "question": "What does the position of an element in the periodic table indicate?",
          "answer": "The position of an element in the periodic table indicates its atomic number and recurring chemical properties."
        },
        {
          "question": "What are groups in the periodic table?",
          "answer": "Groups in the periodic table are columns where elements share similar characteristics."
        },
        {
          "question": "How are periods defined in the periodic table?",
          "answer": "Periods in the periodic table represent the increasing order of atomic numbers."
        },
        {
          "question": "What information does the periodic table provide about an element?",
          "answer": "The periodic table provides valuable information about an element's properties and its relationships with other elements."
        }
      ]
    }]

        expected_result = data_to_append
        actual_result = append_to_blank_array(alldata, data_to_append)
        self.assertEqual(actual_result, expected_result)

    def test_append_to_blank_array_existing_data(self):
        # Test if the function appends only new data to an existing array
        existing_data = read_json_file()

        data_to_append = [
    {
      "topic": "science",
      "passage": "It's Photosynthesis is a vital process in the plant kingdom where green plants, algae, and some bacteria convert light energy into chemical energy. This process occurs in chloroplasts, the cellular organelles responsible for capturing sunlight. During photosynthesis, carbon dioxide and water are combined to produce glucose and oxygen. This glucose serves as a primary energy source for the plant, while the released oxygen is essential for supporting life on Earth.",
      "questions": [
        {
          "question": "What is photosynthesis?",
          "answer": "Photosynthesis is the process where plants, algae, and some bacteria convert light energy into chemical energy, occurring in chloroplasts."
        },
        {
          "question": "Where does photosynthesis take place?",
          "answer": "Photosynthesis takes place in chloroplasts, the cellular organelles responsible for capturing sunlight."
        },
        {
          "question": "What are the products of photosynthesis?",
          "answer": "The products of photosynthesis are glucose (a primary energy source for the plant) and oxygen."
        },
        {
          "question": "Why is photosynthesis essential for plants?",
          "answer": "Photosynthesis is essential for plants because it provides them with a primary energy source in the form of glucose."
        },
        {
          "question": "How does photosynthesis contribute to supporting life on Earth?",
          "answer": "Photosynthesis contributes to supporting life on Earth by releasing oxygen, which is vital for many living organisms."
        }
      ]
    },
    {
      "topic": "science",
      "passage": "I am dev Newton's laws of motion are fundamental principles that describe the motion of objects. The first law, also known as the law of inertia, states that an object at rest will stay at rest, and an object in motion will stay in motion unless acted upon by an external force. The second law defines the relationship between an object's mass, acceleration, and force applied. The third law states that for every action, there is an equal and opposite reaction.",
      "questions": [
        {
          "question": "What is Newton's first law of motion?",
          "answer": "Newton's first law, the law of inertia, states that an object at rest will stay at rest, and an object in motion will stay in motion unless acted upon by an external force."
        },
        {
          "question": "What does Newton's second law describe?",
          "answer": "Newton's second law describes the relationship between an object's mass, acceleration, and the force applied to it."
        },
        {
          "question": "What is the third law of motion according to Newton?",
          "answer": "Newton's third law states that for every action, there is an equal and opposite reaction."
        },
        {
          "question": "How is inertia related to Newton's laws?",
          "answer": "Inertia is related to Newton's laws through the first law, which describes an object's tendency to stay at rest or in motion."
        },
        {
          "question": "In simple terms, what does Newton's second law state?",
          "answer": "In simple terms, Newton's second law states that the force applied to an object is equal to the mass of the object multiplied by its acceleration."
        }
      ]
    },
    {
      "topic": "nana",
      "passage": "Tu Hai The periodic table is a tabular arrangement of chemical elements, organized based on their atomic number and recurring chemical properties. Elements in the same column, known as groups, share similar characteristics. The rows, called periods, represent the increasing order of atomic numbers. Each element is denoted by its symbol, and the table provides valuable information about an element's properties and relationships with other elements.",
      "questions": [
        {
          "question": "What is the periodic table?",
          "answer": "The periodic table is a tabular arrangement of chemical elements, organized based on their atomic number and recurring chemical properties."
        },
        {
          "question": "What does the position of an element in the periodic table indicate?",
          "answer": "The position of an element in the periodic table indicates its atomic number and recurring chemical properties."
        },
        {
          "question": "What are groups in the periodic table?",
          "answer": "Groups in the periodic table are columns where elements share similar characteristics."
        },
        {
          "question": "How are periods defined in the periodic table?",
          "answer": "Periods in the periodic table represent the increasing order of atomic numbers."
        },
        {
          "question": "What information does the periodic table provide about an element?",
          "answer": "The periodic table provides valuable information about an element's properties and its relationships with other elements."
        }
      ]
    }]

        alldata = existing_data.copy()
        expected_result = existing_data + data_to_append
        actual_result = append_to_blank_array(alldata, data_to_append)
        self.assertEqual(actual_result, expected_result)

if __name__ == '__main__':
    unittest.main()