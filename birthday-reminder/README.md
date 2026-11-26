# Birthday Reminder

A simple birthday management application that allows users to save birthdays, upload photographs, add optional birthday messages, manage records and export recurring birthday events to their phone calendars.

## Technology Stack

- Frontend: HTML, CSS and JavaScript
- Backend: Python Flask
- Database: SQLite
- File Storage: Local file storage
- Calendar Integration: ICS
- Testing: Pytest

## Installation

Create a virtual environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Run Application

python3 app.py

Open:

http://127.0.0.1:5000

## Run Tests

python3 -m pip install pytest

python3 -m pytest

## Calendar Integration

Users can export saved birthdays as an ICS calendar file.

The file contains recurring yearly birthday events and calendar alarms.

Users can import the file into a supported phone calendar application.

Calendar updates are not automatically synchronised in this version.

## Project Limitations

This version is designed for local development and a single local data store.

Before public deployment, the application requires user authentication, user-specific data permissions, stronger photograph validation, HTTPS, backups and production configuration.