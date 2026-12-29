import os, sys, json, requests, math
from datetime import datetime



credentials = None

def load_credentials(file=".secure/factorio_credentials.json"):
    global credentials
    credentials = json.load(open(file))

load_credentials()


class FactorioAPI():
    api="https://multiplayer.factorio.com"
    def __init__(self, server_id):
        self.server_id=server_id

    def _get_all(self, path="/get-games"):
        url = f"{self.api}{path}?username={credentials['username']}&token={credentials['token']}"

        data = requests.get(url).json()
        server_data = None
        for s in data:
            if s["server_id"] == self.server_id:
                server_data = s
                break
        if server_data is None:
            raise self.ServerNotFound()
        print(server_data)
        return server_data




    class StatusAnswer():
        class Version():
            def __init__(self, data):
                self.name = data["application_version"]["game_version"]
        class Players():
            def __init__(self, data):
                self.max = data["max_players"]
                if int(self.max) == 0:
                    self.max = "--"

                self.online = "?"
                self.list = []
        def __init__(self, data):
            self.data = data
            self.players = self.Players(self.data)
            self.version = self.Version(self.data)

    def query(self):
        pass

    def ping(self):
        pass

    def status(self):
        all_data = self._get_all()
        status = self.StatusAnswer(all_data)
        return status


class FactorioServer():
    type = "factorio"
    def __init__(self, port=34197, data=None):
        if data is None:
            data = {}
        self.data = data
        if self.data.get("address", None) is None:
            self.data["address"] = os.environ.get("SERVER_ADDRESS", "127.0.0.1")
        self.online = False
        self.data["status"] = "offline"
        if self.data.get("name", None) is None:
            self.data["name"] = "Factorio Server"
        self.data["motd"] = self.data["name"]
        self.port = port

        self.server = FactorioAPI(f"{self.data['id']}")

    def __repr__(self):
        return f"<{self.__class__.__name__}:{self.data['address']}:{self.port} {'ONLINE' if self.online else 'OFFLINE'}>"


    def ping(self, query=True):
        print(f" * Pinging: {self}")
        self.data["timestamp"] = math.floor(datetime.utcnow().timestamp())


        print(" * Fetching status...")
        try:
            status = self.server.status()
            self.online = True
            self.data["status"] = "online"
            self.data["num_players"] = status.players.online
            self.data["max_players"] = status.players.max
            self.data["version"] = status.version.name
            print(f" * Status: {self.data.get('num_players', '?')}/{self.data.get('num_players', '?')} online ({self.data.get('version')})")
        except (TimeoutError, ConnectionRefusedError) as e:
            print(" * Status failed:", e)
            self.online = False
            self.data["status"] = "offline"

        if query:
            print(" * Querying server...")
            try:
                q = self.server.query()
                self.data["motd"] = q.motd.to_plain()
                self.data["motd_html"] = q.motd.to_html()
                self.data["loader"] = q.software.brand
                self.data["loader_version"] = q.software.version
                self.data["player_list"] = q.players.list
                print(f" * Server: {self.data.get('motd', 'Unknown')} ({self.data.get('loader', 'unk')}-v{self.data.get('loader_version', '?')})")
            except (TimeoutError, ConnectionRefusedError) as e:
               print(" * Query failed:", e)

        return self




