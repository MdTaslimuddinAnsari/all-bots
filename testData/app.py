from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from Content.data import alldData
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
app = FastAPI()

data = alldData
class Topic(BaseModel):
    topic: str

@app.post("/get_questions")
async def get_questions(topic_data: Topic, page: Optional[int] = Query(1, ge=1), per_page: Optional[int] = Query(5, le=100)):
    requested_topic = topic_data.topic.lower()
    
    matching_passages = [passage for passage in data if passage["topic"].lower() == requested_topic]

    if not matching_passages:
        raise HTTPException(status_code=404, detail=f"Topic '{requested_topic}' not found.")
    
    selected_passage = matching_passages[page-1]
    total_questions = selected_passage.get("questions", [])
    
    start_index = (page - 1) * per_page
    end_index = start_index + per_page

    return {
        "passage": selected_passage["passage"],
        "questions": selected_passage["questions"],
        "page": page,
        "per_page": per_page,
        "total_questions": len(total_questions)
    }

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
