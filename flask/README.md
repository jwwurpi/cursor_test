# Flask Hello World App

A basic Flask web application that displays "Hello, World!" and allows personalized greetings.

## Features

- Main route (`/`) displays "Hello, World!"
- Dynamic route (`/hello/<name>`) displays personalized greetings
- Debug mode enabled for development

## Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Run the Flask app:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   - `http://localhost:5000` for the main page
   - `http://localhost:5000/hello/YourName` for a personalized greeting

## Routes

- `/` - Displays "Hello, World!"
- `/hello/<name>` - Displays "Hello, {name}!" where {name} is replaced with the provided name

## Development

The app runs in debug mode by default, which means:
- Code changes will automatically reload the server
- Detailed error messages are displayed
- The server is accessible from other devices on the network (host='0.0.0.0')
