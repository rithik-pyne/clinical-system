import sys
import asyncio
from pathlib import Path

sys.path.append(str(Path(__file__).parent))

from agents.customer_service_agent import agent
from helpers.sync_knowledge_base import sync_knowledge_base


async def test_agent(prompt: str):
    print(f"\n{'='*60}")
    print(f"Prompt: {prompt}")
    print(f"{'='*60}")
    response = await agent.invoke_async(prompt)
    print(response)


async def main():
    # Optional: Sync knowledge base if it exists
    try:
        print("Syncing Knowledge Base...")
        sync_knowledge_base()
        print("✅ Knowledge Base synced\n")
    except Exception as e:
        print(f"⚠️  Skipping KB sync (not set up yet): {e}\n")

    # Test different tools
    await test_agent("What are the technical specifications for laptops?")
    await test_agent("What is the return policy for smartphones?")
    await test_agent("My laptop is overheating. What should I do?")


if __name__ == "__main__":
    asyncio.run(main())