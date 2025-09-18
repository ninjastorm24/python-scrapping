import websocket
import json
import requests


res = requests.get("http://localhost:9222/json").json()
ws_url = res[0]["webSocketDebuggerUrl"]
print(ws_url)


ws = websocket.create_connection(ws_url)

# send cdp command

navigate_url = {
    "id": 1,
    "method": "Page.navigate",
    "params": {"url": "https://ripcodes.com"},
}

ws.send(json.dumps(navigate_url))

print(ws.recv())
