# CodeCraftHub – Your Personal Learning Platform

**CodeCraftHub** is a simple REST API built with **Python** and **Flask** that helps developers track courses they want to learn.

Course data is stored in a lightweight, human-readable **JSON file**, so no database setup is required. The project is designed for beginners who want to learn the fundamentals of:

* REST APIs
* CRUD operations
* HTTP methods
* JSON
* Input validation
* File-based data persistence
* Flask application development

---

## 📖 Table of Contents

* [Features](#-features)
* [Project Structure](#-project-structure)
* [Installation](#-installation)

  * [Prerequisites](#1-prerequisites)
  * [Create a Project Folder](#2-create-a-project-folder)
  * [Create the Application File](#3-create-the-application-file)
  * [Create a Virtual Environment](#4-create-a-virtual-environment-optional)
  * [Install Flask](#5-install-flask)
  * [Verify Installation](#6-verify-installation)
* [Running the Application](#-running-the-application)
* [API Endpoints](#-api-endpoints)

  * [API Overview](#api-overview)
  * [Create a Course](#1-create-a-course-post)
  * [Get All Courses](#2-get-all-courses-get)
  * [Get a Single Course](#3-get-a-single-course-get)
  * [Update a Course](#4-update-a-course-put)
  * [Delete a Course](#5-delete-a-course-delete)
  * [Get Course Statistics](#6-get-course-statistics-get)
* [Testing the API](#-testing-the-api)

  * [Create a Course](#1-create-a-new-course)
  * [Get All Courses](#2-get-all-courses)
  * [Get a Single Course](#3-get-a-single-course)
  * [Update a Course](#4-update-a-course-partial)
  * [Delete a Course](#5-delete-a-course)
  * [Get Statistics](#6-get-statistics)
* [Resetting Data](#-resetting-data)
* [Troubleshooting](#-troubleshooting)
* [Next Steps](#-next-steps)
* [Contributing](#-contributing)
* [License](#-license)

---

## ✨ Features

CodeCraftHub provides the following functionality:

* **Create** courses with a name, description, target date, and status.
* **Read** all courses or retrieve an individual course by ID.
* **Update** existing courses, including partial updates.
* **Delete** courses.
* **View statistics** showing the total number of courses and counts by status.
* Store data in a human-readable `courses.json` file.
* Automatically generate a unique course `id`.
* Automatically generate a `created_at` timestamp.
* Validate incoming data and return helpful error messages.
* Use the API without authentication, making it suitable for learning and experimentation.

### Supported Course Statuses

A course can have one of three statuses:

* `Not Started`
* `In Progress`
* `Completed`

---

## 📁 Project Structure

```text
codecrafthub/
├── app.py          # Main Flask application, routes, and logic
├── courses.json    # JSON file used as the application's data store
└── README.md       # Project documentation
```

### File Descriptions

| File           | Description                                                                                                     |
| -------------- | --------------------------------------------------------------------------------------------------------------- |
| `app.py`       | Contains the Flask application, helper functions, validation, and REST API endpoints.                           |
| `courses.json` | Stores course data and acts as the application's lightweight database. It is created automatically when needed. |
| `README.md`    | Contains documentation and instructions for using the project.                                                  |

---

## 🚀 Installation

Follow the steps below to install and run CodeCraftHub on your computer.

### 1. Prerequisites

Before installing CodeCraftHub, make sure you have:

* **Python 3.7 or later**
* **pip**

You can download Python from the official website:

https://www.python.org/downloads/

Verify that Python is installed:

```bash
python --version
```

Verify that pip is installed:

```bash
pip --version
```

> **Note:** Depending on your operating system, you may need to use `python3` and `pip3` instead of `python` and `pip`.

---

### 2. Create a Project Folder

Create a directory for the project:

```bash
mkdir codecrafthub
cd codecrafthub
```

---

### 3. Create the Application File

Create a file named:

```text
app.py
```

Copy the complete Flask application code into this file.

If you obtained the project from a repository, the `app.py` file should already be included.

---

### 4. Create a Virtual Environment (Optional)

Using a virtual environment is recommended because it keeps the project's dependencies isolated from other Python projects.

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

Once activated, your terminal should indicate that the virtual environment is active.

---

### 5. Install Flask

Flask is the only external dependency required by the application.

Install it with:

```bash
pip install Flask
```

If you are using `python3`/`pip3`:

```bash
pip3 install Flask
```

---

### 6. Verify Installation

Run the application:

```bash
python app.py
```

You should see output similar to:

```text
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

If you see this message, CodeCraftHub is running successfully.

---

## ▶️ Running the Application

To start CodeCraftHub:

1. Open a terminal.
2. Navigate to the project directory.
3. Activate your virtual environment if you created one.
4. Run the application:

```bash
python app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

The API endpoints are located under:

```text
http://127.0.0.1:5000/api/courses
```

Keep the terminal running while interacting with the API.

> **Note:** The application runs in Flask debug mode, so changes to `app.py` will automatically reload the development server.

---

# 📡 API Endpoints

All API endpoints use the `/api/courses` prefix.

Requests and responses use **JSON**.

## API Overview

| Method   | Endpoint             | Description                |
| -------- | -------------------- | -------------------------- |
| `POST`   | `/api/courses`       | Create a new course        |
| `GET`    | `/api/courses`       | Retrieve all courses       |
| `GET`    | `/api/courses/<id>`  | Retrieve a specific course |
| `PUT`    | `/api/courses/<id>`  | Update an existing course  |
| `DELETE` | `/api/courses/<id>`  | Delete a course            |
| `GET`    | `/api/courses/stats` | Retrieve course statistics |

---

## 1. Create a Course — `POST`

### Endpoint

```http
POST /api/courses
```

Creates a new course.

### Request Body

```json
{
  "name": "Flask REST API",
  "description": "Build a REST API with Flask and JSON storage",
  "target_date": "2026-09-01",
  "status": "Not Started"
}
```

### Required Fields

All four fields are required:

| Field         | Type   | Description                                   |
| ------------- | ------ | --------------------------------------------- |
| `name`        | String | Name of the course                            |
| `description` | String | Description of the course                     |
| `target_date` | String | Target completion date in `YYYY-MM-DD` format |
| `status`      | String | Course status                                 |

### Valid Status Values

The `status` field must be one of:

```text
Not Started
In Progress
Completed
```

The `target_date` must use the following format:

```text
YYYY-MM-DD
```

### Success Response

**HTTP 201 Created**

```json
{
  "id": 1,
  "name": "Flask REST API",
  "description": "Build a REST API with Flask and JSON storage",
  "target_date": "2026-09-01",
  "status": "Not Started",
  "created_at": "2026-08-18T10:30:00.123456Z"
}
```

### Error Response

**HTTP 400 Bad Request**

Example:

```json
{
  "error": "'name' is required and cannot be empty."
}
```

---

## 2. Get All Courses — `GET`

### Endpoint

```http
GET /api/courses
```

Returns all courses currently stored in `courses.json`.

### Success Response

**HTTP 200 OK**

```json
[
  {
    "id": 1,
    "name": "Flask REST API",
    "description": "Build a REST API with Flask and JSON storage",
    "target_date": "2026-09-01",
    "status": "Not Started",
    "created_at": "2026-08-18T10:30:00.123456Z"
  }
]
```

If multiple courses exist, each course is returned as an object in the JSON array.

---

## 3. Get a Single Course — `GET`

### Endpoint

```http
GET /api/courses/<id>
```

Returns a single course based on its ID.

For example:

```http
GET /api/courses/1
```

### Success Response

**HTTP 200 OK**

```json
{
  "id": 1,
  "name": "Flask REST API",
  "description": "Build a REST API with Flask and JSON storage",
  "target_date": "2026-09-01",
  "status": "Not Started",
  "created_at": "2026-08-18T10:30:00.123456Z"
}
```

### Error Response

**HTTP 404 Not Found**

```json
{
  "error": "Course with id 999 not found"
}
```

---

## 4. Update a Course — `PUT`

### Endpoint

```http
PUT /api/courses/<id>
```

Updates an existing course.

Partial updates are supported, meaning you do not have to provide every field.

### Example: Update Only the Status

```json
{
  "status": "In Progress"
}
```

### Example: Update Multiple Fields

```json
{
  "name": "Advanced Flask API",
  "target_date": "2026-10-01"
}
```

### Success Response

**HTTP 200 OK**

The API returns the updated course object.

### Error Response

**HTTP 400 Bad Request**

For example, if an invalid status is provided:

```json
{
  "error": "'status' must be one of: Not Started, In Progress, Completed"
}
```

---

## 5. Delete a Course — `DELETE`

### Endpoint

```http
DELETE /api/courses/<id>
```

Deletes a course based on its ID.

### Example

```http
DELETE /api/courses/1
```

### Success Response

**HTTP 200 OK**

```json
{
  "message": "Course 1 deleted successfully"
}
```

### Error Response

**HTTP 404 Not Found**

```json
{
  "error": "Course with id 999 not found"
}
```

---

## 6. Get Course Statistics — `GET`

### Endpoint

```http
GET /api/courses/stats
```

Returns the total number of courses and a breakdown of courses by status.

### Success Response

**HTTP 200 OK**

```json
{
  "total": 3,
  "by_status": {
    "Not Started": 1,
    "In Progress": 1,
    "Completed": 1
  }
}
```

### Empty Database Response

If there are no courses:

```json
{
  "total": 0,
  "by_status": {
    "Not Started": 0,
    "In Progress": 0,
    "Completed": 0
  }
}
```

This endpoint does not define application-level error responses. If the JSON data file is corrupted, the application's global error handling will handle the resulting error.

---

# 🧪 Testing the API

You can test CodeCraftHub using:

* `curl`
* Postman
* Insomnia
* A web browser for `GET` endpoints
* Any other HTTP client

The following examples use `curl`.

> **Prerequisite:** Make sure the Flask application is running before executing these commands.

---

## 1. Create a New Course

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{"name":"Docker Basics","description":"Learn containers","target_date":"2026-11-15","status":"Not Started"}'
```

---

## 2. Get All Courses

```bash
curl http://127.0.0.1:5000/api/courses
```

---

## 3. Get a Single Course

Replace `1` with the ID of an existing course:

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

## 4. Update a Course

This example changes the status of course `1`:

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"In Progress"}'
```

---

## 5. Delete a Course

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

## 6. Get Statistics

```bash
curl http://127.0.0.1:5000/api/courses/stats
```

---

# 🧹 Resetting Data

CodeCraftHub uses `courses.json` as its data store.

If you want to completely reset the application and start with an empty course list:

1. Stop the Flask application.
2. Delete `courses.json`.
3. Restart the application.
4. Make a request to the API.

The application will recreate the JSON file automatically.

> **Warning:** Deleting `courses.json` permanently removes all courses currently stored in the file.

---

# 🛠 Troubleshooting

## 1. `ModuleNotFoundError: No module named 'flask'`

### Cause

Flask has not been installed in the Python environment being used to run the application.

### Solution

Install Flask:

```bash
pip install Flask
```

If you are using a virtual environment, make sure it is activated before installing Flask.

You can verify the installation with:

```bash
pip show Flask
```

---

## 2. `Address already in use`

### Cause

Another application is already using port `5000`.

### Solution

Either stop the application currently using port `5000`, or run CodeCraftHub on another port.

For example:

```python
app.run(debug=True, port=5001)
```

The API would then be available at:

```text
http://127.0.0.1:5001
```

---

## 3. `json.decoder.JSONDecodeError`

### Cause

The `courses.json` file may be corrupted or contain invalid JSON.

### Solution

Stop the application and delete:

```text
courses.json
```

The application will recreate the file automatically.

> **Warning:** This removes the existing course data.

---

## 4. `curl` Returns `Connection refused`

### Possible Causes

* The Flask server is not running.
* The API is running on a different port.
* The URL is incorrect.
* A firewall or network configuration is interfering with the connection.

### Solution

First make sure the Flask server is running:

```bash
python app.py
```

Then verify that the API is using the expected address:

```text
http://127.0.0.1:5000
```

---

## 5. Windows `curl` Complains About Single Quotes

Windows Command Prompt may handle single quotes differently from Linux/macOS shells.

Instead of:

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","description":"test","target_date":"2026-12-01","status":"Not Started"}'
```

Use:

```bash
curl -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Test\",\"description\":\"test\",\"target_date\":\"2026-12-01\",\"status\":\"Not Started\"}"
```

---

## 6. `courses.json` Is Not Updating

### Possible Causes

* The application does not have write permission.
* The file is read-only.
* The project directory has restrictive permissions.
* Another application or process is interfering with the file.

### Solutions

Check that the application has permission to write to the project directory.

If you are using an IDE such as VS Code, also make sure that the file is not being locked or modified by another process.

---

# 📚 Next Steps

CodeCraftHub can be expanded in many ways as you become more comfortable with Flask and REST APIs.

Some possible improvements include:

### Frontend

Build an HTML/CSS/JavaScript frontend that allows users to:

* Add courses
* View courses
* Update course status
* Delete courses
* View statistics

### Search and Filtering

Add endpoints that allow users to search or filter courses by:

* Course name
* Status
* Target date

For example:

```text
GET /api/courses?status=In%20Progress
```

### Logging

Add application logging to track:

* Incoming requests
* Errors
* Course creation
* Course updates
* Course deletion

### CORS

If you build a separate frontend application, consider using **Flask-CORS** to allow requests from another domain or development server.

### Database Integration

As the project grows, replace the JSON file with a database such as:

* SQLite
* PostgreSQL
* MySQL

### Authentication

Add user authentication so different users can maintain their own course lists.

---

# 🤝 Contributing

CodeCraftHub is primarily a learning project, so experimentation is encouraged.

If you would like to contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Test the API.
5. Commit your changes.
6. Push the branch.
7. Open a pull request.

Bug reports, feature suggestions, and improvements are welcome.

---

# 📄 License

No license has currently been specified for this project.

If you plan to publish CodeCraftHub publicly, consider adding an appropriate open-source license such as the MIT License.

---

## 🧑‍💻 Happy Coding!

Built with ❤️ and **Python + Flask**.
