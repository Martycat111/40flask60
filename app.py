import flask
from flask import Flask, render_template, send_file
import os, json

app = Flask(__name__)

# 404 first and foremost
@app.errorhandler(404)
def not_found(e):
    return render_template("404.html")


@app.route("/")
def index():
    folder = "img/button"
    buttons = [ f.path for f in os.scandir(folder) if f.is_file() ]
    return render_template("index.html", 
                           style="styles.css",
                           buttons=buttons,
                           buttons_len=len(buttons))

@app.route('/img/<path:path>')
def image(path):
    return send_file("img/" + path, mimetype='image/png')

@app.route('/devices')
def favDevices():
    with open("devicelist.json") as d:
            Json = d.read()
            data = json.loads(Json)
    return render_template("devices.html",
                           style="devices.css",
                           device_names=data["device_names"], 
                           device_brands=data["device_brands"],
                           device_years=data["device_years"],
                           device_images=data["device_images"],
                           device_reviews=data["device_reviews"],
                           device_links=data["device_links"],
                           len=len(data["device_names"]))


@app.route('/rummage')
def rummageDevices():
    with open("devicelist.json") as d:
            Json = d.read()
            data = json.loads(Json)
    return render_template("rummage.html",
                           style="rummage.css",
                           device_names=data["device_names"], 
                           device_brands=data["device_brands"],
                           device_years=data["device_years"],
                           device_images=data["device_images"],
                           device_reviews=data["device_reviews"],
                           len=len(data["device_names"]))

@app.route('/Games')
def gamespage():
    folder = "games"
    subfolders = [ f.path for f in os.scandir(folder) if f.is_dir() ]
    with open("games/gamelist.txt") as g:
        Json = g.read()
        data = json.loads(Json)
    return render_template("games.html", 
                           games=subfolders, 
                           names=data["names"], 
                           gamelength=len(subfolders))

@app.route('/games/<path:path>')
def gamepage(path):
    return send_file("games/" + path)


if __name__ == "__main__":
    app.run()