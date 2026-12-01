from abc import ABC, abstractmethod
from models.notification import EmailNotification
class EmailProvider(ABC):
    @abstractmethod
    def send(self, notification: EmailNotification):
        pass

class SendGridProvider(EmailProvider):
    def send(self, notification: EmailNotification):
        print("Sending Email using SendGrid")
        print(notification.recipient)
        print(notification.subject)
        print(notification.message)



class SESProvider(EmailProvider):
    def send(self, notification: EmailNotification):
        print("Sending Email using SES")
        print(notification.recipient)
        print(notification.subject)
        print(notification.message)
        