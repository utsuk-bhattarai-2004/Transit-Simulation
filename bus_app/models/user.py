#!/usr/bin/python
# -*- coding: utf-8 -*-

class User:
    def __init__(self):
        self.userId = None
        self.name = None
        self.email = None

    def register(self, user_id, name, email):
        self.userId = user_id
        self.name = name
        self.email = email
        return f"User {self.name} registered successfully."

    def login(self, email):
        if self.email == email:
            return True
        return False