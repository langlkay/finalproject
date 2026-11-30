import os
import json
import uuid
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename


app = Flask(__name__)
app.secret_key = "super_duper_secret_string"

@app.route("/")
def home():
    if 'username' not in session:
        return render_template("login.html")

    artworks= load_art()

    user_artworks = []

    for artwork in artworks:
        if artwork['username'] == session['username']:
            user_artworks.append(artwork)

    if not user_artworks:
        message = "New portfolio, you should add!"
    else:
        message = "Welcome back to your portfolio!"
    
    return render_template("index.html", message=message, artworks=user_artworks)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
           
        username = request.form.get("username")
        session['username'] = username
           
        return redirect(url_for("home"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop('username', None)
    return render_template("login.html")

@app.route("/upload", methods = ["GET", "POST"])
def upload():
    message = "Upload Artwork!"
    artwork = None
    artworks = []

    if request.method == "POST":
       
        artworks = load_art()

        photo = request.files.get("artwork-image")
        title = request.form.get("name")
        medium = request.form.get("medium")
        description = request.form.get("description")

        filename = secure_filename(photo.filename)
        photo.save(os.path.join("static/uploadedArt", filename))

        message = "this is my app"
        artwork = {
            "id": str(uuid.uuid4()),
            "title": title,
            "medium": medium,
            "description": description,
            "photo": filename,
            "username": session['username']
        }
        
        artworks.append(artwork)

        with open("artworks.json", "w") as file:
            json.dump(artworks, file)

        message = "UPLOADED!!"
        return render_template("index.html", message=message, artwork=artwork, artworks=artworks)
    return render_template("form.html", message=message, artwork=artwork, artworks=artworks)

@app.route("/delete/<artwork_id>", methods = ["POST"])
def delete(artwork_id):
    artworks=load_art()

    for artwork in artworks:
        if artwork_id == artwork["id"] and artwork.get("username") == session['username']:
            artworks.remove(artwork)
            break

   
    with open("artworks.json", "w") as file:
        json.dump(artworks, file)

    return render_template("index.html")
    
    

def load_art():
    with open("artworks.json", "r") as file:
        artworks = json.load(file)

    return artworks
