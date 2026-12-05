
from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to WebGuard</h1>
    <p>Web Application Security Testing</p>
    <a href="/login">Login</a><br>
    <a href="/search">Search</a>
    """

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "demo" and password == "demo123":
            return "Login successful!"

        return "Invalid credentials", 401

    return """
    <h2>Login Page</h2>

    <form method="POST">
        <input name="username" placeholder="Username"><br><br>
        <input name="password" type="password" placeholder="Password"><br><br>
        <button type="submit">Login</button>
    </form>
    """

@app.route("/search", methods=["GET", "POST"])
def search():

    query = request.values.get("q", "")

    return render_template_string("""
        <h2>Search Page</h2>

        <form method="GET">
            <input name="q" placeholder="Search here">
            <button type="submit">Search</button>
        </form>

        <p>Search result: {{ query }}</p>
    """, query=query)
