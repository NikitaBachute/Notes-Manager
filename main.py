from fastapi import FastAPI
from src.notes_manager.routes.user import router as user_router
from src.notes_manager.routes.post import router as post_router
from src.notes_manager.routes.tag import router as tag_router
import time
from fastapi import Request

app=FastAPI()

app.include_router(user_router)
app.include_router(post_router)
app.include_router(tag_router)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    star_time=time.perf_counter()
    response=await call_next(request)
    process_time=time.perf_counter()-star_time
    response.headers["X_Process_Time"]=str(process_time)
    return response