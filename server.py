
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(("127.0.0.1", 8080))

server_socket.listen()

print("Server is running on http://127.0.0.1:8080")
print("Waiting for connections...")

while True:
    client_socket, client_address = server_socket.accept()

    print(f"Connected by: {client_address}")

    # Receive message from client
    message = client_socket.recv(1024)

    print("Client says:", message.decode())

    # Send response to client
    response = "Hello from Python Server!"

    client_socket.send(response.encode())

    client_socket.close()
