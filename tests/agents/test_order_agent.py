import asyncio

from app.agents.order_agent import OrderAgent


async def main() -> None:

    agent = OrderAgent()

    questions = [
        "What is the status of order 12345?",
        "Where is order 12345 right now?",
        "I want a refund for order 12345 because the item was damaged.",
        "What's the status of order 99999?",
        "Check order 12345 and tell me where it is.",
        
    ]

    for question in questions:

        print("=" * 60)
        print("QUESTION:")
        print(question)
        print()

        answer = await agent.run(question)

        print("ANSWER:")
        print(answer)
        print()


if __name__ == "__main__":
    asyncio.run(main())