# Micro-Bitly: Custom URL Shortener with Analytics

A powerful, lightweight URL shortener built with Django, designed to demonstrate advanced backend concepts like database optimization, HTTP manipulation, and modern frontend integration without heavy JavaScript frameworks.

## 🚀 What This App Does

1.  **Shortens URLs**: Converts long URLs into short, shareable links (e.g., `mysite.com/AbCd12`).
2.  **Tracks Analytics**: Every time a link is clicked, the system logs the timestamp and IP address.
3.  **Real-time Dashboard**: Shows a list of your links and their total click counts instantly.
4.  **API Access**: Provides a REST API endpoint for developers to shorten links programmatically.

## 🛠️ Tech Stack

*   **Backend**: Django 5 (Python)
*   **Database**: SQLite (Local) / PostgreSQL (Docker)
*   **Frontend**: HTML + HTMX (for dynamic updates) + Tailwind CSS
*   **API**: Django REST Framework

## 🧠 Key Technical Features

### 1. Database Optimization (The "Senior" Touch)
Instead of inefficiently looping through records to count clicks, this project uses Django's `annotate` function to perform the calculation directly in the database query. This is crucial for performance when scaling to millions of clicks.

**File:** `shortener/views.py`
```python
# Efficient: 1 Query to fetch links AND count their clicks
Link.objects.annotate(click_count=Count('clicks'))
```

### 2. Smart Model Logic
The `Link` model automatically generates a unique 6-character short code upon saving if one isn't provided. It handles collision detection to ensure every code is unique.

**File:** `shortener/models.py`
```python
def save(self, *args, **kwargs):
    if not self.short_code:
        self.short_code = generate_random_code()
    super().save(*args, **kwargs)
```

### 3. Modern "No-Build" Frontend
Using **HTMX**, the application creates a Single Page Application (SPA) feel. When you create a link, the new row is inserted into the table dynamically without a full page reload. This keeps the frontend codebase tiny (no React/Vue build steps required).

**File:** `shortener/templates/shortener/dashboard.html`
```html
<form hx-post="..." hx-target="#link-list" hx-swap="afterbegin">
```

## 📦 How to Run

### Option 1: Local (Quickest)

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```
3.  **Start Server**:
    ```bash
    python manage.py runserver
    ```
    Visit `http://127.0.0.1:8000`

### Option 2: Docker (Production Ready)

This spins up the Django app along with a real PostgreSQL database.

1.  **Build & Run**:
    ```bash
    docker-compose up --build
    ```
    Visit `http://localhost:8000`

## 🔌 API Usage

You can create a short link via the API using tools like `curl` or Postman:

**Endpoint:** `POST /api/links/`

```bash
curl -X POST http://127.0.0.1:8000/api/links/ \
     -H "Content-Type: application/json" \
     -d '{"original_url": "https://www.google.com"}'
```

**Response:**
```json
{
    "original_url": "https://www.google.com",
    "short_code": "x7z9kL",
    "created_at": "2025-11-27T10:00:00Z"
}
```
