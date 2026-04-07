import agents.interface_agent as agent


while True:

    user=input("CMD> ")

    if user=="exit":

        break

    result=agent.solve(user)

    print(result)