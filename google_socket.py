import socket
import sys


try:
    print("Creating socket instance...")
    socket_instance = socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM)
    print("Socket instance created successfully...")
except socket.error as err:
    print(f"Failed to create socket instance. Error: {err}")
    sys.exit()

try:
    # get google hostname
    print("Getting google host IP address...")
    host_ip = socket.gethostbyname('www.google.com')
    print(f"Google host IP: {host_ip}")
except socket.gaierror as err:
    print(f"Failed to get host IP. Error: {err}")
    sys.exit()

# connect to the host IP
socket_connection = socket_instance.connect((host_ip, 80))

print(f"Successfully connected to the host IP {socket_connection}")