from flask import Flask, request, jsonify, render_template, redirect, url_for,session
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app) 
app.secret_key = '9f3e6bf9d7b75a1b67dc3b5a1c1f7e42'  # Random example key
 # Allow cross-origin requests (optional if needed)

# MySQL Configuration
db = mysql.connector.connect(
    host="localhost",       # Replace with your database host
    user="root",            # Replace with your MySQL username
    password="1234",        # Replace with your MySQL password
    database="cricket_events_db"  # Replace with your database name
)
cursor = db.cursor()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/previous_scores")
def previous_scores():
    return render_template("previous_scores.html")

@app.route("/previous_scores", methods=["GET"])
def fetch_previous_scores():
    try:
        # Fetch matches from the database
        query = "SELECT match_date, team1, team2, score_team1, score_team2, winner FROM matches"
        cursor.execute(query)
        matches = cursor.fetchall()

        # Format the data as a list of dictionaries
        results = []
        for match in matches:
            results.append({
                "match_date": match[0],
                "team1": match[1],
                "team2": match[2],
                "score_team1": match[3],
                "score_team2": match[4],
                "winner": match[5]
            })

        # Return JSON response
        return jsonify({"status": "success", "matches": results})

    except Exception as e:
        print("Error fetching match scores:", e)
        return jsonify({"status": "error", "message": "Failed to fetch match scores"}), 500
    

@app.route("/events")
def events():
    return render_template("events.html")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Get form data
        email = request.form["email"]
        password = request.form["password"]
        
        # Check credentials against the database
        query = "SELECT name FROM users WHERE email = %s AND password = %s"
        cursor.execute(query, (email, password))
        user = cursor.fetchone()
        
        if user:
            # Login successful
            name = user[0]  # Extract the name field from the fetched record
            return render_template("dashboard.html", name=name)
        else:
            # Invalid credentials
            error_message = "Invalid email or password. Please try again."
            return render_template("login.html", error=error_message)
    
    # Render login page for GET requests
    return render_template("login.html")



@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # Get form data
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        try:
            # Save user data to the database
            cursor.execute("""
                INSERT INTO users (name, email, password)
                VALUES (%s, %s, %s)
            """, (name, email, password))
            db.commit()
            print(f"User registered: Name: {name}, Email: {email}")
            
            # Redirect to the login page after successful registration
            return redirect(url_for("login"))
        except Exception as e:
            db.rollback()
            print(f"Error registering user: {e}")
            return "Error registering user, please try again.", 500

    return render_template("register.html")
@app.route("/logout")
def logout():
    # Remove the user session or logout logic here
    session.pop('user_id', None)  # Example session management
    return render_template('logout.html')
@app.route('/bookings', methods=['POST'])
def book_tickets():
    try:
        # Get JSON data from the request
        data = request.get_json()
        match_name = data['match_name']
        name = data['name']
        email = data['email']
        tickets = int(data['tickets'])

        # Insert data into the 'bookings' table
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO bookings (match_name, name, email, tickets)
            VALUES (%s, %s, %s, %s)
        """, (match_name, name, email, tickets))
        db.commit()
        cursor.close()

        return jsonify({'status': 'success', 'message': 'Booking successful!'}), 200

    except Exception as e:
        print("Error:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500

# Run the Flask App
if __name__ == "__main__":
    app.run(debug=True)
