#!/usr/bin/python
# -*- coding: utf-8 -*-

class Driver:
    def __init__(self):
        self.driverId = None
        self.status = "Active"

    def shareLocation(self):
        return "Driver GPS is active and broadcasting."

    def sendEmergencyAlert(self):
        return "🚨 EMERGENCY ALERT: Driver triggered panic button!"