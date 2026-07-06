from langchain_core.prompts import ChatPromptTemplate
from transformers.models.llama4.processing_llama4 import chat_template

chat_template=ChatPromptTemplate(
    [
        ('system','you are a helpful {domain} expert'),
        ('human','Explain in simple terms, what is {topic}')
    ]
)

prompt=chat_template.invoke({'domain':'cricket','topic':'Dusra'})

print(prompt)