from abc import ABC, abstractmethod
from providers.EmailProvider import EmailProvider
from providers.SMSProvider import SMSProvider
class NotificationChannel(ABC):
    @abstractmethod
    def send(self, notification):
        pass


class EmailChannel(NotificationChannel):
    def __init__(self, provider:EmailProvider):
        self.provider = provider
    def send(self, notification):
        self.provider.send(notification)

class SMSChannel(NotificationChannel):
    def __init__(self, provider:SMSProvider):
        self.provider = provider
    def send(self, notification):
        self.provider.send(notification)