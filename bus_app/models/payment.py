#!/usr/bin/python
# -*- coding: utf-8 -*-

class Payment:
    def __init__(self):
        self.paymentId: int = None
        self.amount: float = None

    def processPayment(self, fare_amount):
        self.amount = fare_amount
        return f"Payment of ${self.amount:.2f} processed successfully via Gateway."