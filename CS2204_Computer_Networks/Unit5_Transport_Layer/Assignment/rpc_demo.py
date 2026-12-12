"""RPC demo for CS2204 Unit 5: an XML-RPC server and client over TCP on loopback.

The client calls lookup_user() as if it were a local function; the RPC layer
marshals the arguments into an HTTP POST, sends it over a TCP connection, and
unmarshals the reply.
"""
import sys
import threading
import time
from xmlrpc.client import ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

USERS = {"amina": {"site": "remote-office", "ipv4": "10.20.1.25", "ipv6": "2001:db8:b:1::25"}}


def lookup_user(name):
    return USERS.get(name, {})


def serve():
    srv = SimpleXMLRPCServer(("127.0.0.1", 8000), logRequests=False)
    srv.register_function(lookup_user)
    srv.serve_forever()


if __name__ == "__main__":
    threading.Thread(target=serve, daemon=True).start()
    time.sleep(1)
    directory = ServerProxy("http://127.0.0.1:8000/")
    result = directory.lookup_user("amina")      # looks like a local call
    print("RPC result:", result)
    sys.exit(0)
