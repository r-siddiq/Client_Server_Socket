"""
File Name: udp_client.py
Author: Rahim Siddiq
Date: 08/30/2024
Description: UDP client script sends a message to a server and receives a response
"""

import socket
import os

HOST = os.environ.get("HOST", "0.0.0.0" if False else "server")  # todo: specify the server's hostname or IP address inside the quotes
PORT = int(os.environ.get("PORT", "12345")) # todo: specify the port number used by the server

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.connect((HOST, PORT))

    while True:
        message = input("Input sentence: ")
        if message.lower() == 'done':
            break

        byte_msg = message.encode('utf-8')
        s.sendall(byte_msg)
        data = s.recv(1024)

        print("Received: {}".format(data.decode('utf-8')))