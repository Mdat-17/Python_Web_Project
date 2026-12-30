from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.database import Base, engine
from app.models import item_model
from app.routers import item_router

Base.metadata.create_all(bind=engine) #Tạo các bảng trong database dựa trên những Model đã khai báo bằng SQLAlchemy.

app = FastAPI() #Tạo ứng dụng FastAPI chính.
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

app.include_router(item_router.router)


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Python Docker Project"},
    )
