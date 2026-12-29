import os, sys, json

from .minecraft import MCServer
from .factorio import FactorioServer



def parse_ports(file="data/servers.json"):
    ports = json.load(open(file))
    ports = {int(p):s for p, s in ports.items()}
    # ports = [s.split("#")[0].strip() if "#" in s else s.strip() for s in open(file).read().split("\n")]
    # ports = [{"port":int(s.split()[0]), "type":s.split()[1], "name":s.split()[2]} for s in ports if s != ""]
    return ports

def build_servers(ports=None):
    if ports is None:
        ports = parse_ports()
    servers={}
    for port, data in ports.items():
        if data.get("type", None) == "minecraft":
            server = MCServer(port=port, data=data)
            servers[port] = server
        elif data.get("type", None) == "factorio":
            server = FactorioServer(port=port, data=data)
            servers[port] = server

    return servers
