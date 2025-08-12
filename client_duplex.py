import socket
import threading
import sys


def handle_receive(client_socket):
    """Receive messages from server"""
    while True:
        try:
            data = client_socket.recv(bufsize=1024)
            if not data:
                print("\nServer disconnected.")
                break

            # Clear the current input line and display the message
            sys.stdout.write("\nServer: " + data.decode() + "\n")
            sys.stdout.write("Client: ")
            sys.stdout.flush()
        except:
            print("\nError receiving data or server disconnected.")
            break


def handle_send(client_socket):
    """Send messages to server"""
    while True:
        try:
            msg = input("Client: ")
            client_socket.sendall(data=msg.encode())
        except:
            print("\nError sending data or server disconnected.")
            break


# Create client socket
client_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 12345))

# Start threads for sending and receiving
threading.Thread(target=handle_receive, args=(client_socket,), daemon=True).start()
threading.Thread(target=handle_send, args=(client_socket,), daemon=True).start()

# Keep main thread alive
try:
    while True:
        pass
except KeyboardInterrupt:
    print("\nClient shutting down.")
    client_socket.close()