# AI Resume Suggester (Flask + MongoDB)

AI Resume Suggester is a backend-focused web application that generates resume bullet-point suggestions based on a user’s target role and skills. It is built with Python (Flask), MongoDB, and JWT authentication, and is designed to be easily connected to any frontend (React, plain HTML, etc.). [web:69][web:71]

## Features

- User registration and login with JWT-based authentication.
- Secure password hashing using Flask-Bcrypt.
- REST API endpoints for creating and listing resume suggestion profiles.
- Simple rule-based engine to generate resume bullet points from role + skills (can be replaced by an AI API).
- MongoDB persistence for users and resume suggestion documents. [web:52][web:53][web:65][web:69]

## Tech Stack

- Backend: Python, Flask, Flask-JWT-Extended, Flask-Bcrypt
- Database: MongoDB (via PyMongo)
- Other: python-dotenv for environment variables [web:52][web:53][web:65]

## Project Structure

