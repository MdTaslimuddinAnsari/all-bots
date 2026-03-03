import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import random
from englishTest import obtain_result
from Content.data import alldData
from fastapi import FastAPI, HTTPException, Body
from updateData import read_json_file,append_to_blank_array


app = FastAPI()

data = read_json_file()

class Topic(BaseModel):
    topic: str

array = []
if len(array) == 5:
    array = []

@app.post("/get_questions")
async def get_questions(topic_data: Topic):
    page=1
    requested_topic = topic_data.topic.lower()

    # Shuffle the data to make it random every time
    random.shuffle(data)

    # Get passages that match the requested topic and are not in the array
    matching_passages = [passage for passage in data if passage["topic"].lower() == requested_topic and passage["passage"] not in array]

    if not matching_passages:
        raise HTTPException(status_code=404, detail=f"Topic '{requested_topic}' not found.")

    selected_passage = matching_passages[page-1]

    # Add the selected passage to the array to avoid repetition
    array.append(selected_passage["passage"])

    total_questions = selected_passage.get("questions", [])
    print(len(array))

    return {
        "passage": selected_passage["passage"],
        "questions": selected_passage["questions"],
        "total_questions": len(total_questions)
    }
@app.post("/compare")
async def compare_results(data: dict = Body(...)):
    result = obtain_result(read_json_file(), data)
    output = {"questionAnswer": result[:-1][0]}
    return output

@app.post("/update-data")
async def compare_results(data: dict = Body(...)):
    file_path="/home/naveen/Desktop/english-comprehension-backend/testData/Content/data.json"
    updated_json_array = append_to_blank_array(read_json_file(),data["data"])
    print()
    print(len(read_json_file()))
    print()
    with open(file_path, 'w') as json_file:
        json.dump(updated_json_array, json_file, indent=4)  # The 'indent' parameter is optional for pretty formatting
    print(len(updated_json_array))
    print(data)
    return len(updated_json_array)

if __name__ == "__main__":
    import uvicorn

    # uvicorn.run(app, host="127.0.0.1", port=8000)
# import json
# from fastapi import FastAPI, HTTPException, Query
# from pydantic import BaseModel
# import random
# from englishTest import obtain_result
# from Content.data import alldData
# from fastapi import FastAPI, HTTPException, Body
# from updateData import read_json_file,append_to_blank_array
# app = FastAPI()
# data = read_json_file()
# class Topic(BaseModel):
#     topic: str
#     mark: str
# array = []
# if len(array) == 5:
#     array = []
# @app.post("/compare")
# async def compare_results(data: dict = Body(...)):
#     result = obtain_result(read_json_file(), data)
#     output = {"questionAnswer": result[:-1][0]}
#     return output
# @app.post("/update-data")
# async def compare_results(data: dict = Body(...)):
#     file_path="/home/naveen/Desktop/english-comprehension-backend/testData/Content/data.json"
#     updated_json_array = append_to_blank_array(read_json_file(),data["data"])
#     print()
#     print(len(read_json_file()))
#     print()
#     with open(file_path, 'w') as json_file:
#         json.dump(updated_json_array, json_file, indent=4)  # The 'indent' parameter is optional for pretty formatting
#     print(len(updated_json_array))
#     print(data)
#     return len(updated_json_array)
# @app.post("/get_questions")
# async def get_questions(topic_data: Topic):
#     page = 1
#     requested_topic = topic_data.topic.lower()
#     requested_mark = int(topic_data.mark)
#     # Shuffle the data to make it random every time
#     random.shuffle(data)
#     # Filter passages based on the requested topic and mark
#     if requested_mark >= 70:
#         # If requested_mark is 7 or greater, filter passages with marks greater than or equal to 7
#         matching_passages = [
#             passage for passage in data
#             if passage["topic"].lower() == requested_topic
#             and passage["mark"] >= 70
#             and passage["passage"] not in array
#         ]
#     else:
#         # If requested_mark is less than 7, filter passages with marks less than 7
#         matching_passages = [
#             passage for passage in data
#             if passage["topic"].lower() == requested_topic
#             and passage["mark"] < 70
#             and passage["passage"] not in array
#         ]
#     if not matching_passages:
#         raise HTTPException(status_code=404, detail=f"No passages found for topic '{requested_topic}' with mark criteria.")
#     selected_passage = matching_passages[page-1]
#     # Add the selected passage to the array to avoid repetition
#     array.append(selected_passage["passage"])
#     total_questions = selected_passage.get("questions", [])
#     return {
#         "passage": selected_passage["passage"],
#         "questions": selected_passage["questions"],
#         "total_questions": len(total_questions)
#     }
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=8000)