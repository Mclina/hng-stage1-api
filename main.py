from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
async def root():
    return JSONResponse(content={"message": "API is running"})

@app.get("/health")
async def health():
    return JSONResponse(content={"message": "healthy"})

@app.get("/me")
async def me():
    return JSONResponse(content={
        "name": "Mariacelin Oshiomah",
        "email": "mariacelinoh@gmail.com",
        "github": "https://github.com/Mclina"
    })
