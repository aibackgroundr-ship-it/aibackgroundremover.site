# AI Background Remover SaaS - Backend Setup Guide

This project consists of a Node.js (Express) backend and a Python AI service using the `rembg` library (based on U-2-Net).

## Prerequisites
- Node.js (v16+)
- Python (v3.8+)
- MongoDB (Running locally or a URI)

## 1. Python AI Service Setup
The Python script `process.py` uses the `rembg` library to handle background removal locally.

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: On the first run, `rembg` will download the U-2-Net model (~170MB) automatically to your home directory.*

## 2. Node.js Backend Setup
1. Navigate to the server directory:
   ```bash
   cd server
   ```
2. Install Node dependencies:
   ```bash
   npm install
   ```
3. Configure environment variables in `server/.env`:
   - `PORT`: Port for the server (default: 5000)
   - `MONGODB_URI`: Your MongoDB connection string
   - `JWT_SECRET`: Secret key for JWT authentication
   - `PYTHON_PATH`: Path to your python executable (e.g., `python`, `python3`, or `C:\Path\To\python.exe`)
   - `FREE_LIMIT`: Daily free image limit (default: 5)

## 3. Running the Server
In the `server` directory, run:
```bash
npm start
```
Or for development (with nodemon):
```bash
npm run dev
```

## 4. API Documentation

### Authentication
- `POST /api/auth/signup`: Create a new account
  - Body: `{ "email": "user@example.com", "password": "yourpassword" }`
- `POST /api/auth/login`: Login to account
  - Body: `{ "email": "user@example.com", "password": "yourpassword" }`
- `GET /api/auth/profile`: Get user profile (Requires Bearer Token)

### Image Processing
- `POST /api/images/remove-bg`: Upload and process image (Requires Bearer Token)
  - Body: `multipart/form-data` with field `image`
- `GET /api/images/history`: Get user's image history (Requires Bearer Token)
- `DELETE /api/images/:id`: Delete a processed image (Requires Bearer Token)

## Folder Structure
- `/server`: Node.js Express source code
  - `/controllers`: Request logic
  - `/models`: MongoDB schemas
  - `/routes`: API endpoints
  - `/middleware`: Auth and security middleware
  - `/uploads`: Original uploaded images
  - `/outputs`: Processed transparent PNGs
- `/python-ai`: AI processing script
  - `process.py`: Local U-2-Net processing script
- `requirements.txt`: Python dependencies
