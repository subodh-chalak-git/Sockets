import socket
import threading
import sys


def receive_msg(conn):
    print(f"Running receive msg")
    while True:
        data = conn.recv(1024)
        if not data:
            print(f"No data received. Closing the connection.")
            break
        sys.stdout.write(f"\nClient: {data.decode()}\nServer: ")
        sys.stdout.flush()
    conn.close()


def send_msg(conn):
    print(f"Running send msg")
    while True:
        msg = input("Server: ")
        if not msg:
            continue
        conn.sendall(msg.encode())
        if msg.lower() == 'bye':
            break
    conn.close()


def main():
    print(f"Running main")
    server_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
    print("socket created...")
    server_socket.bind((socket.gethostname(), 12345))
    print(f"socket is bind")
    server_socket.listen(2)
    print(f"server is listening")
    connection, address = server_socket.accept()
    print(f"connection accepted for address: {address}")
    threading.Thread(target=receive_msg, args=(connection, ), daemon=True).start()
    send_msg(connection)
    connection.close()
    server_socket.close()

if __name__ == "__main__":
    main()
