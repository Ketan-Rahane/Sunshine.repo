from django.core.management.base import BaseCommand
from Bookingapp.models import Room

class Command(BaseCommand):
    help = 'Creates initial room data for Sunshine Resort'

    def handle(self, *args, **kwargs):
        # Delete all existing rooms
        Room.objects.all().delete()
        
        # Create standard rooms
        for i in range(1, 6):
            Room.objects.create(
                room_number=f'S{i:02d}',
                room_type='standard',
                price_per_night=1000,
                max_guests=2,
                description='Comfortable room with all basic amenities, perfect for solo travelers or couples.',
                is_available=True
            )
        
        # Create deluxe rooms
        for i in range(1, 4):
            Room.objects.create(
                room_number=f'D{i:02d}',
                room_type='deluxe',
                price_per_night=2000,
                max_guests=3,
                description='Spacious room with premium amenities and a beautiful view of the resort grounds.',
                is_available=True
            )
        
        # Create executive suites
        for i in range(1, 3):
            Room.objects.create(
                room_number=f'E{i:02d}',
                room_type='suite',
                price_per_night=3000,
                max_guests=4,
                description='Luxury suite with separate living area, premium furnishings, and exclusive access to the executive lounge.',
                is_available=True
            )
        
        # Create private villa
        Room.objects.create(
            room_number='V01',
            room_type='villa',
            price_per_night=5000,
            max_guests=6,
            description='Exclusive villa with private pool, full kitchen, and luxury amenities for the ultimate resort experience.',
            is_available=True
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully created initial room data'))