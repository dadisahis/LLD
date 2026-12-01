from factories.provider_factory import *
from channels.NotificationChannel import *
from NotificationService import NotificationService
from models.notification import *

email_provider = ProviderFactory.get_provider(
    "email", "sendgrid"
)

sms_provider = ProviderFactory.get_provider(
    "sms", "twilio"
)

channels = {
    "email": EmailChannel(email_provider),
    "sms": SMSChannel(sms_provider)
}

service = NotificationService(channels)
email_ntf = EmailNotification('adi@mail.com','Test Email','Hello this is a test email')
service.send('email', email_ntf)

sms_ntf = SMSNotification('992213123', 'Hello this is a test Messsage')
service.send('sms', sms_ntf)