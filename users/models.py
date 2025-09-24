from django.db import models


class User(models.Model):
    firstname=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    username=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    password=models.CharField(max_length=20)
    def __str__(self):
        return self.firstname + ' ' +self.lastname

class Ride(models.Model):
    driver_name = models.CharField(max_length=100)
    vehicle = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=20)
    time = models.TimeField()
    date = models.DateField()
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    available_seats = models.IntegerField()
    fare = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.driver_name} | {self.origin} to {self.destination} at {self.time}"
