# Custom Micro HTTP/1.1 Server

**Author:** Arwa Abdirahman  
**Student ID:** N01709742  
**Course:** CPAN226  

## Project Overview

This project is a lightweight custom HTTP/1.1 server built from scratch in Python using the Berkeley Socket API through Python’s `socket` module. The server manually handles client connections, parses HTTP requests, builds HTTP responses, and serves files such as HTML pages, text files, CSS files, and images.

The server also uses multithreading so it can handle multiple client requests at the same time.

## Objective

The objective of this project was to build a custom “Micro” HTTP/1.1 server from scratch using sockets, while manually implementing:

- request parsing
- response headers
- file serving
- error handling

## Features

- Handles basic HTTP GET requests
- Serves HTML files
- Serves text files
- Serves image files
- Returns `404 Not Found` for missing files
- Uses multithreading to support multiple clients
- Uses correct `Content-Type` headers for different file types

## Files Included

- `server.py` - main Python server
- `index.html` - homepage
- `about.html` - project description page
- `style.css` - styling for the pages
- `sample.txt` - sample text file
- `image.jpg` - sample image file

## How to Run

1. Open the project folder in VS Code  
2. Open a terminal  
3. Run:

```bash
python server.py
