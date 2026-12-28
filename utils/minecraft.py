import os, sys, math
from datetime import datetime, timezone
import mcstatus
from mcstatus import JavaServer



class MCServer():
    type = "minecraft"
    def __init__(self, port=25565, address=None, name=None):
        if address is None:
            address = os.environ.get("SERVER_ADDRESS", "127.0.0.1")
        self.data={}
        self.online = False
        self.data["status"] = "offline"
        self.data["motd"] = name
        self.address = address
        self.port = port

        self.server = JavaServer.lookup(f"{self.address}:{self.port}")

    def __repr__(self):
        return f"<{self.__class__.__name__}:{self.address}:{self.port} {'ONLINE' if self.online else 'OFFLINE'}>"

    def ping(self, query=True):
        print(" * Pinging...")
        self.data["timestamp"] = math.floor(datetime.utcnow().timestamp())
        try:
            self.data["ms"] = f"{self.server.ping():3.0f}"
            print(f" * Ping: {self.data.get('ms', "--   ")}ms")
            self.online = True
            self.data["status"] = "online"
        except (TimeoutError, ConnectionRefusedError, OSError) as e:
            print(" * Server offline:", e)
            self.online = False
            self.data["status"] = "offline"



        print(" * Fetching status...")
        try:
            status = self.server.status()
            self.data["num_players"] = status.players.online
            self.data["max_players"] = status.players.max
            self.data["version"] = status.version.name
            print(f" * Status: {self.data.get('num_players', '?')}/{self.data.get('num_players', '?')} online ({self.data.get('version')})")
        except (TimeoutError, ConnectionRefusedError) as e:
            print(" * Status failed:", e)
        if query:
            print(" * Querying server...")
            try:
                q = self.server.query()
                self.data["motd"] = q.motd.to_plain()
                self.data["motd_html"] = q.motd.to_html()
                self.data["loader"] = q.software.brand
                self.data["loader_version"] = q.software.version
                print(f" * Server: {self.data.get('motd', 'Unknown')} ({self.data.get('loader', 'unk')}-v{self.data.get('loader_version', '?')})")
            except (TimeoutError, ConnectionRefusedError) as e:
               print(" * Query failed:", e)

        return self


if __name__ == "__main__":
    server = MCServer(port=25555, address="192.168.1.35")
    print(server)
    print(server.ping())




