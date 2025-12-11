import random
from django.db import models
from django.contrib.auth.hashers import make_password

def generate_account_number():
    while True:
        number = random.randint(1000000000, 9999999999)
        if not Account.objects.filter(account_no=number).exists():
            return number

class Account(models.Model):
    name = models.CharField(max_length=100)
    account_no = models.BigIntegerField(unique=True, default=generate_account_number)
    password = models.CharField(max_length=128)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    address = models.CharField(max_length=200)
    mobile = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} ({self.account_no})"

