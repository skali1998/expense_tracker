import asyncio

async def mock_upload():
    await asyncio.sleep(2)
    print("Synced to cloud.")

def sync_to_cloud(provider: str):
    print(f"Syncing to {provider}...")
    asyncio.run(mock_upload())
