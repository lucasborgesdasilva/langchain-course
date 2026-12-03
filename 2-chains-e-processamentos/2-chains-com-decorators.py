from langchain.prompts import PromptTemplate
from langchain_core.runnables import chain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# Decorators podem ser usados para criar uma chain de processamento de dados, onde cada função decorada representa um passo no processo. 
# Aqui está um exemplo simples de como usar decoradores para criar uma chain de funções que processam um número:
@chain
def square(input_dict: dict) -> dict:
    x = input_dict["x"]
    return {"square_result": x * x}

question_template = PromptTemplate(
    input_variables=["name"],
    template="Hello {name}, how are you today?"
)

question_template2 = PromptTemplate(
    input_variables=["square_result"],
    template="Tell me about the number {square_result}."
)

model = ChatOpenAI(model_name="gpt-4", temperature=0.9)

chain = question_template | model
chain2 = square | question_template2 | model

result = chain.invoke({"name": "Lucas"})
print(result.content)

result2 = chain2.invoke({"x": 5})
print(result2.content)