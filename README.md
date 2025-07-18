# Sunshine Resort

A Django-based resort booking system that allows users to browse rooms, make bookings, and view booking confirmations.

## Features

- Browse different types of rooms (Standard, Deluxe, Executive Suite, Private Villa)
- Make room bookings with guest information
- View booking confirmations
- Admin interface for managing rooms, guests, and bookings

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/Sunshine.repo.git
   cd Sunshine.repo
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```
   python manage.py migrate
   ```

5. Create a superuser:
   ```
   python manage.py createsuperuser
   ```

6. Add sample rooms:
   ```
   python manage.py add_rooms
   ```

7. Run the development server:
   ```
   python manage.py runserver
   ```

8. Access the site at http://127.0.0.1:8000/

## Usage

- Visit the home page to see an overview of the resort
- Browse rooms on the index page
- Make bookings on the booking page
- Admin users can manage rooms, guests, and bookings at /admin/

## Technologies Used

- Django
- HTML/CSS
- JavaScript
- SQLite (database)