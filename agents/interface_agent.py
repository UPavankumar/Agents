import agents.optimizer_agent as optimizer
import tools.calculator as calc
import tools.pricing as pricing

import bank                    # YOUR EXISTING BANK


AGENT="agent_a"
VENDOR="tool_vendor"


def solve(problem):

    tool=optimizer.choose_tool(problem)

    numbers=[int(x) for x in problem.split() if x.isdigit()]

    if len(numbers)!=2:

        return "Need two numbers"

    price=pricing.PRICES[tool]

    if price>0:

        ok,receipt=bank.transfer(

            AGENT,

            VENDOR,

            price

        )

        if not ok:

            return "Payment failed"

    result,cost=calc.TOOLS[tool](

        numbers[0],

        numbers[1]

    )

    return {

        "tool":tool,

        "result":result,

        "cost":cost

    }