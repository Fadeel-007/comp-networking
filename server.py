"""
server.py - TCP Socket Server 
Description: Waits for client connections, exchanges name and integer values,
             and shuts down peacefully  if an out-of-range integer is received !.
"""

import socket  # The built-in Python library for networking


# SERVER CONFIGURATION

SERVER_NAME   = "Server of Fadl"  # Change this to your own name
SERVER_PORT   = 6000                        # Port number > 5000 as required
SERVER_NUMBER = 42                          # The server always picks this number (1–100)
BUFFER_SIZE   = 1024                        # Max bytes to receive in one chunk


def start_server():
    """
    Creates a TCP server socket, binds it to a port, listens for clients,
    handles each incoming connection, and shuts down if out-of-range input arrives.
    """

    # Step 1: Create a TCP socket
    # AF_INET  = IPv4 addressing
    # SOCK_STREAM = TCP (reliable, connection-based)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print(f"[SERVER] Socket created successfully.")

    # Step 2: This option lets us reuse the port immediately after the server stops.
    # Without it, you might get "Address already in use" errors when restarting quickly.
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Step 3: Bind the socket to all available network interfaces on our chosen port
    server_socket.bind(("", SERVER_PORT))
    print(f"[SERVER] Socket bound to port {SERVER_PORT}.")

    # Step 4: Start listening for incoming connections (queue up to 3 waiting clients)
    server_socket.listen(3)
    print(f"[SERVER] '{SERVER_NAME}' is now listening on port {SERVER_PORT}...")
    print(f"[SERVER] Waiting for a client to connect...\n")

    # Step 5: Keep accepting clients in a loop
    while True:
        # accept() blocks (waits) until a client connects.
        # It returns a NEW socket for this specific client, and the client's address.
        client_socket, client_address = server_socket.accept()
        print(f"[SERVER] Connection accepted from {client_address}")

        try:
            # RECEIVE message from client 
            # The client sends: "Client Name|42"  (name and number separated by |)
            raw_message = client_socket.recv(BUFFER_SIZE).decode("utf-8")
            print(f"[SERVER] Raw message received: '{raw_message}'")

            # PARSE the message 
            parts = raw_message.split("|")
            client_name   = parts[0]          # e.g. "Client of Fadl "
            client_number = int(parts[1])     # e.g. 37

            # CHECK if the received number is out of range 
            if client_number < 1 or client_number > 100:
                print(f"[SERVER] Received out-of-range value ({client_number}). Shutting down.")
                client_socket.close()   # Close the client connection first
                server_socket.close()  # Close the server socket cleanly
                print(f"[SERVER] All sockets closed.  bye bye!")
                return  

            # DISPLAY information as required by the assignment
            print(f"\n[SERVER] ── Displaying Names ──────────────────────────")
            print(f"[SERVER] Client's name : {client_name}")
            print(f"[SERVER] Server's name : {SERVER_NAME}")
            print(f"[SERVER] ── Displaying Numbers & Sum ─────────────────")
            print(f"[SERVER] Client's number : {client_number}")
            print(f"[SERVER] Server's number : {SERVER_NUMBER}")
            print(f"[SERVER] Sum             : {client_number + SERVER_NUMBER}")
            print(f"[SERVER] ────────────────────────────────────────────\n")

            # SEND reply back to the client 
            # Format: "Server Name|server_number"
            reply = f"{SERVER_NAME}|{SERVER_NUMBER}"
            client_socket.send(reply.encode("utf-8"))
            print(f"[SERVER] Reply sent to client: '{reply}'")

        except Exception as e:
            # Catch any unexpected errors so the server doesn't crash silently
            print(f"[SERVER] Error handling client: {e}")

        finally:
            # Always close the client socket when done with this connection
            client_socket.close()
            print(f"[SERVER] Client socket closed. Waiting for next connection...\n")


# les run our code !
if __name__ == "__main__":
    start_server()