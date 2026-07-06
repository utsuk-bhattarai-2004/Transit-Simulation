#!/usr/bin/python
# -*- coding: utf-8 -*-
from datetime import datetime

class Notification:
    def __init__(self):
        self.notificationId = None
        self.dateTime = None
        self.message = None

    def sendNotification(self, text_message):
        self.dateTime = datetime.now().strftime("%I:%M %p")
        self.message = text_message
        return f"[{self.dateTime}] Info: {self.message}"