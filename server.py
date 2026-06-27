from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import json, uuid
from typing import Dict

app = FastAPI(title="OUR-MCP")

clients: Dict[str, WebSocket] = {}

@app.get("/mcp")
async def mcp_info():
    return {
        "protocolVersion": "1.0",
        "serverName": "OUR-MCP",
        "capabilities": ["execute", "inspect", "screenshot", "gui"]
    }

@app.websocket("/ws")
async def ws_endpoint(websocket: WebSocket):
    await websocket.accept()
    cid = str(uuid.uuid4())
    clients[cid] = websocket
    try:
        while True:
            data = await websocket.receive_text()
            msg = json.loads(data)
            # Echo for testing
            await websocket.send_json({"status": "received", "data": msg})
    except WebSocketDisconnect:
        clients.pop(cid, None)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
