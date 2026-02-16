# Airport B&B/Hostel Webpage

This is a simple Flask-based website for a B&B/Hostel. It includes a homepage, gallery, contact page with map, and a direct reservation system backed by a SQLite database.

## Prerequisities

- Python 3.x installed
- `pip` (Python package installer)

## Setup & Running Locally (Windows/Linux/Mac)

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Initialize Database & Run:**
    ```bash
    python app.py
    ```
    The application will start on `http://127.0.0.1:5000`. The database `reservations.db` will be created automatically on the first run.

## Ubuntu Server Deployment (Development Phase)

To run this on an Ubuntu server:

1.  **Update and Install Python:**
    ```bash
    sudo apt update
    sudo apt install python3 python3-pip python3-venv
    ```

2.  **Clone/Copy Files:**
    Upload your project files to the server.

3.  **Create a Virtual Environment (Recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

4.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run with Gunicorn (for better performance than built-in server):**
    First, install gunicorn: `pip install gunicorn`
    Then run:
    ```bash
    gunicorn --bind 0.0.0.0:8000 app:app
    ```
    Access via `http://YOUR_SERVER_IP:8000`.

## Customization

-   **Images:** Place your 25 room images in `static/images/`.
-   **Gallery:** Update the `gallery` route in `app.py` to scan the directory or list specific filenames.
-   **Google Maps:** Update `templates/contact.html` with your specific Google Maps Embed iframe code.
-   **Booking.com Link:** Update the link in `templates/index.html`.
