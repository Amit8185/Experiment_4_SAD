# vulnerable.py

# Example of a hardcoded password (Semgrep will catch this)
password = "1234"

def login(user, pwd):
    if user == "admin" and pwd == password:
        return "Access granted"
    return "Access denied"
