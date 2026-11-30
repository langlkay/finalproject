import os
import json
import uuid
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename


app = Flask(__name__)

@app.route("/")
def home():
    message = "My Portfolio"
    artworks = load_art()
    return render_template("index.html", message=message, artworks=artworks)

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
            "photo": filename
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
        if artwork_id == artwork["id"]:
            artworks.remove(artwork)
            break

    message="Deleted"
    with open("artworks.json", "w") as file:
        json.dump(artworks, file)

    return redirect(url_for("home"))
    
    

def load_art():
    with open("artworks.json", "r") as file:
        artworks = json.load(file)

    return artworks
