import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.garphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM

import os
from dotenv import load_dotenv
load_dotenv()


app=FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files from frontend build
app.mount("/assets", StaticFiles(directory="frontend/dist/assets"), name="assets")

# Configure LangSmith tracing (optional - set only if you have a valid API key)
langchain_api_key = os.getenv("LANGCHAIN_API_KEY")
if langchain_api_key and not langchain_api_key.startswith("lsv2_0"):
    os.environ["LANGSMITH_API_KEY"] = langchain_api_key
    print("LangSmith tracing enabled")
else:
    print("LangSmith tracing disabled (no valid API key)")

## API's

@app.get("/")
async def read_root():
    return FileResponse("frontend/dist/index.html")

@app.post("/blogs")
async def create_blogs(request:Request):
    
    data=await request.json()
    topic= data.get("topic","")
    language=data.get("language","")
    ## get the llm object

    groqllm=GroqLLM()
    llm=groqllm.get_llm()

    ## get the graph
    graph_builder=GraphBuilder(llm)
    if topic and language:
        graph=graph_builder.setup_graph(usecase="language")
        state=graph.invoke({"topic":topic,"current_language":language.lower()})
    elif topic:
        graph=graph_builder.setup_graph(usecase="topic")
        state=graph.invoke({"topic":topic})
    return {"data":state}

if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)

