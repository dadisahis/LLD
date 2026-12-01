from dataclasses import dataclass

@dataclass
class EmailNotification:
    recipient: str
    subject: str
    message: str

@dataclass
class SMSNotification:
    phone_number: str
    message: str