import socket

# create socket
client_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

# connect tot the server
client_socket.connect(('127.0.0.1', 12345))

# send data to server
client_socket.sendall(b"Hello from client...!")

# receive response from the server
data = client_socket.recv(1024)
print(f"server response: {data.decode()}")

# close the socket
client_socket.close()