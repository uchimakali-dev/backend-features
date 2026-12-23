from fastapi import FastAPI,HTTPException

from app.email.schema import EmailRequest,WelcomeEmailRequest
from app.email.service import send_email,send_html_email
from app.email.template import render_template

app = FastAPI()

@app.post("/send_email")
def send_email_endpoint(data:EmailRequest):

    result = send_email(data.recipient,data.subject,data.body)

    if not result:
        raise HTTPException(
            status_code=500,
            detail="failed to send email"
        )
    return {
        "message":"email submitted sucessfully"
    }

@app.post('/send-welcome_email')
def send_welcome_email(data:WelcomeEmailRequest):

    context = {
        "username":data.username,
        'application_name':"My Application",
        "dashboard_url":"https://leetcode.com/problemset/"
    }

    html_content = render_template("welcome.html",context)

    result = send_html_email(data.recipient,"Welcome to My Application",html_content)

    if not result:
        raise HTTPException(
            status_code=500,
            detail = "Email sending failed"
        )
    return{
        "message":'Welcome email submitted successfully'
    }




    


