from fastapi import FastAPI, WebSocket

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("Welcome to the chat!")
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"You said: {data}")

# Example interaction:
# Client connects to ws://localhost:8000/ws
#
# Server -> Client: "Welcome to the chat!"
# Client -> Server: "Hello"
# Server -> Client: "You said: Hello"
