from fastapi import FastAPI
from rag_pipline import build_pipeline


app = FastAPI()
chain = build_pipeline(r"SimulationPdf.pdf")

@app.post("/summery")
async def summery(query: str):
   print(query)
   res = chain.invoke(query)
   return {"answer":res}
    


   


