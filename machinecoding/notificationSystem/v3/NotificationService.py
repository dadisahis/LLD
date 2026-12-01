from abc import ABC

class NotificationService:
    def __init__(self, channels):
        self.channels = channels
    def send(self,channel_nm, notification):
        if channel_nm in self.channels:
            channel = self.channels[channel_nm]
            channel.send(notification)
        else: raise ValueError("Channel not configured")        