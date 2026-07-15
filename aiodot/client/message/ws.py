import uuid
from typing import Optional, Callable, Any, Dict, List


class MessageWebSocketMixin:
    def __init__(self):
        self.sio = None
        self._ws_namespace = "/messaging"
        self._ws_connected = False
        self._ws_conversations = []
        self._ws_messages = {}
        self._ws_on_connect = None
        self._ws_on_disconnect = None
        self._ws_on_error = None
        self._ws_on_message = None
        self._ws_on_typing = None
        self._ws_on_summaries = None
        self._ws_on_focus = None

    def _get_socket_url(self) -> str:
        token = self.auth.token
        if not token:
            raise ValueError("You must be logged in to use WebSocket.")
        return f"wss://api.mydot.one/chat/socket/?EIO=4&transport=websocket&token={token}"

    async def connect_websocket(self) -> None:
        import socketio

        self.sio = socketio.AsyncClient()
        self._ws_connected = False

        @self.sio.event(namespace=self._ws_namespace)
        async def connect():
            self._ws_connected = True
            if self._ws_on_connect:
                await self._ws_on_connect()

        @self.sio.event(namespace=self._ws_namespace)
        async def disconnect():
            self._ws_connected = False
            if self._ws_on_disconnect:
                await self._ws_on_disconnect()

        @self.sio.event(namespace=self._ws_namespace)
        async def connect_error(data):
            if self._ws_on_error:
                await self._ws_on_error(data)

        @self.sio.on("conversation.summaries", namespace=self._ws_namespace)
        async def on_summaries(data):
            self._ws_conversations = data
            if self._ws_on_summaries:
                await self._ws_on_summaries(data)

        @self.sio.on("message.new", namespace=self._ws_namespace)
        async def on_message(data):
            conv_id = data.get("conversation_id", "")
            if conv_id and conv_id not in self._ws_messages:
                self._ws_messages[conv_id] = []
            if conv_id:
                self._ws_messages[conv_id].append(data)
            if self._ws_on_message:
                await self._ws_on_message(data)

        @self.sio.on("is.typing", namespace=self._ws_namespace)
        async def on_typing(data):
            if self._ws_on_typing:
                await self._ws_on_typing(data)

        @self.sio.on("conversation.focus", namespace=self._ws_namespace)
        async def on_focus(data):
            if self._ws_on_focus:
                await self._ws_on_focus(data)

        self._ws_conversations = []
        self._ws_messages = {}

        url = self._get_socket_url()
        await self.sio.connect(url, transports=["websocket"], namespaces=[self._ws_namespace])

    async def disconnect_websocket(self) -> None:
        if self.sio and self._ws_connected:
            await self.sio.disconnect()
            self._ws_connected = False

    async def send_ws_message(self, conversation_id: str, content: str) -> bool:
        if not self._ws_connected:
            raise RuntimeError("WebSocket not connected. Call connect_websocket() first.")
        await self.sio.emit(
            "message.send",
            {
                "conversation_id": conversation_id,
                "type": "text",
                "text": content,
                "client_message_id": str(uuid.uuid4()),
                "reply_to": None,
            },
            namespace=self._ws_namespace,
        )
        return True

    async def send_ws_media(self, conversation_id: str, uploaded_media_id: str) -> bool:
        if not self._ws_connected:
            raise RuntimeError("WebSocket not connected. Call connect_websocket() first.")
        await self.sio.emit(
            "message.send",
            {
                "conversation_id": conversation_id,
                "type": "media",
                "uploaded_media_id": uploaded_media_id,
                "client_message_id": str(uuid.uuid4()),
                "reply_to": None,
            },
            namespace=self._ws_namespace,
        )
        return True

    async def send_ws_typing(self, conversation_id: str) -> bool:
        if not self._ws_connected:
            raise RuntimeError("WebSocket not connected. Call connect_websocket() first.")
        await self.sio.emit(
            "is.typing",
            {"conversation_id": conversation_id},
            namespace=self._ws_namespace,
        )
        return True

    async def send_ws_focus(self, conversation_id: str) -> bool:
        if not self._ws_connected:
            raise RuntimeError("WebSocket not connected. Call connect_websocket() first.")
        await self.sio.emit(
            "conversation.focus",
            {"conversation_id": conversation_id},
            namespace=self._ws_namespace,
        )
        return True

    def get_ws_conversations(self) -> list:
        return self._ws_conversations if hasattr(self, "_ws_conversations") else []

    def get_ws_messages(self, conversation_id: str) -> list:
        if hasattr(self, "_ws_messages"):
            return self._ws_messages.get(conversation_id, [])
        return []

    def on_ws_message(self, callback):
        self._ws_on_message = callback

    def on_ws_typing(self, callback):
        self._ws_on_typing = callback

    def on_ws_connect(self, callback):
        self._ws_on_connect = callback

    def on_ws_disconnect(self, callback):
        self._ws_on_disconnect = callback

    def on_ws_error(self, callback):
        self._ws_on_error = callback

    def on_ws_summaries(self, callback):
        self._ws_on_summaries = callback

    def on_ws_focus(self, callback):
        self._ws_on_focus = callback