import datetime
from flask import session, request

origin = datetime.datetime.now()
usage_ips = {}
def check_limit(max_reqs=10, seconds=10):
    #print("* Checking limit (session):")
    #print(session)
    now = (datetime.datetime.now() - origin).total_seconds()
    #print("Now: ", now)
    usage = 0
    window = now
    if "usage" in session:
        usage = session["usage"]
    if "window" in session:
        window = session["window"]
    #window = session["window"]
    delta = now - window
    #print(" - Delta: ", delta)
    if delta >= seconds or delta < 0:
        pass
    #    window = now
    #    session["window"] = window
    #    usage = 0
    #    session["usage"] = usage
    #    print(" - Window renewed, delta: ", delta)

    #print(" - Window: ", window)
    #print(" - Usage: ", usage)
    elif usage > max_reqs:
        print(" - Usage exceded: ", usage)
        abort(492)
    else:
        pass

def use(amount=1.0):
    #print("* Checking limit (local):")
    global usage_ips
    if "usage" not in session:
        session["usage"] = 0
        #print(" - Usage not in session")
    req_ip = request.remote_addr
    #print(" - Request IP: ", req_ip)
    now = (datetime.datetime.now() - origin).total_seconds()

    if req_ip in usage_ips.keys():
        delta = now - usage_ips[req_ip]["window"]
        #print(" - Delta: ", delta)
        usage_ips[req_ip]["usage"] += amount
        usage_ips[req_ip]["delta"] = delta
        if delta < 0 or delta >= 10:
            usage_ips[req_ip]["window"] = now
            usage_ips[req_ip]["usage"] = amount
    else:
        #print(" - IP not in dict")
        usage_ips[req_ip] = dict(window=now, usage = amount, delta=0)
    session["usage"] = usage_ips[req_ip]["usage"]
    session["window"] = usage_ips[req_ip]["window"]
    #print(" - Window: ", usage_ips[req_ip]["window"])
    #print(" - Usage: ", usage_ips[req_ip]["usage"])
    if usage_ips[req_ip]["usage"] >= 10:
        abort(429)
        raise Exception("Usage exceded")

    if len(usage_ips.keys()) >100:
        usage_ips = {}
    try:
        #print("IP:", req_ip, "Using:", amount, "Total:", usage_ips[req_ip]["usage"], "Delta:", usage_ips[req_ip]["delta"])
        pass
    except:
        #print("IP:", req_ip, "error checking IP")
        abort(418)

    #session["usage"] += amount

    #print(request.path)