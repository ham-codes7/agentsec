"""TCP echo client: sends "hello" then "world", prints what comes back.

Start the server first, then: python3 stage0/echo_client.py [--pause]
"""
import socket
import sys
import time

HOST = "127.0.0.1"
PORT = 5050


def main() -> None:
    pause = "--pause" in sys.argv  # sleep between sends to split them
    with socket.create_connection((HOST, PORT)) as sock:
        sock.sendall(b"hello")
        if pause:
            time.sleep(0.5)
        sock.sendall(b"world")
        sock.shutdown(socket.SHUT_WR)  # "I'm done sending" -> server gets b""
        while chunk := sock.recv(1024):
            print(f"got {len(chunk)} bytes: {chunk!r}")


if __name__ == "__main__":
    main()
