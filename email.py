import smtplib
import os  # Added to read environment variables
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv # Run 'pip install python-dotenv' in Termux

# Load the variables from the .env file
load_dotenv()

# --- CONFIGURATION ---
sender_email = "ranjha5213@gmail.com"
receiver_email = "ranjha5213@hotmail.com"

# Fetch the password safely from your hidden .env file
app_password = os.getenv("EMAIL_PASS")

# --- CREATE THE MESSAGE ---
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = "Hello from Termux!"

body = "This email was sent using Python's smtplib, secured with environment variables."
message.attach(MIMEText(body, "plain"))

# --- SEND THE EMAIL ---
try:
    if not app_password:
        raise ValueError("Could not find EMAIL_PASS in .env file!")

    print("Connecting to Gmail server...")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    
    print("Logging in...")
    server.login(sender_email, app_password)
    
    print("Sending email...")
    server.sendmail(sender_email, receiver_email, message.as_string())
    
    print("✅ Success! Email sent.")
except Exception as e:
    print(f"❌ Error: {e}")
finally:
    # Use a try-except here in case server connection failed before quit
    try:
        server.quit()
    except:
        pass

