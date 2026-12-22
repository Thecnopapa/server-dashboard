import mcserver







def ping_mc_server():



class MCServer():
    def __init__(self, port=25565, address=None):
        if address is None:
            address = os.environ("SERVER_ADDRESS", "127.0.0.1")
            server =

        self.status = None
        self.ping = None
        self.query = None

        self.server = JavaServer.lookup(f"{address}:{port}")


    def ping(self):
        self.status = server.status()
        self.data["num_players"] = self.players.online
        self.data["max_players"] = self.players.max
        self.data["version"] = self.status.version.name
        self.data["ms"] = server.ping()
        self.query = server.query()
        self.data["motd"] = self.query.motd.to_plain()
        self.data["motd_html"] = self.query.motd.to_html()
        self.data["loader"] = self.query.software.brand
        self.data["loader_version"] = self.query.software.version



