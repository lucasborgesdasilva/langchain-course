from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["name"],
    template="Hello {name}, how are you today?"
)

text = template.format(name="Lucas")
print(text)