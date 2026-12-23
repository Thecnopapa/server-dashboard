import sys, os, json


from utils import *


# WEB-RELATED IMPORTS
from flask import Flask, render_template, redirect, request, make_response, session, jsonify, abort
import requests
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.exceptions import HTTPException



app = Flask("dashboard")
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1)
app.secret_key = bytes(os.environ["FLASK_KEY"], 'utf-8')



@app.get("/")
def main_dashboard():
    servers = build_servers()
    #return [repr(s) for s in servers]
    return render_template("dashboard.html")





def main():
    app.run(port=8080, host="0.0.0.0", debug="--debug" in sys.argv) # Not used if run from bash



if __name__ == "__main__":

    main()
