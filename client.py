import socket  # Built in Python library for network communication
import sys  # Used for clean program exit

HOST ='127.0.0.1'  # Must match server address exactly
PORT = 63521  # Must match server port exactly
BUFFER_SIZE = 1024  # How many bytes to read at once

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP/IPv4 socket
client_socket.connect((HOST, PORT))  # Connect to the server
print(f"Connected to server at {HOST}:{PORT}")  # Confirm connection

while True:  # Keep running until user types quit
    message = input("You: ")  # Get message from user
    if message.lower() == 'quit':  # Check if user wants to exit
        break  # Exit the loop
    client_socket.sendall(message.encode('utf-8'))  # Send message to server
    data = client_socket.recv(BUFFER_SIZE)  # Wait for server response
    print(f"Server: {data.decode('utf-8')}")  # Show server response

client_socket.close()  # Close the connection 
print("Disconnected from server.")  # Confirm clean disconnection
