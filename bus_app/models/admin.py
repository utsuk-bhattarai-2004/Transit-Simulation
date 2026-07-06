#!/usr/bin/python
# -*- coding: utf-8 -*-
from models.user import User

class Admin(User):
    def __init__(self):
        super().__init__()
        self.adminId: int = None

    def manageRoutes(self, route_name):
        return f"Admin #{self.adminId} updated route: {route_name}"

    def manageDrivers(self, driver_id):
        return f"Admin #{self.adminId} checked status for Driver #{driver_id}"