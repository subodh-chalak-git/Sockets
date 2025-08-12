import socket

server_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

# bind IP and port
server_socket.bind(('127.0.0.1', 12345))

# maximum number of queued connections
server_socket.listen(5)

print("Server is listening on the address 127.0.0.1:12345....")

# accept the new connection
connection_socket, client_address = server_socket.accept()

print(f"connection_socket: {connection_socket}")
print(f"client address: {client_address}")


#  receive data from the client
data = connection_socket.recv(1024)
print(f"client data: {data.decode()}")


# send response to the client
connection_socket.sendall(b"Hello from the server")

# close the connection and socket
connection_socket.close()
server_socket.close()