import json
from Content.data import alldData
from answer_check import cosineSimilarity
array1 = alldData

json_to_compare = {
      "topic": "science",
      "passage": "Newton's laws of motion are fundamental principles that describe the motion of objects. The first law, also known as the law of inertia, states that an object at rest will stay at rest, and an object in motion will stay in motion unless acted upon by an external force. The second law defines the relationship between an object's mass, acceleration, and force applied. The third law states that for every action, there is an equal and opposite reaction.",
      "questions": [
        {
          "question": "What is Newton's first law of motion?",
          "answer": "non"
        },
        {
          "question": "What does Newton's second law describe?",
          "answer": "Newton's second law describes the relationship between an object's mass, acceleration, and the force applied to it."
        },
        {
          "question": "What is the third law of motion according to Newton?",
          "answer": "No"
        },
        {
          "question": "How is inertia related to Newton's laws?",
          "answer": "Inertia is related to Newton's laws through the second law, which describes an object's tendency to stay at rest or in motion."
        },
        {
          "question": "In simple terms, what does Newton's second law state?",
          "answer": "In simple terms, Newton's second law states that the force applied to an object is equal to the mass of the object multiplied by its acceleration."
        }
      ]
    }
def compare_answers(correct_answers, passage):
    for q1, q2 in zip(correct_answers["questions"], passage["questions"]):
        print(f"Correct Answer: {q1['answer']}")
        print(f"User's Answer: {q2['answer']}")
        answer=cosineSimilarity(q1['answer'],q2['answer'])
        print("answer:",answer)
        print()


def compare_json(json1, json2):
    return json1["topic"] == json2["topic"] and json1["passage"] == json2["passage"]

for element in array1:
    result = compare_json(element, json_to_compare)
    if result==True:
        compare_answers(element, json_to_compare)

