import os
import subprocess
import hashlib
import yaml
import urllib.request

# --- exposed secrets (detect-secrets should catch these) ---
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
API_SECRET_KEY = "q8V3nR7pL2fJ9wZ4tK6xC1mB0vN5hG8s"
password = "hunter2"


def run_user_command(user_input):
    # command injection - shell=True with untrusted input
    subprocess.call(user_input, shell=True)


def weak_hash(data):
    # weak/broken hash algorithm used for "security"
    return hashlib.md5(data.encode()).hexdigest()


def build_query(table, user_id):
    # SQL injection via string formatting
    query = "SELECT * FROM %s WHERE id = '%s'" % (table, user_id)
    return query


def load_config(path):
    # unsafe deserialization - arbitrary object instantiation
    with open(path) as f:
        return yaml.load(f.read())  # missing Loader=yaml.SafeLoader


def evaluate_expression(expr):
    # arbitrary code execution
    return eval(expr)


def fetch_url(url):
    # unsafe URL scheme, no allow-list
    return urllib.request.urlopen(url).read()


def start_server():
    from flask import Flask
    app = Flask(__name__)
    # binds to all interfaces + debug mode exposes the interactive debugger
    app.run(host="0.0.0.0", debug=True)


if __name__ == "__main__":
    os.system("echo test")  # direct os.system use, flagged separately from subprocess