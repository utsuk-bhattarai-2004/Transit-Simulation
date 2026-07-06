#!/usr/bin/python
# -*- coding: utf-8 -*-

class Bus:
    def __init__(self, bus_id=None, driver_name=None, location_name=None, lat=0.0, lng=0.0):
        self.busId = bus_id
        self.driverName = driver_name
        self.currentLocation = location_name
        self.lat = lat
        self.lng = lng

    def updateLocation(self, location_name, lat, lng):
        self.currentLocation = location_name
        self.lat = lat
        self.lng = lng