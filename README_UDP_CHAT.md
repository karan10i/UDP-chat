# UDP Chat Application

A simple UDP-based chat application with server and client components for network programming practice.

## Files

- `udp_chat_server.py` - The UDP chat server
- `udp_chat_client.py` - The UDP chat client

## Features

### Server
- Listens for incoming UDP messages from multiple clients
- Broadcasts messages to all connected clients
- Tracks connected clients
- Handles client disconnections

### Client
- Connects to UDP server
- Sends messages to server
- Receives and displays messages from other clients
- Multi-threaded for simultaneous send/receive

## How to Run

### 1. Start the Server

```bash
python3 udp_chat_server.py
```

The server will start on `0.0.0.0:5555` by default.

### 2. Start Client(s)

**Connect to localhost:**
```bash
python3 udp_chat_client.py
```

**Connect to specific server:**
```bash
python3 udp_chat_client.py <server_ip> <server_port>
```

Example:
```bash
python3 udp_chat_client.py 192.168.1.100 5555
```

### 3. Chat

- Type your message and press Enter to send
- Messages from other clients will appear automatically
- Type `/quit` to disconnect

## Example Usage

**Terminal 1 (Server):**
```
$ python3 udp_chat_server.py
[SERVER] UDP Chat Server started on 0.0.0.0:5555
[SERVER] Waiting for clients...
[SERVER] New client connected: ('127.0.0.1', 54321)
[127.0.0.1:54321] Hello everyone!
```

**Terminal 2 (Client 1):**
```
$ python3 udp_chat_client.py
[CLIENT] Connected to UDP Chat Server at 127.0.0.1:5555
[CLIENT] Type your messages and press Enter to send
[CLIENT] Type '/quit' to exit

You: Hello everyone!
[127.0.0.1:54322] Hi there!
```

**Terminal 3 (Client 2):**
```
$ python3 udp_chat_client.py
[CLIENT] Connected to UDP Chat Server at 127.0.0.1:5555
[CLIENT] Type your messages and press Enter to send
[CLIENT] Type '/quit' to exit

[127.0.0.1:54321] Hello everyone!
You: Hi there!
```

## Technical Details

- **Protocol**: UDP (User Datagram Protocol)
- **Port**: 5555 (default, can be modified in code)
- **Buffer Size**: 1024 bytes
- **Threading**: Client uses separate thread for receiving messages

## Notes

- UDP is connectionless, so there's no guaranteed delivery
- Server tracks clients based on their (IP, port) address
- Messages are broadcast to all clients except the sender
- Server continues running until manually stopped (Ctrl+C)

## Customization

You can modify the default host and port in the code:

**Server:**
```python
server = UDPChatServer(host='0.0.0.0', port=5555)
```

**Client:**
```python
client = UDPChatClient(server_host='127.0.0.1', server_port=5555)
```
