from abc import ABC, abstractmethod
#Abstract Product
class Message(ABC):
    @abstractmethod
    def set_content(self, to, body):
        pass
    @abstractmethod
    def format_content(self):
        pass

class Sender(ABC):
    @abstractmethod
    def send(self, message:Message):
        pass
#Concrete Product
class EmailMessage(Message):
    def set_content(self, to, body):
        self.to = to
        self.body=body
    def format_content(self):
        return f"Email to {self.to}: Message {self.body}"


class EmailSender(Sender):
    def send(self, message: Message):
        print(f"Sending Email: {message.format_content()}")

#Concrete Product
class SMSMessage(Message):
    def set_content(self, to, body):
        self.to = to
        self.body=body
    def format_content(self):
        return f"SMS to {self.to}: Message {self.body}"

class SMSSender(Sender):
    def send(self, message: Message):
        print(f"Sending SMS: {message.format_content()}") 



class NotificationService(ABC):
    @abstractmethod
    def create_message(self):
        pass
    @abstractmethod
    def create_sender(self):
        pass

class EmailService(NotificationService):
    def create_message(self):
        return EmailMessage()
    def create_sender(self):
        return EmailSender()

class SMSService(NotificationService):
    def create_message(self):
        return SMSMessage()
    def create_sender(self):
        return SMSSender()

class NotificationClient:
    def __init__(self, factory:NotificationService):
        self.factory = factory
    def notify(self, to, body):
        message = self.factory.create_message()
        message.set_content(to, body)
        sender = self.factory.create_sender()
        sender.send(message)

if __name__=='__main__':
    print("-----Email Message------")
    email_service = NotificationClient(EmailService())
    email_service.notify("adi@mail.com", "Hello Adi")

    print("-----SMS Message------")
    SMS_service = NotificationClient(SMSService())
    SMS_service.notify("98192839", "Hello Adi bro")
        

