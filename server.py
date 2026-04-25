import socket  # Built in Python library for network communication
import sys  # Used for clean program exit

HOST = '127.0.0.1'  # Localhost(only this machine can connect)
PORT = 63521  # High number port, no admin rights needed
BUFFER_SIZE = 1024 # How many bytes to read at once (1 kilobyte)

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP/IPv4 socket
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Prevent address already in use error
server_socket.bind((HOST, PORT))  # Claim this address and port
server_socket.listen(1)  # Allow 1 client to wait for connection
print(f"listening on {HOST}:{PORT}...")  # show server has started
conn, addr = server_socket.accept()  # Wait and accept client connection
print(f"Connected by {addr}")  # Show who connected

while True:  # Keep server running until client disconnects
    data = conn.recv(BUFFER_SIZE)  # Wait to receive message from client
    if not data:  # If empty message received
        break  # Client disconnected, exit loop
    print(f"Received from Client: {data.decode('utf-8')}")  # Show message in terminal
    conn.sendall(data)  # Send message back to client

conn.close()  # Close client connection
server_socket.close()  # Close server socket
print("Server shut down.")  # Confirm clean shutdown
