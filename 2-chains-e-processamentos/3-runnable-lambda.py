from langchain_core.runnables import RunnableLambda

# Essa minha função que não tem um decorator de chain, ela tem a possibilidade de ser chamada dentro de uma chain
# por que ela é um Runnable, e o RunnableLambda é uma forma de transformar uma função em um Runnable.
def parse_number(text:str) -> int:
    return int(text.strip())

parse_runnable = RunnableLambda(parse_number)

number = parse_runnable.invoke("42")
