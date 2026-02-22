"""
client.py - TCP Socket Client 
Description: Accepts an integer from the user, connects to the server,
             sends the client name and integer, receives the server's reply,
             and displays all values along with their sum.
"""

import socket  # The built-in Python library for networking

# CLIENT CONFIGURATION
CLIENT_NAME  = "Fadl"                     #this can chane to any name 
SERVER_HOST  = "127.0.0.1"               # Server IP address (127.0.0.1 = your own machine)
SERVER_PORT  = 6000                       # Must match the port the server is listening on
BUFFER_SIZE  = 1024                       # Max bytes to receive in one chunk


def start_client():
    """
    Gets a number from the user, opens a TCP connection to the server,
    sends the client name and number, reads the server's reply, and displays results.
    """

    # STEP 1: Get a valid integer from the user 
    while True:
        try:
            user_input = input("Enter an integer between 1 and 100: ")
            client_number = int(user_input)

            # Validate the range
            if 1 <= client_number <= 100:
                break  # Valid input, exit the loop
            else:
                print("   Number must be between 1 and 100. Try again.")
        except ValueError:
            print("   That's not a valid integer. Try again.")

    print(f"\n[CLIENT] '{CLIENT_NAME}' — number entered: {client_number}")

    #  STEP 2: Create a TCP socket 
    # AF_INET    = IPv4 addressing
    # SOCK_STREAM = TCP (reliable, connection-based)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print(f"[CLIENT] Socket created successfully.")

    try:
        #  STEP 3: Connect to the server 
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"[CLIENT] Connected to server at {SERVER_HOST}:{SERVER_PORT}")

        #  STEP 4: Build and send the message 
        # Format: "Client Name|client_number"  (pipe | is our separator)
        message = f"{CLIENT_NAME}|{client_number}"
        client_socket.send(message.encode("utf-8"))
        print(f"[CLIENT] Message sent to server: '{message}'")

        #  STEP 5: Wait for and receive the server's reply 
        raw_reply = client_socket.recv(BUFFER_SIZE).decode("utf-8")
        print(f"[CLIENT] Raw reply received: '{raw_reply}'")

        #  STEP 6: Parse the server's reply 
        # Format: "Server Name|server_number"
        parts         = raw_reply.split("|")
        server_name   = parts[0]       # e.g. "Server of Jane Doe"
        server_number = int(parts[1])  # e.g. 42

        #  STEP 7: Display all required information 
        total = client_number + server_number
        print(f"\n[CLIENT] ── Final Results ──────────────────────────────")
        print(f"[CLIENT] Client's name   : {CLIENT_NAME}")
        print(f"[CLIENT] Server's name   : {server_name}")
        print(f"[CLIENT] Client's number : {client_number}")
        print(f"[CLIENT] Server's number : {server_number}")
        print(f"[CLIENT] Sum             : {total}")
        print(f"[CLIENT] ────────────────────────────────────────────────\n")

    except ConnectionRefusedError:
        # This happens if the server isn't running when the client tries to connect
        print(f"[CLIENT] ERROR: Could not connect to server at {SERVER_HOST}:{SERVER_PORT}.")
        print(f"[CLIENT] Make sure the server is running first!")

    except Exception as e:
        print(f"[CLIENT] Unexpected error: {e}")

    finally:
        # STEP 8: Always close the socket when done 
        client_socket.close()
        print(f"[CLIENT] Socket closed. Client terminating.")



# lets run our code !

if __name__ == "__main__":
    start_client()