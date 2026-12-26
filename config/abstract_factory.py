from abc import ABC,abstractmethod
from .model import *
from .notification import *
from .sender import *
from .template import *


class NotificationFactory(ABC):
    @abstractmethod
    def create_notification(self):
        pass 

    @abstractmethod
    def create_template(self):
        pass 

    @abstractmethod
    def create_sender(self):
        pass


class EmailNotificationFactory(NotificationFactory):
    def create_notification(self,recipient:str,template:NotificationTemplate):
        return EmailNotification(recipient=recipient, template=template,sender='') 
    
    def create_sender(self,notification:Notification):
        return EmailNotificationSender(notification)

    def create_template(self,message:str):
        return EmailNotificationTemplate(message)


class PushNotificationFactory(NotificationFactory):
    def create_notification(self,recipient:str,template:NotificationTemplate):
        return PushNotification(recipient, template)
    
    def create_sender(self,notification:Notification):
        return PushNotificationSender(notification)

    def create_template(self,message:str):
        return PushNotificationTemplate(message)
        
