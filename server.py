
import socket

# Step 1: Create a socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Step 2: Bind the socket
server_socket.bind(("127.0.0.1", 8080))

# Step 3: Start listening
server_socket.listen()

print("Server is running on http://127.0.0.1:8080")
print("Waiting for connections...")

# Step 4: Keep the server running
while True:
    pass
