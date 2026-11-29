import uvicorn
from fastapi import FastAPI,Body
from fastapi.staticfiles import StaticFiles
import fetchuserdata

app = FastAPI(title="homepage-app",docs_url=None, redoc_url=None, openapi_url=None)


api_app = FastAPI(title="api-app")

app.mount("/api", api_app)

app.mount("/", StaticFiles(directory="instagram-template", html=True), name="instagram-template") 

@api_app.get("/test")
async def say_hello():
    return {"message": "Hello World"}

@api_app.post("/login")
async def say_hello(body = Body(default={"sessionId":"1234"})):
    user = fetchuserdata.liveConnection()
    return {"logged in": await user.login(body["sessionId"])}

uvicorn.run(app, host="0.0.0.0", port=8000)
