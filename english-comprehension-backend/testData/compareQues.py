def compare_questions(json1, json2):
  data1 = json1
  data2 = json2

  if 'questions' in data1 and 'question' in data2:
      question_to_match = data2['question']

      for idx, q in enumerate(data1['questions']):
          if 'question' in q and q['question'] == question_to_match:
              # If match found, return the next question
              if idx + 1 < len(data1['questions']):
                  
                  return data1['questions'][idx + 1]['question']
              else:
                  return ''

  return "Question not found in the provided JSON structures."

