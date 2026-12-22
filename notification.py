from twilio.rest import Client

TWILIO_SID = 'your_twilio_sid'
TWILIO_AUTH_TOKEN = 'your_twilio_auth_token'
TWILIO_VIRTUAL_NUMBER = 'your_twilio_virtual_number'
TWILIO_VERIFIED_NUMBER = 'your_verified_phone_number'

class NotificationManager:
    def __init__(self):
        self.client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

    def send_sms(self, message):
        try:
            message = self.client.messages.create(
                body=message,
                from_=TWILIO_VIRTUAL_NUMBER,
                to=TWILIO_VERIFIED_NUMBER
            )
            print("Notification sent successfully!")
        except Exception as e:
            print(f"Failed to send notification: {e}")
