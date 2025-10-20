from fastapi import FastAPI, HTTPException, Query, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from typing import Optional, List
from hashlib import sha256
import logging

from models import strings_db
from schemas import StringRequest, StringResponse, FilteredStringsResponse, NaturalLanguageResponse
from utils import analyze_string, parse_natural_language_query

app = FastAPI(title="String Analyzer Service")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)
logger = logging.getLogger(__name__)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


CAT_FACTS_URL = "https://catfact.ninja/fact"


@app.get("/", response_model=dict)
async def root():
    """Root endpoint"""
    return {"message": "Hello, World!"}


@app.get("/health", response_model=dict)
async def health_check():
    """Health check endpoint"""
    return JSONResponse(
        content={"status": "ok"},
        status_code=status.HTTP_200_OK
    )


@app.post("/strings", response_model=StringResponse, status_code=201)
def create_string(data: StringRequest):
    value = data.value.strip()
    if not value:
        raise HTTPException(status_code=400, detail=" Invalid request body or missing \"value\" field")

    hash_id = sha256(value.encode()).hexdigest()
    if hash_id in strings_db:
        raise HTTPException(status_code=409, detail="String already exists in the system")

    properties = analyze_string(value)
    record = {
        "id": hash_id,
        "value": value,
        "properties": properties,
        "created_at": datetime.utcnow().isoformat() + "Z"
    }

    strings_db[hash_id] = record
    return record


@app.get("/filter-by-natural-language", response_model=NaturalLanguageResponse)
async def filter_by_natural_language(query: str = Query(..., description="Natural language query to interpret")):
    parsed = parse_natural_language_query(query)
    filters = parsed["parsed_filters"]

    if not filters:
        raise HTTPException(status_code=400, detail="Unable to parse natural language query")

    filtered = list(strings_db.values())


    if "word_count" in filters:
        filtered = [s for s in filtered if s["properties"]["word_count"] == filters["word_count"]]
    if "is_palindrome" in filters:
        filtered = [s for s in filtered if s["properties"]["is_palindrome"] == filters["is_palindrome"]]
    if "min_length" in filters:
        filtered = [s for s in filtered if s["properties"]["length"] >= filters["min_length"]]
    if "max_length" in filters:
        filtered = [s for s in filtered if s["properties"]["length"] <= filters["max_length"]]
    if "contains_character" in filters:
        filtered = [s for s in filtered if filters["contains_character"] in s["value"]]

    return {
        "data": filtered,
        "count": len(filtered),
        "interpreted_query": parsed
    }


@app.get("/strings/{string_value}", response_model=StringResponse)
def get_string(string_value: str):
    hash_id = sha256(string_value.encode()).hexdigest()
    if hash_id not in strings_db:
        raise HTTPException(status_code=404, detail="String does not exist in the system")

    return strings_db[hash_id]


@app.get("/strings", response_model=FilteredStringsResponse)
def list_strings(
    is_palindrome: Optional[bool] = None,
    min_length: Optional[int] = None,
    max_length: Optional[int] = None,
    word_count: Optional[int] = None,
    contains_character: Optional[str] = Query(None, min_length=1, max_length=1)
):
    data = list(strings_db.values())

    if is_palindrome is not None:
        data = [d for d in data if d["properties"]["is_palindrome"] == is_palindrome]
    if min_length is not None:
        data = [d for d in data if d["properties"]["length"] >= min_length]
    if max_length is not None:
        data = [d for d in data if d["properties"]["length"] <= max_length]
    if word_count is not None:
        data = [d for d in data if d["properties"]["word_count"] == word_count]
    if contains_character is not None:
        data = [d for d in data if contains_character in d["value"]]

    return {
        "data": data,
        "count": len(data),
        "filters_applied": {
            "is_palindrome": is_palindrome,
            "min_length": min_length,
            "max_length": max_length,
            "word_count": word_count,
            "contains_character": contains_character
        }
    }



@app.delete("/strings/{string_value}", status_code=204)
def delete_string(string_value: str):
    hash_id = sha256(string_value.encode()).hexdigest()
    if hash_id not in strings_db:
        raise HTTPException(status_code=404, detail="String does not exist in the system")

    del strings_db[hash_id]
    return JSONResponse(status_code=204, content={})



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000)