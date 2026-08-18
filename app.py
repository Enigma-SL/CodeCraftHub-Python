import json
import os
from datetime import datetime
from flask import Flask, request, jsonify
from werkzeug.exceptions import BadRequest


app = Flask(__name__)

# ---------------------------
# 1. JSON file handling
# ---------------------------
COURSES_FILE = "courses.json"

def load_courses():
    """
    Load the list of courses from the JSON file.
    If the file doesn't exist, create it with an empty list.
    """
    if not os.path.exists(COURSES_FILE):
        # Create file with empty list and return it
        save_courses([])
        return []
    try:
        with open(COURSES_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        # If file is corrupted or can't be read, start fresh
        print(f"Error reading courses file: {e}. Starting with empty list.")
        return []

def save_courses(courses):
    """
    Write the courses list to the JSON file.
    """
    try:
        with open(COURSES_FILE, "w") as f:
            json.dump(courses, f, indent=4)
    except IOError as e:
        # In a real app you'd log this; we'll raise an exception to be caught by routes
        raise RuntimeError(f"Could not save courses: {e}")

def get_next_id(courses):
    """
    Return the next available id (max + 1, or 1 if empty).
    """
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1

# ---------------------------
# 2. Helper validators
# ---------------------------
VALID_STATUSES = {"Not Started", "In Progress", "Completed"}

def validate_course_data(data, require_all=True):
    """
    Check that the required fields are present and valid.
    If require_all is True, all fields must exist; otherwise, only validate provided fields.
    Returns (is_valid, error_message, cleaned_data)
    """
    errors = []
    cleaned = {}

    # Required fields (all must be present for POST; for PUT we check only provided)
    if require_all:
        required_fields = ["name", "description", "target_date", "status"]
        for field in required_fields:
            if field not in data or not data[field]:
                errors.append(f"'{field}' is required and cannot be empty.")
    else:
        # For PUT, we accept partial updates; we'll only validate fields that exist
        pass

    # Validate name (if provided)
    if "name" in data:
        if not data["name"] or not isinstance(data["name"], str):
            errors.append("'name' must be a non‑empty string.")
        else:
            cleaned["name"] = data["name"].strip()

    # Validate description
    if "description" in data:
        if not data["description"] or not isinstance(data["description"], str):
            errors.append("'description' must be a non‑empty string.")
        else:
            cleaned["description"] = data["description"].strip()

    # Validate target_date (format YYYY-MM-DD)
    if "target_date" in data:
        try:
            datetime.strptime(data["target_date"], "%Y-%m-%d")
            cleaned["target_date"] = data["target_date"]
        except ValueError:
            errors.append("'target_date' must be in YYYY-MM-DD format.")

    # Validate status
    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            errors.append(f"'status' must be one of: {', '.join(VALID_STATUSES)}")
        else:
            cleaned["status"] = data["status"]

    if errors:
        return False, "; ".join(errors), None
    return True, None, cleaned

# ---------------------------
# 3. REST API Endpoints
# ---------------------------

@app.route("/api/courses", methods=["POST"])
def create_course():
    """
    POST /api/courses
    Create a new course.
    Expects JSON: name, description, target_date, status.
    Returns the created course with id and created_at.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    # Validate all required fields
    valid, error_msg, cleaned = validate_course_data(data, require_all=True)
    if not valid:
        return jsonify({"error": error_msg}), 400

    # Load existing courses
    courses = load_courses()

    # Build new course object
    new_course = {
        "id": get_next_id(courses),
        "name": cleaned["name"],
        "description": cleaned["description"],
        "target_date": cleaned["target_date"],
        "status": cleaned["status"],
        "created_at": datetime.utcnow().isoformat() + "Z"  # UTC timestamp
    }

    # Append and save
    courses.append(new_course)
    try:
        save_courses(courses)
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 500

    return jsonify(new_course), 201

@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    GET /api/courses
    Return a list of all courses.
    """
    courses = load_courses()
    return jsonify(courses), 200

@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    GET /api/courses/<id>
    Return a single course by its id.
    """
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)
    if course is None:
        return jsonify({"error": f"Course with id {course_id} not found"}), 404
    return jsonify(course), 200

@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    PUT /api/courses/<id>
    Update an existing course. Partial updates are allowed.
    Expects JSON with any subset of: name, description, target_date, status.
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    # Load courses and find the target
    courses = load_courses()
    course = next((c for c in courses if c["id"] == course_id), None)
    if course is None:
        return jsonify({"error": f"Course with id {course_id} not found"}), 404

    # Validate only the fields that were provided
    valid, error_msg, cleaned = validate_course_data(data, require_all=False)
    if not valid:
        return jsonify({"error": error_msg}), 400

    # Apply updates to the course
    for key, value in cleaned.items():
        course[key] = value

    # Save the updated list
    try:
        save_courses(courses)
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 500

    return jsonify(course), 200

@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    DELETE /api/courses/<id>
    Delete a course by its id.
    """
    courses = load_courses()
    # Find the course to delete
    course = next((c for c in courses if c["id"] == course_id), None)
    if course is None:
        return jsonify({"error": f"Course with id {course_id} not found"}), 404

    # Remove it from the list
    courses = [c for c in courses if c["id"] != course_id]
    try:
        save_courses(courses)
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({"message": f"Course {course_id} deleted successfully"}), 200

@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    """
    GET /api/courses/stats
    Return statistics about all courses.
    """
    courses = load_courses()
    total = len(courses)

    # Count occurrences of each status
    status_counts = {
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0
    }
    for course in courses:
        status = course.get("status")
        if status in status_counts:
            status_counts[status] += 1
        # If status is invalid (shouldn't happen), ignore or count as "Unknown"

    return jsonify({
        "total": total,
        "by_status": status_counts
    }), 200

# ---------------------------
# 4. Error handlers (optional)
# ---------------------------
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({"error": "Method not allowed"}), 405

@app.errorhandler(500)
def internal_server_error(e):
    return jsonify({"error": "Internal server error"}), 500

@app.errorhandler(BadRequest)
def handle_bad_request(e):
    return jsonify({"error": "Request body must be JSON"}), 400

# ---------------------------
# 5. Run the app
# ---------------------------
if __name__ == "__main__":
    # debug=True enables auto-reload and detailed error pages
    app.run(debug=True)