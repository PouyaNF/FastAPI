from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

# Background job function
def send_email(email: str, subject: str, body: str):
    # simulate sending email
    print(f"Sending email to {email} with subject '{subject}'")
    # In real apps: use SMTP or email service provider

@app.post("/signup")
def signup(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(
        send_email, email, "Welcome!", "Thanks for signing up."
    )
    return {"message": "Signup successful, confirmation email will be sent."}

# Example request: POST /signup?email=test@example.com
#
# Example response to client:
# {"message": "Signup successful, confirmation email will be sent."}
#
# Example server console output (runs in background):
# Sending email to test@example.com with subject 'Welcome!'
