# Real-Time Crypto Exchange Feed 🚀

A high-performance, full-stack application that streams live cryptocurrency data using **WebSockets**, **FastAPI**, and **React Concepts**.

## 💡 Overview
This project demonstrates the implementation of **asynchronous communication** in web applications. Unlike traditional REST APIs that require polling (refreshing), this application establishes a persistent, bi-directional connection between the server and the client. This allows for sub-second updates of market data with minimal server overhead.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, Uvicorn
* **Protocol:** WebSockets (AsyncIO)
* **Frontend:** HTML5, JavaScript (React concepts), CSS3
* **Concurrency:** Python `async`/`await` patterns for non-blocking I/O

## ✨ Key Features
* **Real-Time Data Streaming:** Pushes market updates to connected clients instantly.
* **Connection Management:** Handles multiple concurrent client connections efficiently.
* **State Management:** Tracks connection status (Connecting, Live, Disconnected) in real-time.
* **Broadcasting:** Implements the "Fan-Out" pattern to send a single data source to multiple users simultaneously.

## 📦 How to Run

### 1. Backend Setup
Make sure you have Python installed.

```bash
# Install dependencies
pip install -r requirements.txt

# Start the WebSocket Server
uvicorn backend:app --reload