#!/usr/bin/env python3
"""Reconstructed one-connection TCP test; run server and client in separate guests."""
import argparse, socket
p = argparse.ArgumentParser()
sub = p.add_subparsers(dest="mode", required=True)
s = sub.add_parser("server"); s.add_argument("--bind", default="0.0.0.0"); s.add_argument("--port", type=int, default=8080)
c = sub.add_parser("client"); c.add_argument("host"); c.add_argument("--port", type=int, default=8080)
a = p.parse_args()
if a.mode == "server":
    with socket.socket() as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((a.bind, a.port))
        srv.listen(1)
        print(f"Listening on {a.bind}:{a.port}", flush=True)
        conn, peer = srv.accept()
        with conn:
            print(f"Connected from {peer}", flush=True)
            conn.sendall(b"TCP test successful\n")
else:
    with socket.create_connection((a.host, a.port), timeout=10) as sock:
        print(sock.recv(1024).decode().strip())