#!/usr/bin/env python3
"""Asynchronous WebSocket server that broadcasts messages to all clients."""

import asyncio

import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def handle_client(websocket) -> None:
    """Track a client and broadcast each message to everyone with B:."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            text = message.decode("utf-8") if isinstance(message, bytes) else message
            payload = f"B:{text}"
            for client in list(connected_clients):
                try:
                    await client.send(payload)
                except ConnectionClosed:
                    connected_clients.discard(client)
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main() -> None:
    """Start the broadcast server on 127.0.0.1:8765."""
    async with websockets.serve(handle_client, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
