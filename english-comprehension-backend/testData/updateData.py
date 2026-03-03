import json
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import random
from englishTest import obtain_result
from fastapi import FastAPI, HTTPException, Body
app = FastAPI()
def read_json_file():
    file_path="/home/naveen/Desktop/english-comprehension-backend/testData/Content/data.json"
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

def append_to_blank_array(alldata, data):
    for item in data:
        passage_exists = any(i["passage"] == item["passage"] for i in alldata)
        if not passage_exists:
            alldata.append(item)
    return alldata