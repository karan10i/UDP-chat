#!/usr/bin/env python3
"""
UDP Chat Server
Receives messages from clients and broadcasts them to all connected clients
"""

import socket
import threading

class UDPChatServer:
    def __init__(self, host='0.0.0.0', port=5555):
        self.host = host
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.clients = set()  # Store (IP, port) tuples of connected clients
        self.running = False
        
    def start(self):
        """Start the UDP chat server"""
        self.sock.bind((self.host, self.port))
        self.running = True
        print(f"[SERVER] UDP Chat Server started on {self.host}:{self.port}")
        print("[SERVER] Waiting for clients...")
        
        try:
            while self.running:
                # Receive message from client
                data, client_address = self.sock.recvfrom(1024)
                
                if not data:
                    continue
                    
                message = data.decode('utf-8')
                
                # Add new client to the set
                if client_address not in self.clients:
                    self.clients.add(client_address)
                    print(f"[SERVER] New client connected: {client_address}")
                    welcome_msg = f"[SERVER] Welcome! You are now connected."
                    self.sock.sendto(welcome_msg.encode('utf-8'), client_address)
                
                # Handle special commands
                if message.strip().lower() == '/quit':
                    print(f"[SERVER] Client {client_address} disconnected")
                    self.clients.discard(client_address)
                    continue
                
                # Display received message
                print(f"[{client_address[0]}:{client_address[1]}] {message}")
                
                # Broadcast message to all clients except sender
                self.broadcast(f"[{client_address[0]}:{client_address[1]}] {message}", 
                             client_address)
                
        except KeyboardInterrupt:
            print("\n[SERVER] Server shutting down...")
        finally:
            self.stop()
    
    def broadcast(self, message, sender_address):
        """Broadcast message to all clients except the sender"""
        for client in self.clients:
            if client != sender_address:
                try:
                    self.sock.sendto(message.encode('utf-8'), client)
                except Exception as e:
                    print(f"[SERVER] Error sending to {client}: {e}")
                    self.clients.discard(client)
    
    def stop(self):
        """Stop the server and close socket"""
        self.running = False
        self.sock.close()
        print("[SERVER] Server stopped")

if __name__ == "__main__":
    # Create and start server
    server = UDPChatServer(host='0.0.0.0', port=5555)
    server.start()
