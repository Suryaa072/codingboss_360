import smtplib
from email.mime.text import MIMEText

# Email credentials
smtp_server = "smtp.zoho.com"
port = 587  # TLS
sender_email = "teamlead@thiran360ai.com"
app_password = "UAYJKMDJIGUD57D7"  # New Zoho app password
receiver_email = "manikvasu2000@gmail.com"

# Email content
msg = MIMEText("This is a test email sent from Zoho using SMTP and Python.")
msg["Subject"] = "Test Email from Zoho"
msg["From"] = sender_email
msg["To"] = receiver_email

try:
    server = smtplib.SMTP(smtp_server, port)
    server.ehlo()
    server.starttls()
    server.login(sender_email, app_password)
    server.sendmail(sender_email, receiver_email, msg.as_string())
    server.quit()
    print("✅ Email sent successfully.")
except Exception as e:
    print(f"❌ Failed to send email: {e}")
