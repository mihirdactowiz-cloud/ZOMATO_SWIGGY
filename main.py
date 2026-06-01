from fastapi import FastAPI
from parser import parser
import uvicorn

app = FastAPI()

@app.post("/resturant/data/")
def fetch(url: str):
    data = parser(url)
    if data:
        return {
            'message': 'Data fetched successfully!',
            'response': data
        }
    else:
        return {
            'message': 'Error in api or unsupported URL structure'
        }
    
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="localhost",
        port=8000,
        reload=True
    )