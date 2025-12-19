from django.db import models

from django.db import models

class Room(models.Model):
    ROOM_TYPES = (
        ('single','Single'),
        ('double','Double'),
        ('deluxe','Deluxe'),
        ('suite','Suite'),
    )
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    capacity = models.PositiveIntegerField(default=2)
    image = models.ImageField(upload_to='rooms/', null=True, blank=True)

    def __str__(self):
        return self.title

class Booking(models.Model):
    room = models.ForeignKey(Room, 
                             on_delete=models.CASCADE,
                               null=True,
                               blank=True
                               )
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.room} ({self.check_in})"

class Testimonial(models.Model):
    name = models.CharField(max_length=80)
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.rating})"

# Create your models here.
from django.db import models

class Room(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price_per_night = models.IntegerField()
    image = models.ImageField(upload_to='rooms/', blank=True, null=True)

    def __str__(self):
        return self.title


class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
