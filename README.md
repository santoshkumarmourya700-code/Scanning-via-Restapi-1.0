# Pentest Dashboard Project

This project consists of a FastAPI backend and a React frontend for a pentesting dashboard. The backend provides API endpoints for authentication, IP scanning, domain scanning, and reports, while the frontend offers a user interface to interact with these features.

## Prerequisites

- Python 3.7+
- Node.js and npm

## How to Run the Project

### 1. Set Up and Run the Backend (FastAPI)

The backend is built with FastAPI and uses SQLAlchemy for the database. It runs on `http://localhost:8000` by default.

- Open a terminal and navigate to the backend directory:
  ```
  cd backend
  ```
- Install the required Python dependencies:
  ```
  pip install -r requirements.txt
  ```
- Run the FastAPI server with auto-reload for development:
  ```
  uvicorn main:app --reload
  ```
- The API will be accessible at `http://localhost:8000`. You can view the interactive API documentation at `http://localhost:8000/docs`.

### 2. Set Up and Run the Frontend (React)

The frontend is a Create React App project. It runs on `http://localhost:3000` and is configured to communicate with the backend via CORS.

- Open a new terminal (keep the backend running) and navigate to the frontend directory:
  ```
  cd frontend/pentest-ui
  ```
- Install the required Node.js dependencies:
  ```
  npm install
  ```
- Start the development server:
  ```
  npm start
  ```
- The React app will open in your browser at `http://localhost:3000`. It will proxy API requests to the backend.

### Additional Notes

- Ensure both servers are running simultaneously for the full application to work.
- The backend includes routes for authentication, IP scanning, domain scanning, and reports (see `backend/routers/` for details).
- If you encounter any issues (e.g., port conflicts), check the console output for errors and adjust ports if needed (e.g., modify `uvicorn` command for backend or `package.json` proxy for frontend).
- For production, build the frontend with `npm run build` and serve it alongside the FastAPI app.
