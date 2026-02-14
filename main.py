from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def index():
    return "Welcome to the FastAPI application!"


@app.get("/first")
async def first():
    return "First Route"

@app.get("/second")
async def second():
    return "Second Route"

@app.get("/third")
async def third():
    return "Third Route"

@app.get("/fourth")
async def fourth():
    return "Fourth Route"