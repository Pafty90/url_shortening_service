# URL Shortening Service
A simple RESTful API that allows users to shorten long URLs. 
The API provides endpoints to create, retrieve, update, and delete short URLs. It also provides statistics on the number of times a short URL has been accessed.

---

## Features
- Shorten URLs: Generate a unique, shortened version of any URL.
- Retrieve URLs: Look up the original URL using the shortened code.
- Update URLs: Modify the original URL associated with a shortened code.
- Delete URLs: Remove shortened URLs from the system.
- View Stats: Track how many times a shortened URL has been accessed.

---

## Prerequisites
- Python 3.x
- Django and other dependencies listed in requirements.txt

---

## Installation

1. **Clone the repository**

2. **Create and activate a virtual environment**

    **Windows:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

    **Linux / macOS:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3. **Install the dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
SECRET_KEY=YOUR_DJANGO_SECRET_KEY
```

5. **Run**
```bash
python manage.py runserver
```

6. **Open in browser**
```bash
http://127.0.0.1:8000/shorten/
```

---

## Usage
1. Start the API server.

2. Create a new shortened URL using a POST request.

3. Access your shortened URL (for example: `http://127.0.0.1:8000/Nrp1DupEz7`).

4. Refer to the API Endpoints section for more functionality.

5. Stop the server when finished.

---

## API Endpoints
### **POST /shorten**

Creates a new shortened URL.

- **Request:**
  - **Method:** POST
  - **Content-Type:** application/json
  - **Body:**
    ```json
    {
      "url": "http://example.com"
    }
    ```

- **Response:**
  - **Status Code:** 201 Created

- **Description:** Accepts a valid URL and generates a unique shortened code. The service stores the original URL along with metadata such as creation time. The response includes the generated short code, which can be used for redirection or further management.

### **GET /<short_code>**

Redirects the user to the original URL associated with the provided shortened code.

- **Request:**
  - **Method:** GET
  - **URL Parameter:** `short_code`

- **Response:**
  - **Status Code:** 302 Found

- **Description:** This is the primary public-facing endpoint used when accessing a shortened URL directly, such as:
`http://127.0.0.1:8000/Nrp1DupEz7`
The service looks up the corresponding original URL and issues an HTTP redirect. Each access increments the link’s usage counter for statistics and analytics.

### **GET /shorten/<short_code>**

Retrieves the stored information for a shortened URL.

- **Request:**
  - **Method:** GET
  - **URL Parameter:** `short_code`

- **Response:**
  - **Status Code:** 200 OK

- **Description:** Returns details about the shortened URL, including the original destination and metadata.

### **PUT /shorten/<short_code> (also supports PATCH)**

Updates the original URL for an existing shortened code.

- **Request:**
  - **Method:** PUT or PATCH
  - **Content-Type:** application/json
  - **URL Parameter:** `short_code`
  - **Body:**
    ```json
    {
      "url": "http://updated_example.com"
    }
    ```

- **Response:**
  - **Status Code:** 200 OK

- **Description:** Updates the stored original URL while keeping the same shortened code. Useful when the target URL changes but you want to preserve the existing short link.

### **DELETE /shorten/<short_code>**

Deletes a shortened URL and its associated data.

- **Request:**
  - **Method:** DELETE
  - **URL Parameter:** `short_code`

- **Response:**
  - **Status Code:** 204 No Content

- **Description:** Permanently removes the shortened URL, its statistics, and all related metadata. Once deleted, the short code is no longer valid.

### **GET /shorten/<short_code>/stats**

Returns statistics about a shortened URL.

- **Request:**
  - **Method:** GET
  - **URL Parameter:** `short_code`

- **Response:**
  - **Status Code:** 200 OK

- **Description:** Provides analytics for a shortened URL, including the total number of redirects and relevant metadata such as creation and update timestamps.