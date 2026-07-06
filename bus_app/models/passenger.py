#!/usr/bin/python
# -*- coding: utf-8 -*-
from models.user import User
from models.ticket import Ticket
from datetime import date

class Passenger(User):
    def __init__(self):
        super().__init__()

    def viewBusLocation(self, bus_location):
        return f"The bus is currently at: {bus_location}"

    def bookTicket(self, route_info):
        # Instantiate a real Ticket object
        my_ticket = Ticket()
        my_ticket.ticketId = 101
        my_ticket.travelDate = date.today().strftime("%Y-%m-%d")
        my_ticket.seatNumber = 14
        
        # Invoke the Ticket's internal book method
        ticket_status = my_ticket.book()
        return f"{ticket_status} for route: {route_info} (Seat: {my_ticket.seatNumber}, Date: {my_ticket.travelDate})"

    def cancelTicket(self):
        # Instantiate a real Ticket object to handle cancellation
        my_ticket = Ticket()
        return my_ticket.cancel()