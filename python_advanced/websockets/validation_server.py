#!/usr/bin/env python3
"""Asynchronous WebSocket server that validates non-empty messages."""

import asyncio
import websockets
from websockets.exceptions import ConnectionClosed


async def handle_client(websocket) -> None:
    """Receive messages from a client, validate them, and reply."""
    try:
        async for message in websocket:
            text = message.decode("utf-8") if isinstance(message, bytes) else message
            if len(text.strip()) == 0:
                await websocket.send("ERR:EMPTY")
            else:
                await websocket.send(f"OK:{text}")
    except ConnectionClosed:
        pass


async def main() -> None:
    """Start the WebSocket validation server on localhost:8765."""
    async with websockets.serve(handle_client, "localhost", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
