from answer_check import cosineSimilarity
from compareQues import compare_questions
def compare_answers(correct_answers, passage):
    results = []
    total_score = 0
    next_question=compare_questions(correct_answers, passage)
    for q1 in correct_answers["questions"]:
        print("q1",q1)
        if q1["question"]==passage["question"]:
          correct_answer = q1["answer"]
          user_answer = passage["answer"]
          answer = cosineSimilarity(correct_answer, user_answer)
          num = 0
          if answer > 0.98:
              num += 2
              total_score += 2
          elif answer > 0.95:
              num += 1
              total_score += 1
          results.append(
              {
                  "correct_answer": q1["answer"],
                  "user_answer": passage["answer"],
                  "similarity_score": answer,
                  "next_question": next_question,
                  "marks": num
              }
          )
    results.append({"Total Number": total_score})
    return results
def compare_json(json1, json2):
    return json1["topic"] == json2["topic"] and json1["passage"] == json2["passage"]
def obtain_result(array1, json_to_compare):
    for element in array1:
        result = compare_json(element, json_to_compare["data"])
        if result == True:
            total_num = compare_answers(element,  json_to_compare["data"])
            print(total_num)
            return total_num