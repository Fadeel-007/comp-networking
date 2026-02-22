**Computer Networks — TCP Client/Server in Python**

## 📋 Overview

This project implements a TCP client and server using Python's built-in `socket` library. The client accepts an integer from the user, sends it along with a name string to the server, and the server replies with its own name and integer. Both sides display the values and compute their sum.

## 📁 File Structure

```
web-sockets/
├── client.py          # TCP client program
├── server.py          # TCP server program
└── README.md          # This file
```

---

## ⚙️ Prerequisites

- Python 3.6 or higher
- No external libraries needed — only Python's built-in `socket` module is used

Check your Python version:

```bash
python --version
# or
python3 --version
```

---

## 🚀 How to Run

### Step 1 — Customize your name

In `server.py`, change:

```python
SERVER_NAME = "Server of Fadl"  # → you can put any cool name
```

In `client.py`, change:

```python
CLIENT_NAME = "Fadl"  # → again name of your choice
```

### Step 2 — Start the server first

Open a terminal and run:

```bash
python server.py
```

You should see:

```
[SERVER] Socket created successfully.
[SERVER] Socket bound to port 6000.
[SERVER] 'Server of Fadl' is now listening on port 6000...
[SERVER] Waiting for a client to connect...
```

### Step 3 — Run the client

Open a **second terminal** (keep the server running) and run:

```bash
python client.py
```

Enter a number between 1 and 100 when prompted.

### Step 4 — Shut down the server

Run the client again and enter a number **outside the range 1–100** (e.g., `0` or `101`). The server will close all sockets and exit gracefully.

---

## 🌐 Running Across Two Different Machines

1. Find the **server machine's IP address**:
   - Windows: run `ipconfig` → look for IPv4 Address
   - Mac/Linux: run `ifconfig | grep "inet "` → look for your local IP (e.g., `192.168.1.x`)

2. In `client.py`, update:

```python
SERVER_HOST = "192.168.1.105"  # → replace with the server machine's IP
```

3. Start `server.py` on the server machine, then run `client.py` on the client machine. Both must be on the same local network.

---

## 🔌 Protocol Design

Messages are UTF-8 encoded strings with the format:

```
"SenderName|Integer"
```

- The pipe character `|` separates the name from the integer
- Example client message: `"Fadl|37"`
- Example server reply: `"Server of Fadl|42"`

This simple custom protocol was chosen for readability and ease of parsing. `str.split("|")` is all that's needed to decode a message.

---

## 🏗️ Program Design

### How it works

The server starts up and enters a loop waiting for incoming TCP connections. When a client connects, the server reads the message, validates the integer, prints both names and the number sum, sends a reply, and then waits for the next client. If the received integer is out of range, the server closes all sockets and shuts down.

The client prompts the user for a valid integer, connects to the server, sends its name and the integer, waits for the server's reply, displays all the information, and then closes the socket and exits.

### Design Tradeoffs

| Decision           | Choice Made            | Alternative                            |
| ------------------ | ---------------------- | -------------------------------------- |
| Message format     | Pipe-delimited string  | JSON (more robust but overkill here)   |
| Server concurrency | Single-threaded        | Multi-threaded (needed for production) |
| Server integer     | Fixed value (42)       | `random.randint(1, 100)`               |
| Port reuse         | `SO_REUSEADDR` enabled | Disabled (causes restart errors)       |

### Possible Improvements

- **Multi-client support** — use Python's `threading` module to handle concurrent clients
- **Random server integer** — replace fixed `42` with `random.randint(1, 100)`
- **JSON protocol** — replace pipe-delimited strings with JSON for extensibility
- **Config file / CLI args** — move hardcoded values (port, host, name) to arguments
- **Logging** — use Python's `logging` module to write server activity to a file
- **SSL/TLS encryption** — wrap sockets with Python's `ssl` module for secure communication

---

### Known Limitations

- The server is **single-threaded** — it handles one client at a time; a second simultaneous connection will wait
- No **timeout** on `recv()` — if a client connects but never sends data, the server will hang on that connection
- The protocol **breaks if the sender's name contains a `|`** character
- Messages are sent in **plain text** with no encryption

---

## 🔧 Troubleshooting

**`Address already in use`** — Wait a few seconds and restart the server. The `SO_REUSEADDR` option minimizes this but it can still occur right after a crash.

**`Connection refused` on client** — Make sure the server is running before launching the client.

**Server doesn't respond** — Double-check that `SERVER_HOST` in `client.py` matches the server machine's actual IP address.
