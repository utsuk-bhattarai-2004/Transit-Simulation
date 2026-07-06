#!/usr/bin/python
# -*- coding: utf-8 -*-

class Schedule:
    def __init__(self, schedule_id: int, bus_id: int, route_name: str, departure_time: str, status: str = "On Time"):
        self.scheduleId = schedule_id
        self.busId = bus_id
        self.routeName = route_name
        self.departureTime = departure_time
        self.status = status  # e.g., "On Time", "Delayed", "Active"

    def updateStatus(self, new_status: str):
        self.status = new_status
        return f"Schedule #{self.scheduleId} updated to: {self.status}"

    def getScheduleDetails(self):
        return f"Bus #{self.busId} on {self.routeName} departs at {self.departureTime} ({self.status})"