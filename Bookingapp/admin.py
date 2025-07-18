from django.contrib import admin
from .models import Room, Guest, Booking

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'price_per_night', 'max_guests', 'is_available')
    list_filter = ('room_type', 'is_available')
    search_fields = ('room_number', 'description')
    actions = ['make_available']
    
    def make_available(self, request, queryset):
        updated = queryset.update(is_available=True)
        self.message_user(request, f'{updated} rooms marked as available.')
    make_available.short_description = "Mark selected rooms as available"

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')
    search_fields = ('name', 'email', 'phone')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('guest', 'room', 'check_in_date', 'check_out_date', 'status', 'total_price')
    list_filter = ('status', 'check_in_date')
    search_fields = ('guest__name', 'room__room_number', 'special_requests')
    date_hierarchy = 'booking_date'
