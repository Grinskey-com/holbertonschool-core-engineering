#!/usr/bin/env python3
"""Asynchronous WebSocket server with unicast replies."""

import asyncio

import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def handle_client(websocket) -> None:
    """Track a client and reply only to it with a U: prefix."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            text = message.decode("utf-8") if isinstance(message, bytes) else message
            await websocket.send(f"U:{text}")
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main() -> None:
    """Start the unicast server on 127.0.0.1:8765."""
    async with websockets.serve(handle_client, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
