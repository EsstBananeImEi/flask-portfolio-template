#!/bin/sh
set -e

echo "Synchronisiere Datenbank aus JSON..."
python init_db.py

echo "Starte Anwendung..."
exec gunicorn --bind 0.0.0.0:5000 --workers 2 --timeout 60 run:app
