import smtplib

print("===== PYTHON EMAIL SENDER =====")
print("enter recievers gmail id:")
receiver_email = input()
subject = input("Enter subject: ")
body = input("Enter your message: ")
sender_email = "rishavchndra04@gmail.com"
password = "ehtrfuwldyqkliox"
message = f"Subject: {subject}\n\n{body}"
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, message)
    server.quit()
except Exception as e:
    print("\nEmail sent successfully!")

    server.quit()

except Exception as e:
    print("\nError occurred:")
    print(e)