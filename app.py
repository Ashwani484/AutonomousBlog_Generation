import uvicorn
from fastapi import FastAPI, Request
from src.graph.graph_builder import GraphBuilder
from src.llm.llm import init_llm
import json

import os
from dotenv import load_dotenv
load_dotenv()

app=FastAPI()

print(os.getenv("LANGCHAIN_API_KEY"))

from pydantic import BaseModel

class BlogRequest(BaseModel):
    topic: str
    language: str | None = None

@app.post("/blogs")
async def create_blogs(request:BlogRequest):
    data= request.json()
    print(data)
    topic= request.topic
    language = request.language
    print(language)

    llm=init_llm("openAI")
    ## get the graph
    graph_builder=GraphBuilder(llm)
    if topic and language:
        graph=graph_builder.setup_graph(usecase="language")
        state=graph.invoke({"topic":topic,"current_language":language.lower()})

    elif topic:
        graph=graph_builder.setup_graph(usecase="topic")
        state=graph.invoke({"topic":topic})

        print("@#@#@#@#",state)
    
    return {"data":state}

if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)


