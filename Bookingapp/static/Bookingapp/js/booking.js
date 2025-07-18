document.addEventListener('DOMContentLoaded', function() {
    // Get all book buttons
    const bookButtons = document.querySelectorAll('.book-btn');
    const bookingForm = document.getElementById('booking-form');
    const cancelButton = document.getElementById('cancel-booking');
    
    // Set today as minimum date for check-in
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('check-in').min = today;
    
    // Set check-in date as minimum for check-out
    document.getElementById('check-in').addEventListener('change', function() {
        document.getElementById('check-out').min = this.value;
    });
    
    // Add click event to each book button
    bookButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            
            // Get room details from data attributes
            const roomId = this.getAttribute('data-room-id');
            const roomType = this.getAttribute('data-room-type');
            const roomPrice = this.getAttribute('data-room-price');
            
            // Set room ID in hidden field
            document.getElementById('room-id').value = roomId;
            
            // Show booking form
            bookingForm.style.display = 'block';
            
            // Scroll to booking form
            bookingForm.scrollIntoView({ behavior: 'smooth' });
        });
    });
    
    // Cancel booking button
    if (cancelButton) {
        cancelButton.addEventListener('click', function() {
            bookingForm.style.display = 'none';
        });
    }
});