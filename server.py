# Arwa Abdirahman
# N01709742
# CPAN226 Project - Multithreaded Micro HTTP Server in Python

import socket
import threading
import os
import mimetypes

HOST = "127.0.0.1"
PORT = 8080
BUFFER_SIZE = 4096

def build_response(status_code, status_text, content, content_type="text/html"):
    headers = f"HTTP/1.1 {status_code} {status_text}\r\n"
    headers += f"Content-Type: {content_type}\r\n"
    headers += f"Content-Length: {len(content)}\r\n"
    headers += "Connection: close\r\n"
    headers += "\r\n"
    return headers.encode() + content

def handle_client(client_socket, client_address):
    try:
        request_data = client_socket.recv(BUFFER_SIZE).decode(errors="ignore")
        print(f"\nConnection from {client_address}")
        print("--- Incoming Request ---")
        print(request_data)

        if not request_data:
            client_socket.close()
            return

        request_line = request_data.splitlines()[0]
        parts = request_line.split()

        if len(parts) != 3:
            response = build_response(
                400,
                "Bad Request",
                b"<h1>400 Bad Request</h1>"
            )
            client_socket.sendall(response)
            client_socket.close()
            return

        method, path, version = parts

        if method != "GET":
            response = build_response(
                405,
                "Method Not Allowed",
                b"<h1>405 Method Not Allowed</h1>"
            )
            client_socket.sendall(response)
            client_socket.close()
            return

        if path == "/":
            path = "/index.html"

        safe_path = "." + path

        if os.path.isfile(safe_path):
            with open(safe_path, "rb") as file:
                content = file.read()

            content_type, _ = mimetypes.guess_type(safe_path)
            if content_type is None:
                content_type = "application/octet-stream"

            response = build_response(200, "OK", content, content_type)
        else:
            content = b"<h1>404 Not Found</h1>"
            response = build_response(404, "Not Found", content)

        client_socket.sendall(response)

    except Exception as e:
        print(f"Error handling client {client_address}: {e}")
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(10)

    print(f"Multithreaded server running at http://{HOST}:{PORT}")

    while True:
        client_socket, client_address = server.accept()
        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address)
        )
        thread.daemon = True
        thread.start()

if __name__ == "__main__":
    start_server()