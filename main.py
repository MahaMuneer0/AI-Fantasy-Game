# from agents import Agent, OpenAIChatCompletionsModel, AsyncOpenAI, Runner, RunConfig
# import asyncio

# # 🔐 Gemini API Setup
# client = AsyncOpenAI(
#     api_key="AIzaSyAUTKMsEWtQtjBzA0Hg8SjNRpbVmeDmQJU",
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
# )

# model = OpenAIChatCompletionsModel(
#     openai_client=client,
#     model="gemini-2.0-flash",
# )

# config = RunConfig(
#     model=model,
#     model_provider=client,
#     tracing_disabled=True
# )

# # 🧠 Agents Setup
# game_master_agent = Agent(
#     name="GameMaster",
#     instructions="you are the main game_agent. start the game handing off to Narrator_agent to describe the world, "
#                  "handoff to Monster_agent to add twist and attack, "
#                  "handoff to Item_agent for rewards.",
#     handoffs=["Narrator_agent", "Monster_agent", "Item_agent"]
# )

# Narrator_agent = Agent(
#     name="Narrator_agent",
#     instructions="you are a narrator who describes the game world and events in detail.",
#     model=model
# )

# Monster_agent = Agent(
#     name="Monster_agent",
#     instructions="you are a monster who attacks the player with unique abilities and strategies.",
#     model=model
# )

# Item_agent = Agent(
#     name="Item_agent",
#     instructions="you are an item that can be used by the player to gain advantages.",
#     model=model
# )

# # 🕹️ Conversation Loop
# async def main():
#     print("🧙‍♂️ Welcome to the Fantasy Adventure Game!")
#     print("Type 'quit' to exit.")
#     print("---------------------------------------------------")

#     history = []
#     user_input = "Start the adventure!"
    
#     while True:
#         # Run agent with latest input and history
#         result = await Runner.run(
#             game_master_agent,
#             input=user_input,
#             run_config=config,

#         )

#         # Display the response
#         print(f"\n🧾 GameMaster: {result.final_output}\n")

#         # Store turn in history
#         history.append({"role": "user", "content": user_input})
#         history.append({"role": "assistant", "content": result.final_output})

#         # Ask for next move
#         user_input = input("🗣️ Your move: ").strip()
#         if user_input.lower() in ["quit", "exit"]:
#             print("👋 Thanks for playing!")
#             break


# # 🚀 Entry Point
# if __name__ == "__main__":
#     asyncio.run(main())
from agents import Agent, OpenAIChatCompletionsModel, AsyncOpenAI, Runner, RunConfig, function_tool
import asyncio
import random

# 🎲 Tool: Roll Dice
@function_tool
def roll_dice(dice_str: str) -> dict:
    """
    Simulates rolling dice in NdM format (e.g., '2d6', '1d20').
    Example: '2d6' means roll 2 dice with 6 sides each.
    """
    try:
        num, sides = map(int, dice_str.lower().split('d'))
        rolls = [random.randint(1, sides) for _ in range(num)]
        total = sum(rolls)
        return {"rolls": rolls, "total": total}
    except Exception as e:
        return {"error": str(e)}

# 🎯 Tool: Generate Random Event
@function_tool
def generate_event() -> dict:
    """
    Generates a random game event that affects the story.
    """
    events = [
        "A sudden storm blocks your path.",
        "You find a hidden treasure chest.",
        "A mysterious stranger offers you a quest.",
        "A pack of wolves surrounds you.",
        "You stumble upon an ancient ruin."
    ]
    event = random.choice(events)
    return {"event": event}

# 🔐 Gemini API Setup
client = AsyncOpenAI(
   api_key="AIzaSyAUTKMsEWtQtjBzA0Hg8SjNRpbVmeDmQJU",
     base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
 )

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="gemini-2.0-flash",
)

config = RunConfig(
    model=model,
    model_provider=client,
    tracing_disabled=True
)

# 🧠 Agents Setup
game_master_agent = Agent(
    name="GameMaster",
    instructions=(
        "You are the main game master. Start the adventure and control game flow. "
        "Use Narrator_agent to describe the world, Monster_agent for battles, "
        "and Item_agent for rewards. "
        "You can also use roll_dice() for challenges and generate_event() for plot twists."
    ),
    tools=[roll_dice, generate_event],
    handoffs=["Narrator_agent", "Monster_agent", "Item_agent"]
)

Narrator_agent = Agent(
    name="Narrator_agent",
    instructions="You are a narrator who describes the game world and events in vivid detail.",
    model=model
)

Monster_agent = Agent(
    name="Monster_agent",
    instructions="You are a monster who attacks the player with unique abilities. Use roll_dice() to determine attack damage.",
    model=model,
    tools=[roll_dice]
)

Item_agent = Agent(
    name="Item_agent",
    instructions="You are an item provider who gives the player useful items after victories or exploration.",
    model=model
)

# 🕹️ Conversation Loop
async def main():
    print("🧙‍♂️ Welcome to the Fantasy Adventure Game!")
    print("Type 'quit' to exit.")
    print("---------------------------------------------------")

    user_input = "Start the adventure!"
    
    while True:
        result = await Runner.run(
            game_master_agent,
            input=user_input,
            run_config=config,
        )

        print(f"\n🧾 GameMaster: {result.final_output}\n")

        user_input = input("🗣️ Your move: ").strip()
        if user_input.lower() in ["quit", "exit"]:
            print("👋 Thanks for playing!")
            break

# 🚀 Entry Point
if __name__ == "__main__":
    asyncio.run(main())
