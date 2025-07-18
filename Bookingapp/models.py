from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

class Room(models.Model):
    ROOM_TYPES = [
        ('standard', 'Standard Room'),
        ('deluxe', 'Deluxe Room'),
        ('suite', 'Executive Suite'),
        ('villa', 'Private Villa'),
    ]
    
    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    max_guests = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    description = models.TextField()
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.get_room_type_display()} - {self.room_number}"

class Guest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    number_of_guests = models.IntegerField(validators=[MinValueValidator(1)])
    booking_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.guest.name} - {self.room.room_number} ({self.check_in_date} to {self.check_out_date})"
    
    def save(self, *args, **kwargs):
        # Calculate total price if not set
        if not self.total_price:
            # Calculate number of nights
            nights = (self.check_out_date - self.check_in_date).days
            # Set total price
            self.total_price = self.room.price_per_night * nights
        super().save(*args, **kwargs)
    
    def clean(self):
        # Ensure check-out date is after check-in date
        if self.check_out_date <= self.check_in_date:
            from django.core.exceptions import ValidationError
            raise ValidationError("Check-out date must be after check-in date")
