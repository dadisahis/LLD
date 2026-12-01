from abc import ABC, abstractmethod
from models.notification import SMSNotification
class SMSProvider(ABC):
    @abstractmethod
    def send(self, notification: SMSNotification):
        pass

class TwilioProvider(SMSProvider):
    def send(self, notification: SMSNotification):
        print("Sending SMS using Twilio")
        print(notification.phone_number)
        print(notification.message)

