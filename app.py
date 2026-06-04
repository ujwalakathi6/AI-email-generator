import streamlit as st
from openai import OpenAI
import smtplib
from email.mime.text import MIMEText

# -------------------------
# GROQ CLIENT
# -------------------------

client = OpenAI(
    api_key="YOUR_GROQ_API_KEY",
    base_url="https://api.groq.com/openai/v1"
)

# -------------------------
# EMAIL FUNCTION
# -------------------------

def send_email(receiver_email, email_content):

    sender_email = "YOUR_EMAIL"
    sender_password = "YOUR_APP_PASSWORD"

    msg = MIMEText(email_content)

    msg["Subject"] = "AI Generated Email"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(sender_email, sender_password)

    server.send_message(msg)

    server.quit()

# -------------------------
# STREAMLIT UI
# -------------------------

st.title("AI Email Generator")

purpose = st.text_input("Enter Email Purpose")

tone = st.selectbox(
    "Select Tone",
    ["Formal", "Friendly", "Professional"]
)

recipient = st.text_input("Recipient")

recipient_email = st.text_input("Recipient Email")

# -------------------------
# GENERATE EMAIL
# -------------------------

if st.button("Generate Email"):

    prompt = f"""
    Write a {tone} email to a {recipient}
    about {purpose}.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    email = response.choices[0].message.content

    st.session_state["generated_email"] = email

# -------------------------
# DISPLAY GENERATED EMAIL
# -------------------------

if "generated_email" in st.session_state:

    st.subheader("Generated Email")

    st.write(st.session_state["generated_email"])

# -------------------------
# SEND EMAIL
# -------------------------

if "generated_email" in st.session_state:

    if st.button("Send Email"):

        send_email(
            recipient_email,
            st.session_state["generated_email"]
        )

        st.success("Email Sent Successfully!")