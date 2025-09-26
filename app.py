from flask import Flask, request,render_template
from werkzeug.security import generate_password_hash
from pymongo import MongoClient

app = Flask(__name__)

# def func():
#     return 
client = MongoClient('mongodb://localhost:27017/')
db = client['python_db']
users_collection  = db['users']

@app.route("/")
def auth():
    return render_template("register.html")

@app.route("/register", methods=["POST"])
def reg():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return "username and password are required", 400

    hashed_password = generate_password_hash(password)

    users_collection.insert_one({
        'username': username,
        'password': hashed_password
    })
    return f"user {username} created successfully"



    

if __name__ == "__main__":
    app.run(debug=True)