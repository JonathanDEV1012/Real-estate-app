#!/bin/sh

echo "Running Seamless App Migrations"
python3 manage.py makemigrations seamless
python3 manage.py migrate seamless

echo "Running other Migrations"
python3 manage.py makemigrations
python3 manage.py migrate

# echo "Running seamless commands"
python manage.py init_admin_command

exec "$@"