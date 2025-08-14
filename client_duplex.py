import socket
import threading
import sys


def receive_msg(conn):
    while True:
        data = conn.recv(1024)
        if not data:
            print(f"No data received. Server disconnected.")
            break
        sys.stdout.write(f"\nServer: {data.decode()}\nClient: ")
        sys.stdout.flush()
    conn.close()


def send_msg(conn):
    while True:
        msg = input("Client: ")
        if not msg:
            continue
        conn.sendall(msg.encode())
        if msg.lower == "bye":
            break
    conn.close()

def main():
    client_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
    client_socket.connect((socket.gethostname(), 12345))
    threading.Thread(target=receive_msg, args=(client_socket, ), daemon=True).start()
    send_msg(client_socket)
    client_socket.close()


if __name__ == "__main__":
    main()