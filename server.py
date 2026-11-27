"""
============================================================================
Project Title : Personal Expense Tracker - Dynamic Backend Server
Course        : CSE 1st Semester
Description   : Full-stack dynamic local web server built with Python standard
                libraries (no external pip dependencies needed!).
                Provides a REST API and syncs directly with 'expenses.txt'
                so the C program (main.c) and Web Dashboard share live data!
============================================================================
"""

import http.server
import socketserver
import json
import os
import urllib.parse

PORT = 5000
EXPENSES_FILE = "expenses.txt"
CONFIG_FILE = "server_data.json"

def read_expenses_from_file():
    """Reads expenses from expenses.txt formatted for the C program."""
    expenses = []
    if os.path.exists(EXPENSES_FILE):
        try:
            with open(EXPENSES_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    parts = line.strip().split(maxsplit=3)
                    if len(parts) == 4:
                        date, category, amount, note = parts
                        expenses.append({
                            "id": len(expenses) + 1,
                            "date": date,
                            "category": category,
                            "amount": float(amount),
                            "note": note
                        })
        except Exception as e:
            print(f"[Error reading expenses.txt]: {e}")
    return expenses

def write_expenses_to_file(expenses):
    """Writes expenses back to expenses.txt formatted as: date category amount note."""
    try:
        with open(EXPENSES_FILE, "w", encoding="utf-8") as f:
            for exp in expenses:
                f.write(f"{exp['date']} {exp['category']} {exp['amount']:.2f} {exp['note']}\n")
    except Exception as e:
        print(f"[Error saving to expenses.txt]: {e}")

def get_server_config():
    """Loads server configuration like user budgets."""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"budget": 30000.0, "users": [{"name": "Tanvir Ahmed", "email": "student@cse.edu", "password": "123456"}]}

def save_server_config(config):
    """Saves server configuration to JSON."""
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2)
    except Exception as e:
        print(f"[Error saving server_data.json]: {e}")

class DynamicExpenseHandler(http.server.SimpleHTTPRequestHandler):
    def send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    def send_json(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_cors_headers()
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/status":
            self.send_json(200, {"status": "online", "message": "Dynamic Expense Server Running!"})
            return

        elif path == "/api/expenses":
            expenses = read_expenses_from_file()
            self.send_json(200, {"success": True, "expenses": expenses})
            return

        elif path == "/api/budget":
            config = get_server_config()
            self.send_json(200, {"success": True, "budget": config.get("budget", 30000.0)})
            return

        elif path == "/api/users":
            config = get_server_config()
            self.send_json(200, {"success": True, "users": config.get("users", [])})
            return

        # Fallback to serving static files (index.html, pet_logo.jpg, etc.)
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
        try:
            payload = json.loads(body)
        except Exception:
            payload = {}

        if path == "/api/expenses":
            date = payload.get("date", "").strip()
            category = payload.get("category", "Others").strip()
            amount = float(payload.get("amount", 0))
            note = payload.get("note", "").strip()

            if not date or amount <= 0 or not note:
                self.send_json(400, {"success": False, "message": "Invalid expense details!"})
                return

            expenses = read_expenses_from_file()
            new_item = {
                "id": len(expenses) + 1,
                "date": date,
                "category": category,
                "amount": amount,
                "note": note
            }
            expenses.insert(0, new_item)
            write_expenses_to_file(expenses)
            self.send_json(201, {"success": True, "expense": new_item, "message": "Expense added and synced to expenses.txt!"})
            return

        elif path == "/api/budget":
            budget = float(payload.get("budget", 30000.0))
            config = get_server_config()
            config["budget"] = budget
            save_server_config(config)
            self.send_json(200, {"success": True, "budget": budget})
            return

        elif path == "/api/users/register":
            name = payload.get("name", "").strip()
            email = payload.get("email", "").strip().lower()
            password = payload.get("password", "").strip()

            if not name or not email or not password:
                self.send_json(400, {"success": False, "message": "All fields required!"})
                return

            config = get_server_config()
            users = config.get("users", [])
            for u in users:
                if u["email"] == email:
                    self.send_json(400, {"success": False, "message": "User already exists!"})
                    return

            new_user = {"name": name, "email": email, "password": password}
            users.append(new_user)
            config["users"] = users
            save_server_config(config)
            self.send_json(201, {"success": True, "user": new_user})
            return

        self.send_json(404, {"error": "Not Found"})

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path.startswith("/api/expenses/"):
            try:
                exp_id = int(path.split("/")[-1])
            except ValueError:
                self.send_json(400, {"success": False, "message": "Invalid ID"})
                return

            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
            payload = json.loads(body)

            expenses = read_expenses_from_file()
            found = False
            for exp in expenses:
                if exp["id"] == exp_id:
                    if "date" in payload: exp["date"] = payload["date"]
                    if "category" in payload: exp["category"] = payload["category"]
                    if "amount" in payload: exp["amount"] = float(payload["amount"])
                    if "note" in payload: exp["note"] = payload["note"]
                    found = True
                    break

            if found:
                write_expenses_to_file(expenses)
                self.send_json(200, {"success": True, "message": "Updated and synced to expenses.txt!"})
            else:
                self.send_json(404, {"success": False, "message": "Expense not found"})
            return

        self.send_json(404, {"error": "Not Found"})

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path.startswith("/api/expenses/"):
            try:
                exp_id = int(path.split("/")[-1])
            except ValueError:
                self.send_json(400, {"success": False, "message": "Invalid ID"})
                return

            expenses = read_expenses_from_file()
            new_expenses = [exp for exp in expenses if exp["id"] != exp_id]
            write_expenses_to_file(new_expenses)
            self.send_json(200, {"success": True, "message": "Expense deleted and synced to expenses.txt!"})
            return

        self.send_json(404, {"error": "Not Found"})

def run_server():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), DynamicExpenseHandler) as httpd:
        print("=" * 65)
        print("  PERSONAL EXPENSE TRACKER - DYNAMIC BACKEND SERVER")
        print("=" * 65)
        print(f"[*] Server running on: http://localhost:{PORT}")
        print(f"[*] Two-way synchronization with: '{EXPENSES_FILE}'")
        print(f"[*] Open in your browser: http://localhost:{PORT}")
        print("=" * 65)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[!] Stopping server...")

if __name__ == "__main__":
    run_server()
