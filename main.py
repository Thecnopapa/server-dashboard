import sys, os, json
from datetime import datetime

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


servers = None
def reload_servers():
    global servers
    servers = build_servers()
    [s.ping(query=False) for s in servers.values()]
    print(f" * Servers Reloaded")

reload_servers()


@app.get("/")
def main_dashboard():
    use(0.1)
    #return [repr(s) for s in servers]
    return render_template("dashboard.html", canonical="/", servers=servers, timestamp=datetime.now())

@app.post("/dashboard/refresh/<address>/<port>")
@app.post("/dashboard/refresh/<port>")
def refresh(port="all", address="default"):
    use(0.1)
    print(" * Refreshing...")
    global servers
    if address == "default":
        address = os.environ.get("SERVER_ADDRESS", "127.0.0.1")
    if port == "all":
        [s.ping() for s in servers.values()]
        return json.dumps({port:s.data for port, s in servers.items()})
    elif port == "reload":
        reload_servers()
        return "Servers Reloaded", 200
    else:
        port = int(port)
        servers[port].ping()
        return json.dumps(servers[port].data)




def main():
    app.run(port=8001, host="0.0.0.0", debug="--debug" in sys.argv) # Not used if run from bash



if __name__ == "__main__":

    main()
