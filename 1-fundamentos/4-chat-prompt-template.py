from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

system = ("system", "you are an assistant that answers questions about in a {style} style")
user = ("user", "{question}")

chat_prompt = ChatPromptTemplate([system, user])

messages = chat_prompt.format_messages(
    style="friendly",
    question="What is the capital of France?"
)

for msg in messages:
    print(f"{msg.type}: {msg.content}")

#O Modelo vai pegar a question e o estilo e vai gerar uma resposta de acordo com o prompt
model = ChatOpenAI(model_name="gpt-4", temperature=0.9)
response = model.invoke(messages)
print(response.content)
