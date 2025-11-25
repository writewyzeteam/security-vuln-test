# User Management API

A Flask-based REST API for user management operations.

## Features
- User lookup by username
- Server health monitoring via ping
- Configuration loading
- File download capability
- Password hashing
- Admin user management
- Debug information endpoint

## Setup
```bash
pip install -r requirements.txt
python app.py
```

## Endpoints
- GET /user/<username> - Retrieve user information
- GET /ping?host=<hostname> - Ping a server
- POST /load_config - Load configuration
- GET /download?file=<filename> - Download files
- GET /hash_password?password=<password> - Hash a password
- GET /admin/delete_user/<user_id> - Delete a user (admin only)
- GET /debug - System debug information
