import os, sys
import mcstatus

from mcstatus import JavaServer



class MCServer():
    def __init__(self, port=25565, address=None):
        if address is None:
            address = os.environ.get("SERVER_ADDRESS", "127.0.0.1")

        self.address = address
        self.port = port
        self.data={}
        self.server = JavaServer.lookup(f"{self.address}:{self.port}")

    def __repr__(self):
        return f"<{self.__class__.__name__}:{self.address}:{self.port}>"

    def ping(self):
        print(" * Pinging...")
        try:
            self.data["ms"] = self.server.ping()
            print(f" * Ping: {self.data.get('ms', 999.):3.0f}ms")
        except TimeoutError:
            print(" * Server offline")

        print(" * Fetching status...")
        try:
            status = self.server.status()
            self.data["num_players"] = status.players.online
            self.data["max_players"] = status.players.max
            self.data["version"] = status.version.name
            print(f" * Status: {self.data.get('num_players', '?')}/{self.data.get('num_players', '?')} online ({self.data.get('version')})")
        except TimeoutError:
            print(" * Status timed out")

        print(" * Querying server...")
        try:
            query = self.server.query()
            self.data["motd"] = query.motd.to_plain()
            self.data["motd_html"] = query.motd.to_html()
            self.data["loader"] = query.software.brand
            self.data["loader_version"] = query.software.version
            print(f" * Server: {self.data.get('motd', 'Unknown')} ({self.data.get('loader', 'unk')}-v{self.data.get('loader_version', '?')})")
        except TimeoutError:
           print(" * Query failed")

        return self


if __name__ == "__main__":
    server = MCServer(port=25555, address="192.168.1.35")
    print(server)
    print(server.ping())




