from abc import ABC, abstractmethod
from providers.SMSProvider import *
from providers.EmailProvider import *

class ProviderFactory:
    PROVIDER_REGISTRY = {
        "email": {
            "sendgrid": SendGridProvider,
            "ses": SESProvider
        },
        "sms": {
            "twilio": TwilioProvider
        }
    }
    @classmethod
    def _get_channel(cls, channel):
        if channel in cls.PROVIDER_REGISTRY:
            return cls.PROVIDER_REGISTRY[channel]
        else:
            raise ValueError("Channel not available")
    @staticmethod
    def _get_provider_obj( channel_obj, provider_name):
        if provider_name in channel_obj:
            return channel_obj[provider_name]
        else:
            raise ValueError("Provider not available")
    @classmethod
    def get_provider(cls, channel:str, provider_name:str):
       
        channel_obj = cls._get_channel(channel)
        provider = cls._get_provider_obj(channel_obj, provider_name)
        return provider()
            
        
