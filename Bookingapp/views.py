from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Room, Guest, Booking
from django.utils import timezone

def home(request):
    return render(request, 'Bookingapp/home.html')

def index(request):
    # Get all available rooms grouped by type
    rooms = Room.objects.filter(is_available=True).order_by('room_type', 'price_per_night')
    
    # Group rooms by type
    room_types = {}
    for room in rooms:
        room_type = room.get_room_type_display()
        if room_type not in room_types:
            room_types[room_type] = {
                'type': room.room_type,
                'display_name': room_type,
                'price': room.price_per_night,
                'description': room.description,
                'max_guests': room.max_guests,
                'count': 1
            }
        else:
            room_types[room_type]['count'] += 1
    
    context = {
        'room_types': list(room_types.values())
    }
    
    return render(request, 'Bookingapp/index.html', context)

def booking(request):
    if request.method == 'POST':
        # Process the booking form
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        check_in = request.POST.get('check-in')
        check_out = request.POST.get('check-out')
        guests_count = int(request.POST.get('guests'))
        room_id = request.POST.get('room-id')
        special_requests = request.POST.get('special-requests', '')
        
        # Get the specific room by ID
        try:
            room = Room.objects.get(id=room_id, is_available=True)
        except Room.DoesNotExist:
            room = None
            
        if room:
            
            # Create or get the guest
            guest, created = Guest.objects.get_or_create(
                email=email,
                defaults={'name': name, 'phone': phone}
            )
            
            # Calculate number of nights and total price
            check_in_date = timezone.datetime.strptime(check_in, '%Y-%m-%d').date()
            check_out_date = timezone.datetime.strptime(check_out, '%Y-%m-%d').date()
            nights = (check_out_date - check_in_date).days
            total_price = room.price_per_night * nights
            
            # Create the booking
            booking = Booking.objects.create(
                room=room,
                guest=guest,
                check_in_date=check_in_date,
                check_out_date=check_out_date,
                number_of_guests=guests_count,
                special_requests=special_requests,
                total_price=total_price,
                status='confirmed'
            )
            
            # Mark the room as unavailable
            room.is_available = False
            room.save()
            
            # Redirect to the booking display page
            return redirect('display_booking', booking_id=booking.id)
        else:
            messages.error(request, 'Sorry, this room is no longer available. Please select another room.')
    
    # Get all rooms for the table
    rooms = Room.objects.all()
    
    # Get all room types for the form
    room_types = Room.objects.values('room_type').distinct()
    available_room_types = []
    
    for rt in room_types:
        room_type = rt['room_type']
        sample_room = Room.objects.filter(room_type=room_type).first()
        if sample_room:
            available_room_types.append({
                'type': room_type,
                'display_name': sample_room.get_room_type_display(),
                'price': sample_room.price_per_night,
                'description': sample_room.description,
                'max_guests': sample_room.max_guests
            })
    
    context = {
        'rooms': rooms,
        'room_types': available_room_types
    }
    
    return render(request, 'Bookingapp/booking.html', context)

def display_booking(request, booking_id):
    # Get the booking or return 404
    booking = get_object_or_404(Booking, id=booking_id)
    
    context = {
        'booking': booking,
        'nights': (booking.check_out_date - booking.check_in_date).days
    }
    
    return render(request, 'Bookingapp/display_booking.html', context)

def update_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        # Process the update form
        check_in = request.POST.get('check-in')
        check_out = request.POST.get('check-out')
        guests_count = int(request.POST.get('guests'))
        special_requests = request.POST.get('special-requests', '')
        
        # Update booking details
        check_in_date = timezone.datetime.strptime(check_in, '%Y-%m-%d').date()
        check_out_date = timezone.datetime.strptime(check_out, '%Y-%m-%d').date()
        nights = (check_out_date - check_in_date).days
        total_price = booking.room.price_per_night * nights
        
        booking.check_in_date = check_in_date
        booking.check_out_date = check_out_date
        booking.number_of_guests = guests_count
        booking.special_requests = special_requests
        booking.total_price = total_price
        booking.save()
        
        messages.success(request, 'Booking updated successfully!')
        return redirect('display_booking', booking_id=booking.id)
    
    context = {
        'booking': booking
    }
    
    return render(request, 'Bookingapp/update_booking.html', context)

def delete_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    
    if request.method == 'POST':
        # Make the room available again
        room = booking.room
        room.is_available = True
        room.save()
        
        # Delete the booking
        booking.delete()
        
        messages.success(request, 'Booking cancelled successfully!')
        return redirect('index')
    
    context = {
        'booking': booking
    }
    
    return render(request, 'Bookingapp/delete_booking.html', context)

def guests_list(request):
    # Only allow staff members to view this page
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this page.')
        return redirect('home')
        
    guests = Guest.objects.all().order_by('name')
    
    context = {
        'guests': guests
    }
    
    return render(request, 'Bookingapp/guests_list.html', context)