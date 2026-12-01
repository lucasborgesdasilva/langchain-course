from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

question_template = PromptTemplate(
    input_variables=["name"],
    template="Hello {name}, how are you today?"
)

model = ChatOpenAI(model_name="gpt-4", temperature=0.9)

# Aqui estamos criando uma chain, que é uma sequência de passos que serão executados em ordem. O primeiro passo é o question_template, 
# que vai gerar a pergunta com base no nome fornecido. O segundo passo é o modelo, que vai gerar a resposta com base na pergunta gerada pelo question_template.
chain = question_template | model

# Aqui estamos invocando a chain, passando o nome "Lucas" como entrada. O question_template vai gerar a pergunta "Hello Lucas, how are you today?", 
# e o modelo vai gerar a resposta com base nessa pergunta.
result = chain.invoke({"name": "Lucas"})
print(result.content)