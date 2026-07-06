#!/usr/bin/python
# -*- coding: utf-8 -*-

class Route:
    def __init__(self):
        self.routeId = None
        self.source = None
        self.destination = None

    def calculateFare(self):
        # Let's simulate a standard base fare plus distance charge
        base_fare = 5.00
        distance_charge = 3.50
        total_fare = base_fare + distance_charge
        return f"{total_fare:.2f}"