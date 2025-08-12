import socket

# create the socket object
# family = socket.AF_INET is IP4
# socket.SOCK_STREAM = TCP protocol
server_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

# bind IP and port
server_socket.bind(('127.0.0.1', 12345))

# maximum number of queued connections
server_socket.listen(5)

print("Server is listening on the address 127.0.0.1:12345....")

# accept the new connection
connection_socket, client_address = server_socket.accept()
print(f"client address: {client_address}")

try:
    while True:
        # receive the message and define limit of 1024 byte
        data = connection_socket.recv(1024)
        if not data:
            break

        print(f"Client message: {data.decode()}")
        server_message = input("Enter the server message: ")

        # send the message
        connection_socket.sendall(server_message.encode())
except KeyboardInterrupt:
    print("Server is shutting down")
finally:
    connection_socket.close()
    server_socket.close()