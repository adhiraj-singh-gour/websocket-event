from channels.consumer import SyncConsumer, AsyncConsumer
from channels.exceptions import StopConsumer

class MySyncConsumer(SyncConsumer):
    def websocket_connect(self, event):
        print("WebSocket connected:", event)
        # 👇 must accept or the connection closes
        self.send({
            "type": "websocket.accept"
        })

    def websocket_receive(self, event):
        print("WebSocket received:", event)
        # echo back what client sent
        self.send({
            "type": "websocket.send",
            "text": f"You said: {event['text']}"
        })

    def websocket_disconnect(self, event):
        print("WebSocket disconnected:", event)


class MyAsyncConsumer(AsyncConsumer):
    async def websocket_connect(self, event):
        print("WebSocket connected:", event)
        # 👇 must accept
        await self.send({
            "type": "websocket.accept"
        })

    async def websocket_receive(self, event):
        print("WebSocket received:", event)
        # echo back message
        await self.send({
            "type": "websocket.send",
            "text": f"You said: {event['text']}"
        })

    async def websocket_disconnect(self, event):
        print("WebSocket disconnected:", event)
