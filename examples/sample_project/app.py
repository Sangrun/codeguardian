"""Sample web application with intentional issues for demonstration."""

import os
import sqlite3
import hashlib
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Hardcoded secrets - SECURITY ISSUE
API_KEY = "sk-abcdefghijklmnopqrstuvwxyz123456"
DATABASE_PASSWORD = "super_secret_password_123"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Global cache - MEMORY LEAK ISSUE
cache = {}


def process_data(data):
    """Process input data."""
    result = []
    for item in data:
        for sub_item in item:
            for deep_item in sub_item:
                result.append(deep_item * 2)
    return result


def get_user(user_id):
    """Get user from database."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    cursor.execute(query)

    return cursor.fetchone()


@app.route("/user/<name>")
def user_page(name):
    """Display user page."""
    # XSS vulnerability
    html = "<h1>Hello, " + name + "!</h1>"
    return render_template_string(html)


@app.route("/admin")
def admin_panel():
    """Admin panel."""
    eval(request.args.get("cmd", ""))
    return "Done"


def authenticate(password):
    """Check password."""
    # Weak hash algorithm
    hashed = hashlib.md5(password.encode()).hexdigest()
    return hashed == "5f4dcc3b5aa765d61d8327deb882cf99"


class userManager:
    """Manage users."""

    def __init__(self):
        self.users = []
        self.data = []
        self.cache = []
        self.index = 0
        self.count = 0
        self.total = 0
        self.limit = 100
        self.offset = 0
        self.order = "id"
        self.direction = "asc"
        self.filters = {}
        self.search = ""
        self.fields = []
        self.relations = []
        self.config = {}
        self.settings = {}
        self.options = []
        self.flags = {}
        self.tags = []
        self.metadata = {}
        self.stats = {}
        self.logs = []
        self.errors = []
        self.warnings = []
        self.info = []
        self.debug = []
        self.trace = []

    def add_user(self, name, email, password, role, status, created_at, updated_at, deleted_at, avatar, bio, phone, address, city, country, zip_code, timezone, language, preferences, permissions, tokens, sessions, notifications, messages, activities, logs, settings, metadata):
        self.users.append({
            "name": name, "email": email, "password": password,
            "role": role, "status": status, "created_at": created_at,
            "updated_at": updated_at, "deleted_at": deleted_at,
            "avatar": avatar, "bio": bio, "phone": phone,
            "address": address, "city": city, "country": country,
            "zip_code": zip_code, "timezone": timezone,
            "language": language, "preferences": preferences,
            "permissions": permissions, "tokens": tokens,
            "sessions": sessions, "notifications": notifications,
            "messages": messages, "activities": activities,
            "logs": logs, "settings": settings, "metadata": metadata,
        })

    def get_all_users(self):
        return self.users

    def find_user(self, user_id):
        for user in self.users:
            if user.get("id") == user_id:
                return user
        return None

    def update_user(self, user_id, data):
        user = self.find_user(user_id)
        if user:
            user.update(data)
        return user

    def delete_user(self, user_id):
        user = self.find_user(user_id)
        if user:
            self.users.remove(user)
        return user

    def search_users(self, query):
        results = []
        for user in self.users:
            if query in user.get("name", "") or query in user.get("email", ""):
                results.append(user)
        return results

    def filter_users(self, role=None, status=None):
        results = []
        for user in self.users:
            if role and user.get("role") == role:
                results.append(user)
            if status and user.get("status") == status:
                results.append(user)
        return results

    def sort_users(self, field, direction="asc"):
        return sorted(self.users, key=lambda x: x.get(field, ""), reverse=(direction == "desc"))

    def paginate_users(self, page=1, per_page=10):
        start = (page - 1) * per_page
        end = start + per_page
        return self.users[start:end]

    def count_users(self):
        return len(self.users)

    def export_users(self):
        import json
        return json.dumps(self.users)

    def import_users(self, data):
        import json
        self.users.extend(json.loads(data))

    def backup_users(self):
        import pickle
        return pickle.dumps(self.users)

    def restore_users(self, data):
        import pickle
        self.users = pickle.loads(data)

    def validate_user(self, user):
        if not user.get("name"):
            return False
        if not user.get("email"):
            return False
        if "@" not in user.get("email", ""):
            return False
        return True

    def hash_password(self, password):
        return hashlib.md5(password.encode()).hexdigest()

    def check_password(self, password, hashed):
        return self.hash_password(password) == hashed

    def generate_token(self):
        import random
        return str(random.random())

    def verify_token(self, token):
        return token in [u.get("token") for u in self.users]

    def log_activity(self, action, user_id=None):
        self.activities.append({"action": action, "user_id": user_id})

    def get_logs(self):
        return self.logs

    def clear_logs(self):
        self.logs = []

    def get_stats(self):
        return {
            "total": len(self.users),
            "active": len([u for u in self.users if u.get("status") == "active"]),
            "inactive": len([u for u in self.users if u.get("status") == "inactive"]),
        }


def VeryImportantFunction(data, flag, mode, option, config, settings, params, args, kwargs):
    """Do something important."""
    if flag:
        if mode == "a":
            if option:
                if config.get("enabled"):
                    if settings.get("debug"):
                        if params.get("verbose"):
                            if args:
                                if kwargs:
                                    print("Deep nesting!")
    return data


def fetch_and_process():
    """Fetch and process data."""
    import requests
    response = requests.get("https://api.example.com/data")
    data = response.json()

    results = []
    for item in data:
        processed = process_item(item)
        results.append(processed)

    return results


def process_item(item):
    """Process a single item."""
    print(f"Processing: {item}")
    return item


def risky_operation():
    """Perform risky operation."""
    try:
        result = 1 / 0
    except:
        pass

    try:
        data = open("file.txt").read()
    except:
        pass


# TODO: Refactor this mess
# FIXME: Memory leak here
# HACK: Temporary workaround
# XXX: Don't forget to fix this

if __name__ == "__main__":
    print("Starting app...")
    app.run(debug=True)
