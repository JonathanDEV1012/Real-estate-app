#!/bin/sh

echo "Running Database Migrations"
python manage.py makemigrations
python manage.py migrate

# echo "Running seamless commands"
# python manage.py init_admin_command

exec "$@"