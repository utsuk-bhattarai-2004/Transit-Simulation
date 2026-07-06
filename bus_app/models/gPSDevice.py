#!/usr/bin/python
# -*- coding: utf-8 -*-

class GPSDevice:
    def __init__(self):
        self.deviceId: int = None

    def sendLocation(self, location_name):
        return f"Device #{self.deviceId} broadcasting coordinates from: {location_name}"