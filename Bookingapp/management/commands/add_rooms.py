from django.core.management.base import BaseCommand
from Bookingapp.models import Room
import random

class Command(BaseCommand):
    help = 'Adds more rooms to the database'

    def handle(self, *args, **options):
        room_types = ['standard', 'deluxe', 'suite', 'villa']
        
        # Standard room descriptions
        standard_descriptions = [
            "Cozy standard room with a comfortable queen bed and modern amenities.",
            "Bright standard room with city views and a work desk.",
            "Comfortable standard room with twin beds and a small seating area."
        ]
        
        # Deluxe room descriptions
        deluxe_descriptions = [
            "Spacious deluxe room with a king bed and panoramic views.",
            "Elegant deluxe room with premium furnishings and a mini bar.",
            "Modern deluxe room with a queen bed and luxury bathroom."
        ]
        
        # Suite descriptions
        suite_descriptions = [
            "Luxurious suite with separate living area and bedroom.",
            "Executive suite with dining area and premium amenities.",
            "Spacious suite with king bed and stunning views."
        ]
        
        # Villa descriptions
        villa_descriptions = [
            "Private villa with pool and garden access.",
            "Exclusive beachfront villa with full kitchen and living room.",
            "Luxury villa with multiple bedrooms and private terrace."
        ]
        
        # Get existing room numbers to avoid duplicates
        existing_rooms = set(Room.objects.values_list('room_number', flat=True))
        
        # Create new rooms
        new_rooms = []
        
        # Standard rooms (100-199)
        for i in range(100, 120):
            room_num = f"S{i}"
            if room_num not in existing_rooms:
                new_rooms.append(Room(
                    room_number=room_num,
                    room_type='standard',
                    price_per_night=random.randint(2000, 3000),
                    max_guests=random.randint(1, 2),
                    description=random.choice(standard_descriptions),
                    is_available=True
                ))
        
        # Deluxe rooms (200-299)
        for i in range(200, 215):
            room_num = f"D{i}"
            if room_num not in existing_rooms:
                new_rooms.append(Room(
                    room_number=room_num,
                    room_type='deluxe',
                    price_per_night=random.randint(4000, 6000),
                    max_guests=random.randint(2, 3),
                    description=random.choice(deluxe_descriptions),
                    is_available=True
                ))
        
        # Suites (300-399)
        for i in range(300, 310):
            room_num = f"E{i}"
            if room_num not in existing_rooms:
                new_rooms.append(Room(
                    room_number=room_num,
                    room_type='suite',
                    price_per_night=random.randint(8000, 12000),
                    max_guests=random.randint(2, 4),
                    description=random.choice(suite_descriptions),
                    is_available=True
                ))
        
        # Villas (400-499)
        for i in range(400, 405):
            room_num = f"V{i}"
            if room_num not in existing_rooms:
                new_rooms.append(Room(
                    room_number=room_num,
                    room_type='villa',
                    price_per_night=random.randint(15000, 25000),
                    max_guests=random.randint(4, 6),
                    description=random.choice(villa_descriptions),
                    is_available=True
                ))
        
        # Bulk create the rooms
        Room.objects.bulk_create(new_rooms)
        
        self.stdout.write(self.style.SUCCESS(f'Successfully added {len(new_rooms)} new rooms'))