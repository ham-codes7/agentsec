"""TCP echo server: sends back every byte it receives.

Stage 0 lab. Run with: python3 stage0/echo_server.py
"""
import socket

HOST = "127.0.0.1"  # loopback only: unreachable from other machines
PORT = 5050         # >1023: low ports are reserved for well-known services


def make_listener(host: str, port: int) -> socket.socket:
    """Return a TCP socket that is bound to (host, port) and listening."""
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((host, port))
    srv.listen()
    return srv


def handle_client(conn: socket.socket, addr: tuple) -> None:
    """Echo bytes back to one client until it closes the connection."""
    print(f"[+] connected: {addr[0]}:{addr[1]}")
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:  # b"" means the peer closed its sending side
                break
            print(f"    recv {len(data)} bytes: {data!r}")
            conn.sendall(data)
    print(f"[-] closed: {addr[0]}:{addr[1]}")


def main() -> None:
    with make_listener(HOST, PORT) as srv:
        print(f"listening on {HOST}:{PORT} (Ctrl+C to stop)")
        while True:
            conn, addr = srv.accept()  # blocks until a client is queued
            handle_client(conn, addr)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nshutting down")
