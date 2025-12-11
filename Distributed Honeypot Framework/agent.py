#!/usr/bin/env python3
"""
Honeypot Agent (simple): listens on a port and logs connection metadata to the collector.
Usage:
  python agent.py --listen 5005 --collector http://collector:8000/report --port 2222
"""
import argparse, socket, threading, requests, time, json

def handle_conn(conn, addr, collector, port_name):
    data = {"timestamp": time.time(), "remote": addr[0], "remote_port": addr[1], "port": port_name}
    try:
        requests.post(collector, json=data, timeout=2)
    except Exception:
        pass
    conn.send(b"220 honeypot\r\n")
    try:
        conn.recv(1024)
    except Exception:
        pass
    conn.close()

def start_listener(listen_ip, listen_port, collector, port_name):
    s = socket.socket()
    s.bind((listen_ip, listen_port))
    s.listen(5)
    print(f"[agent] Listening {listen_ip}:{listen_port}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_conn, args=(conn, addr, collector, port_name), daemon=True).start()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--listen", default="0.0.0.0")
    parser.add_argument("--collector", required=True)
    parser.add_argument("--port", type=int, default=2222)
    args = parser.parse_args()
    start_listener(args.listen, args.port, args.collector, args.port)

if __name__ == "__main__":
    main()
