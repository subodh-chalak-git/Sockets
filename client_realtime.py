import socket

# create socket
client_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)

# connect tot the server
client_socket.connect(('127.0.0.1', 12345))


try:
    while True:
        client_message = input("Enter the client message: ")
        client_socket.sendall(client_message.encode())

        # receive the data from server and limit the message size to 1024
        server_data = client_socket.recv(1024)
        if not server_data:
            break

        print(f"Server message: {server_data.decode()}")
except KeyboardInterrupt:
    print("Closing the connection....")
finally:
    client_socket.close()