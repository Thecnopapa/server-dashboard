import sys, os, json


from utils import *


# WEB-RELATED IMPORTS
import requests
from flask import Flask, render_template, redirect, request, make_response, session, jsonify, abort, url_for, send_from_directory
from werkzeug.utils import secure_filename
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.exceptions import HTTPException



app = Flask("dashboard")
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1)
app.secret_key = bytes(os.environ["FLASK_KEY"], 'utf-8')


@app.before_request
def _check_limit():
    return check_limit()


@app.route("/static/<folder>/<file>")
def get_static(file, folder=None):
    use(0.01)
    return send_from_directory("static", folder + "/" + file)


@app.route("/style/<file>")
def get_style(file):
    use(0.01)
    return redirect("/static/style/"+secure_filename(file))

@app.route("/scripts/<file>")
def get_script(file):
    use(0.01)
    return redirect("/static/scripts/"+secure_filename(file))


servers = {s.ping(query=False).port:s for s in build_servers()}
print(f" * Servers ready")

@app.get("/")
def main_dashboard():
    #return [repr(s) for s in servers]
    return render_template("dashboard.html", canonical="/", servers=servers)





def main():
    app.run(port=8080, host="0.0.0.0", debug="--debug" in sys.argv) # Not used if run from bash



if __name__ == "__main__":

    main()
