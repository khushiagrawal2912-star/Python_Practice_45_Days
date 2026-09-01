#Notification System
#Create an abstract class:
from abc import ABC , abstractmethod
class Notification(ABC):
    @abstractmethod
    def send(self):
        pass
class Email(Notification):
    def send(self):
        print("Email notification sent")

class SMS(Notification):
    def send(self):
        print("SMS notification sent")

class WhatsAPP(Notification):
    def send(self):
        print("WhatsAPP notification sent")
notifications = [Email(),SMS(),WhatsAPP()]
for notification in notifications:
    notification.send()
