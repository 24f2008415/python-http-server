
import socket

# Step 1: Create a TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Step 2: Bind the socket to an IP address and port
server_socket.bind(("127.0.0.1", 8080))

# Step 3: Listen for incoming connections
server_socket.listen()

print("HTTP Server running at http://127.0.0.1:8080")
print("Waiting for HTTP requests...")

while True:

    # Step 4: Accept client connection
    client_socket, client_address = server_socket.accept()

    print(f"Connected by: {client_address}")

    # Step 5: Receive HTTP request
    request = client_socket.recv(4096)

    print("\nReceived HTTP Request:")
    print(request.decode())

    # Step 6: Create HTTP response
    response_body = "Hello from my own HTTP Server!"

    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/plain\r\n"
        f"Content-Length: {len(response_body.encode())}\r\n"
        "Connection: close\r\n"
        "\r\n"
        f"{response_body}"
    )

    # Step 7: Send HTTP response
    client_socket.sendall(response.encode())

    # Step 8: Close client connection
    client_socket.close()
