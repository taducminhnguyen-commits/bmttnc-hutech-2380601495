import asyncio

import tornado.websocket

async def main():
    connection = await tornado.websocket.websocket_connect("ws://localhost:8889/websocket/")
    loop = asyncio.get_running_loop()
    while True:
        message = await loop.run_in_executor(None, input, "Enter message ('exit' to quit): ")
        if message == "exit":
            break
        await connection.write_message(message)
        reply = await connection.read_message()
        if reply is None:
            print("Disconnected from server")
            break
        print("Encrypted (AES, base64):", reply)
    connection.close()

if __name__ == "__main__":
    asyncio.run(main())
