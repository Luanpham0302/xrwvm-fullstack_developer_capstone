from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator


class CarMake(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class CarModel(models.Model):
    CAR_TYPES = [
        ("sedan", "Sedan"),
        ("suv", "SUV"),
        ("wagon", "Wagon"),
        ("coupe", "Coupe"),
        ("hatchback", "Hatchback"),
        ("truck", "Truck"),
    ]

    car_make = models.ForeignKey(
        CarMake, on_delete=models.CASCADE
    )

    name = models.CharField(max_length=100)
    type = models.CharField(
        max_length=20, choices=CAR_TYPES
    )

    year = models.IntegerField(
        validators=[
            MinValueValidator(2015),
            MaxValueValidator(2023)
        ]
    )

    def __str__(self):
        return self.name
