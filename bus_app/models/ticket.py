#!/usr/bin/python
# -*- coding: utf-8 -*-
from datetime import date

class Ticket:
    def __init__(self):
        self.ticketId: int = None
        self.travelDate: date = None
        self.seatNumber: int = None

    def book(self):
        return "Ticket booked successfully"

    def cancel(self):
        return "Ticket has been cancelled."