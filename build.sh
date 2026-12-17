#!/usr/bin/env bash
# Build step for the host. Runs on Linux.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput
python manage.py seed_data
