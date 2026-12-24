
import socket

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(("127.0.0.1", 8080))

# Send message
message = "Hello from Python Client!"

client_socket.send(message.encode())

# Receive response
response = client_socket.recv(1024)

print("Server says:", response.decode())

# Close connection
client_socket.close()
