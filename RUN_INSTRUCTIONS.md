# How to Run the Online Proctoring System

This guide provides step-by-step instructions to set up and run both the backend and frontend of the Online Proctoring System.

## Prerequisites

Ensure you have the following installed on your system:
- **Python** (3.8 or higher)
- **Node.js** (16.0 or higher) and **npm**
- **Git**

## Backend Setup

The backend is built with FastAPI and handles the core logic, including face detection and proctoring.

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    - On Windows:
        ```powershell
        .\venv\Scripts\Activate.ps1
        ```
    - On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Initialize the database:**
    ```bash
    python migrate_database.py
    ```

6.  **Run the backend server:**
    ```bash
    python main.py
    ```
    The backend server will start at `http://localhost:8000`.

## Frontend Setup

The frontend is built with React and Vite.

1.  **Open a new terminal and navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    ```

3.  **Run the development server:**
    ```bash
    npm run dev
    ```
    The frontend application will be accessible at `http://localhost:5173` (or the port shown in the terminal).

## Usage

1.  Open your browser and go to the frontend URL (e.g., `http://localhost:5173`).
2.  Navigate to the Admin Dashboard or Student Dashboard as needed.
3.  Ensure your webcam is enabled for proctoring features.

## Troubleshooting

-   **Backend Import Errors:** If you encounter errors related to missing modules, ensure you have activated the virtual environment and installed all requirements.
-   **Database Issues:** If the database is not found, make sure to run `python migrate_database.py` before starting the server.
-   **Port Conflicts:** If ports 8000 or 5173 are in use, you may need to kill the processes using them or configure the applications to use different ports.
