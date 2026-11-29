import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


app = FastAPI(title="homepage-app")


api_app = FastAPI(title="api-app")

app.mount("/api", api_app)

app.mount("/", StaticFiles(directory="instagram-template", html=True), name="instagram-template") 

@api_app.get("/test")
async def say_hello():
    return {"message": "Hello World"}

uvicorn.run(app, host="0.0.0.0", port=8000)
