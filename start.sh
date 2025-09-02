#!/bin/bash

#Return to base
cd ..

# Activate your virtual environment
source env/Scripts/activate

#Return to mysite
cd mysite

# Run database migrations
python manage.py migrate

# Collect static files (for production)
python manage.py collectstatic --noinput

# Start Django using Waitress
waitress-serve --listen="*:8000" mysite.wsgi:application
