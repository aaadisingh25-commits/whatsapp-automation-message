from twilio.rest import Client
from datetime import datetime
import time

account_sid = 'your_account_sid_here' 
auth_token = 'your_auth_token_here'
# Replace with your Twilio WhatsApp-enabled number (include 'whatsapp:' prefix)
from_number = 'whatsapp:+your_twilio_whatsapp_number_here'

client = Client(account_sid, auth_token)

def send_whatsapp(to_number, message_body):
    try:
        message = client.messages.create(
            from_=from_number,
            body=message_body,
            to=f'whatsapp:{to_number}'
        )
        print(f"Message sent, sid: {message.sid}")
    except Exception as e:
        print(f"Failed to send message to {to_number}: {e}")


def main():
    name = input("Enter the recipient name: ").strip()
    to_number = input("Enter the recipient WhatsApp number (with country code, e.g. +1234567890): ").strip()
    message_body = input(f"Enter the message to send to {name}: ").strip()

    date_str = input("Enter the date (YYYY-MM-DD): ").strip()
    time_str = input("Enter the time (HH:MM in 24-hour format): ").strip()

    try:
        scheduled_datetime = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
    except ValueError as e:
        print(f"Invalid date/time format: {e}")
        return

    current_datetime = datetime.now()
    time_difference = scheduled_datetime - current_datetime
    delay_seconds = time_difference.total_seconds()

    if delay_seconds <= 0:
        print("Scheduled time is in the past. Please enter a future time.")
        return
    else:
        print(f"Message will be sent to {name} at {scheduled_datetime} (in {int(delay_seconds)} seconds)")

    try:
        time.sleep(delay_seconds)
    except KeyboardInterrupt:
        print("Send cancelled by user.")
        return

    send_whatsapp(to_number, message_body)


if __name__ == "__main__":
    main()