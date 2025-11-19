from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import random

app = FastAPI()
templates = Jinja2Templates(directory="templates")

SENDGRID_API_KEY = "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"
FROM_EMAIL = "muthireddymonika@gmail.com"

OTP = None
USER_EMAIL = None


def send_email(to_email, otp):
    message = Mail(
        from_email=FROM_EMAIL,
        to_emails=to_email,
        subject="Your Verification Code",
        html_content=f"<h2>Your OTP is: <strong>{otp}</strong></h2>",
    )
    sg = SendGridAPIClient(SENDGRID_API_KEY)
    sg.send(message)


@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/send_otp")
async def send_otp(request: Request, email: str = Form(...)):
    global OTP, USER_EMAIL
    USER_EMAIL = email
    OTP = random.randint(100000, 999999)

    send_email(email, OTP)

    return templates.TemplateResponse("verify.html", {"request": request})


@app.post("/verify_otp")
async def verify(request: Request, otp: int = Form(...)):
    if otp == OTP:
        return templates.TemplateResponse("page1.html", {"request": request})
    else:
        return HTMLResponse("<h1>Invalid OTP</h1>")


@app.get("/page1", response_class=HTMLResponse)
async def p1(request: Request):
    return templates.TemplateResponse("page1.html", {"request": request})

@app.get("/page2", response_class=HTMLResponse)
async def p2(request: Request):
    return templates.TemplateResponse("page2.html", {"request": request})

@app.get("/page3", response_class=HTMLResponse)
async def p3(request: Request):
    return templates.TemplateResponse("page3.html", {"request": request})