import tools.pricing as pricing


def add(a,b):

    return a+b,pricing.PRICES["add"]


def subtract(a,b):

    return a-b,pricing.PRICES["subtract"]


def multiply(a,b):

    return a*b,pricing.PRICES["multiply"]


def divide(a,b):

    if b==0:

        return "DIV0",0

    return a/b,pricing.PRICES["divide"]


TOOLS={

    "add":add,

    "subtract":subtract,

    "multiply":multiply,

    "divide":divide

}