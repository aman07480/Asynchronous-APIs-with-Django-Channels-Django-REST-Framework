from channels.generic.websocket import AsyncWebsocketConsumer
import json

class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.accept()
        await self.send(json.dumps({"message": "WebSocket connection established"}))

    async def receive(self, text_data):
        await self.send(json.dumps({"message": f"Received: {text_data}"}))
