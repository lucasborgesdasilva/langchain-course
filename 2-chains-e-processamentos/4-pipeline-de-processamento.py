from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

template_translate = PromptTemplate(
    input_variables=["initial_text"],
    template="Translate the following text to English:\n ```{initial_text}```"
)

template_summary = PromptTemplate(
    input_variables=["text_to_summarize"],
    template="Summarize the following text in 4 words:\n ```{text_to_summarize}```\n\n"
)

llm_en = ChatOpenAI(model_name="gpt-4", temperature=0)

#Pega o texto inicial, traduz para inglês e retorna o resultado como uma string.
translate = template_translate | llm_en | StrOutputParser() # Esse parse é necessário para que o resultado do modelo seja retornado como uma string, e não como um objeto de resposta do modelo.

# pega o que veio do translate, passa para o template_summary, que vai gerar a pergunta de resumo, e depois passa para o llm_en, 
# que vai gerar a resposta de resumo, e por fim passa para o StrOutputParser, que vai retornar o resultado como uma string.
pipeline = {"text": translate} | template_summary | llm_en | StrOutputParser()

result = pipeline.invoke({"text": "Olá, meu nome é Lucas e eu sou um desenvolvedor de software. Eu gosto de aprender novas tecnologias e trabalhar em projetos desafiadores."})
print(result.content)