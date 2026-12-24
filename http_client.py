
import socket

# Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to our server
client_socket.connect(("127.0.0.1", 8080))

# Create an HTTP request
request = (
    "GET / HTTP/1.1\r\n"
    "Host: localhost:8080\r\n"
    "Connection: close\r\n"
    "\r\n"
)

# Send HTTP request
client_socket.sendall(request.encode())

# Receive server response
response = client_socket.recv(4096)

print(response.decode())

client_socket.close()
