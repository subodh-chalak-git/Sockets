import socket
import threading
import sys


def handle_receive(connection_socket):
    """Receive messages from client"""
    while True:
        try:
            data = connection_socket.recv(bufsize=1024)
            if not data:
                print("\nClient disconnected.")
                break

            # Clear the current input line and display the message
            sys.stdout.write("\nClient: " + data.decode() + "\n")
            sys.stdout.write("Server: ")
            sys.stdout.flush()
        except:
            print("\nError receiving data or client disconnected.")
            break


def handle_send(connection_socket):
    """Send messages to client"""
    while True:
        try:
            msg = input("Server: ")
            connection_socket.sendall(data=msg.encode())
        except:
            print("\nError sending data or client disconnected.")
            break


# Create server socket
server_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
server_socket.bind(('127.0.0.1', 12345))
server_socket.listen(5)

print("Server listening on 127.0.0.1:12345...")
connection_socket, client_address = server_socket.accept()
print(f"Connected by {client_address}")

# Start threads for sending and receiving
threading.Thread(target=handle_receive, args=(connection_socket,), daemon=True).start()
threading.Thread(target=handle_send, args=(connection_socket,), daemon=True).start()

# Keep the main thread alive
try:
    while True:
        pass
except KeyboardInterrupt:
    print("\nServer shutting down.")
    connection_socket.close()
    server_socket.close()