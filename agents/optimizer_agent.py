import ollama


SYSTEM="""
You are a cost optimization agent.

Operations:

add
subtract
multiply
divide

Choose correct tool.

Respond ONLY:

TOOL:add
TOOL:subtract
TOOL:multiply
TOOL:divide
"""


def choose_tool(problem):

    response=ollama.chat(

        model="llama3.2:1b",

        messages=[

            {"role":"system","content":SYSTEM},

            {"role":"user","content":problem}

        ]

    )

    reply=response['message']['content'].lower()

    for tool in ["add","subtract","multiply","divide"]:

        if tool in reply:

            return tool

    return "add"