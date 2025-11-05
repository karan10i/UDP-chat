#!/usr/bin/env python3
"""
UDP Chat Client
Connects to UDP chat server and allows sending/receiving messages
"""

import socket
import threading
import sys

class UDPChatClient:
    def __init__(self, server_host='127.0.0.1', server_port=5555):
        self.server_host = server_host
        self.server_port = server_port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.running = False
        
    def start(self):
        """Start the UDP chat client"""
        self.running = True
        print(f"[CLIENT] Connected to UDP Chat Server at {self.server_host}:{self.server_port}")
        print("[CLIENT] Type your messages and press Enter to send")
        print("[CLIENT] Type '/quit' to exit\n")
        
        # Send initial connection message
        self.sock.sendto("Hello from client!".encode('utf-8'), 
                        (self.server_host, self.server_port))
        
        # Start receiving thread
        receive_thread = threading.Thread(target=self.receive_messages)
        receive_thread.daemon = True
        receive_thread.start()
        
        # Main thread handles sending
        self.send_messages()
    
    def receive_messages(self):
        """Continuously receive messages from server"""
        while self.running:
            try:
                data, _ = self.sock.recvfrom(1024)
                message = data.decode('utf-8')
                print(f"\r{message}")
                print("You: ", end='', flush=True)
            except Exception as e:
                if self.running:
                    print(f"\n[CLIENT] Error receiving message: {e}")
                break
    
    def send_messages(self):
        """Handle user input and send messages to server"""
        try:
            while self.running:
                message = input("You: ")
                
                if message.strip():
                    # Send message to server
                    self.sock.sendto(message.encode('utf-8'), 
                                   (self.server_host, self.server_port))
                    
                    # Check for quit command
                    if message.strip().lower() == '/quit':
                        print("[CLIENT] Disconnecting...")
                        self.stop()
                        break
                        
        except KeyboardInterrupt:
            print("\n[CLIENT] Disconnecting...")
            self.stop()
    
    def stop(self):
        """Stop the client and close socket"""
        self.running = False
        self.sock.close()
        print("[CLIENT] Disconnected")
        sys.exit(0)

if __name__ == "__main__":
    # Get server details from command line or use defaults
    if len(sys.argv) == 3:
        server_host = sys.argv[1]
        server_port = int(sys.argv[2])
        client = UDPChatClient(server_host, server_port)
    elif len(sys.argv) == 2:
        server_host = sys.argv[1]
        client = UDPChatClient(server_host)
    else:
        # Default: localhost
        client = UDPChatClient()
    
    client.start()
