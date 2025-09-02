from agents import Agent, Runner, trace
from connection import config
import asyncio

# ------------------- Poet Agent -------------------
poet_agent = Agent(
    name="Poet Agent",
    instructions="""
        You are a Poet Agent.
        Your task is to write poetry of 2 stanzas when user asks.
        If user gives you poetry instead, you will just pass it forward.
    """,
)

# ------------------- Analyst Agents -------------------
lyric_analyst = Agent(
    name="Lyric Analyst",
    instructions="You analyze if the poetry is lyric poetry (emotions, personal feelings). Explain briefly."
)

narrative_analyst = Agent(
    name="Narrative Analyst",
    instructions="You analyze if the poetry is narrative poetry (storytelling, characters, events). Explain briefly."
)

dramatic_analyst = Agent(
    name="Dramatic Analyst",
    instructions="You analyze if the poetry is dramatic poetry (performance, dialogues, acting style). Explain briefly."
)

# ------------------- Parent / Orchestrator / Triage -------------------
parent_agent = Agent(
    name="Parent Agent",
    instructions="""
        You are a Parent Agent.
        Your job is to delegate queries:
        - If the user asks you to create poetry, hand it over to Poet Agent.
        - If the poem expresses emotions, hand it to Lyric Analyst.
        - If the poem tells a story, hand it to Narrative Analyst.
        - If the poem looks like performance/dialogues, hand it to Dramatic Analyst.
        Do not analyze yourself. Always delegate.
    """,
    handoffs=[poet_agent, lyric_analyst, narrative_analyst, dramatic_analyst]
)

# ------------------- Main Function -------------------
async def main():
    while True:
        user_query = input("\nEnter poetry or type 'make' for Poet Agent to write (exit to quit): ")

        if user_query.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            break

        # If user types "make", let poet agent generate a poem
        if user_query.lower() == "make":
            with trace("Poet Agent Session"):
                poem_result = await Runner.run(poet_agent, "Write a 2 stanza poem", run_config=config)
                poetry = poem_result.final_output
                print("\n✍ Poet Agent wrote:\n")
                print(poetry)
        else:
            poetry = user_query

        # Send poetry to parent agent for analysis
        with trace("Parent Agent Session"):
            analysis_result = await Runner.run(parent_agent, poetry, run_config=config)

        print("\n📊 Analysis Result:\n")
        print(analysis_result.final_output)

# ------------------- Run Program -------------------
if __name__ == "__main__":
    asyncio.run(main())
