from fastapi import FastAPI, Request, Form, Depends
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uuid
from database import db
from ai_service import improve_resume_text

app = FastAPI()

# Static va Templates papkalarini sozlash
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.post("/generate", response_class=HTMLResponse)
async def generate_cv(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    skills: str = Form(""),
    experience: str = Form("")
):
    # 1. AI orqali tajribani yaxshilash
    improved_exp = improve_resume_text(experience)

    # 2. Ma'lumotlarni tayyorlash
    cv_id = str(uuid.uuid4())
    cv_data = {
        "id": cv_id,
        "full_name": full_name,
        "email": email,
        "skills": [s.strip() for s in skills.split(",") if s.strip()],
        "experience": improved_exp,
    }

    # 3. Redis-ga saqlash
    db.save_cv(cv_id, cv_data)

    # 4. Render qilish
    return templates.TemplateResponse(
        request=request, 
        name="cv_template.html", 
        context={"cv": cv_data}
    )