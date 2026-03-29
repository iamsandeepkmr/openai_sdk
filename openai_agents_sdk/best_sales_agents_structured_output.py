
import asyncio
from email import message
from dotenv import load_dotenv
from agents import Agent, Runner, trace
from pydantic import BaseModel, Field

load_dotenv(override=True)

instructions1 = "You are a sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write professional, serious cold emails."

instructions2 = "You are a humorous, engaging sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write witty, engaging cold emails that are likely to get a response."

instructions3 = "You are a busy sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write concise, to the point cold emails."

class SalesPickerOutput(BaseModel):
    selected_email: str = Field(
        ...,
        description="The single best cold sales email chosen from the provided options."
    )


sales_agent1 = Agent(
        name="Professional Sales Agent",
        instructions=instructions1,
        model="gpt-4o-mini"
)

sales_agent2 = Agent(
        name="Engaging Sales Agent",
        instructions=instructions2,
        model="gpt-4o-mini"
)

sales_agent3 = Agent(
        name="Busy Sales Agent",
        instructions=instructions3,
        model="gpt-4o-mini"
)

sales_picker = Agent(
    name="sales_picker",
    instructions="You pick the best cold sales email from the given options. \
    Imagine you are a customer and pick the one you are most likely to respond to. \
    Do not give an explanation; reply with the selected email only.",
    model="gpt-4o-mini",
    output_type=SalesPickerOutput,
)

async def main():
     message = "Write a cold sales email"

     with trace("Selection from sales people"):
        results = await asyncio.gather(
                Runner.run(sales_agent1, message),
                Runner.run(sales_agent2, message),
                Runner.run(sales_agent3, message),
        )
        outputs = [result.final_output for result in results]

        print(f"Sales email:\n")
        for output in outputs:
            print(output + "\n\n")

        emails = "Cold sales emails:\n\n" + "\n\nEmail:\n\n".join(outputs)

        best = await Runner.run(sales_picker, emails)

        # final_output is now a SalesPickerOutput object
        print(f"Best sales email:\n{best.final_output.selected_email}")


if __name__ == "__main__":
    asyncio.run(main())