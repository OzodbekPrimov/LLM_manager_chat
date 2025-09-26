from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="Gym Manager LLM", version="1.0.0")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")


# Models
class ChatMessage(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str


GYM_DATA = {
    "services": [
        {"name": "Cardio", "price": "50,000/oy", "desc": "Yugurish, velosiped"},
        {"name": "Strength", "price": "70,000/oy", "desc": "Og'irlik ko'tarish"},
        {"name": "Group", "price": "40,000/oy", "desc": "Yoga, aerobika"},
        {"name": "Personal", "price": "100,000/seans", "desc": "Shaxsiy murabbiy"}
    ],
    "memberships": [
        {"type": "Basic", "price": "80,000/oy", "features": "Cardio + Strength"},
        {"type": "Premium", "price": "150,000/oy", "features": "Hammasi + Sauna"},
        {"type": "VIP", "price": "250,000/oy", "features": "Hammasi + Personal"}
    ],
    "schedule": {
        "Dushanba": "07:00 Cardio, 18:00 Yoga",
        "Seshanba": "08:00 Strength, 19:00 Aerobika",
        "Chorshanba": "07:00 Yoga, 18:00 Personal",
        "Payshanba": "08:00 Cardio, 19:00 Strength"
    },
    "contact": {
        "phone": "+998901234567",
        "address": "Toshkent, Chilonzor",
        "hours": "06:00-22:00"
    }
}


def gym_llm(message: str):
    msg = message.lower()

    if any(word in msg for word in ['salom', 'hello', 'assalom']):
        return """🏋️ Salom! FitGym AI menejeriga xush kelibsiz!

Men sizga yordam bera olaman:
• Xizmatlar va narxlar
• Abonement turlari  
• Mashg'ulot jadvali
• Bog'lanish ma'lumotlari

Nima haqida bilishni istaysiz?"""

    elif any(word in msg for word in ['xizmat', 'mashg\'ulot', 'nima']):
        result = "🏃 BIZNING XIZMATLAR:\n\n"
        for service in GYM_DATA["services"]:
            result += f"• {service['name']} - {service['price']}\n  {service['desc']}\n\n"
        return result + "Qaysi xizmat sizni qiziqtiradi?"

    elif any(word in msg for word in ['abonement', 'narx', 'to\'lov', 'pul']):
        result = "💰 ABONEMENT TURLARI:\n\n"
        for membership in GYM_DATA["memberships"]:
            result += f"• {membership['type']} - {membership['price']}\n  {membership['features']}\n\n"
        return result + "Qaysi abonement sizga mos?"

    elif any(word in msg for word in ['jadval', 'vaqt', 'soat']):
        result = "📅 HAFTALIK JADVAL:\n\n"
        for day, schedule in GYM_DATA["schedule"].items():
            result += f"{day}: {schedule}\n"
        return result + "\nBatafsil ma'lumot uchun qo'ng'iroq qiling!"

    elif any(word in msg for word in ['telefon', 'manzil', 'bog\'lan', 'contact']):
        contact = GYM_DATA["contact"]
        return f"""📞 BOG'LANISH:

Telefon: {contact['phone']}
Manzil: {contact['address']}
Ish vaqti: {contact['hours']}

Savollaringiz bo'lsa, qo'ng'iroq qiling!"""


    else:
        return """🤔 Kechirasiz, tushunmadim. Quyidagilar haqida so'rashingiz mumkin:

• "Xizmatlar" - mashg'ulot turlari
• "Abonement" - narxlar va paketlar
• "Jadval" - mashg'ulot vaqtlari
• "Telefon" - bog'lanish ma'lumotlari"""


# API Routes
@app.get("/")
async def home():
    return {"message": "Gym Manager LLM API", "status": "active"}


@app.post("/api/chat")
async def chat(message: ChatMessage):
    try:
        response = gym_llm(message.message)
        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/services")
async def get_services():
    return GYM_DATA["services"]


@app.get("/api/memberships")
async def get_memberships():
    return GYM_DATA["memberships"]


@app.get("/api/contact")
async def get_contact():
    return GYM_DATA["contact"]


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)