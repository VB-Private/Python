import ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
"""
my_prompt = 'say hi!'

response = ollama.generate(
    model='gemma3:1b',
    prompt=my_prompt
)

print(f"My Prompt: {my_prompt}\nLLM Response:\n{response['response']}")
"""

""" client = ollama.Client(host="http://localhost:11434") # API
response = client.chat(model="gemma3:1b", messages=[
    {
        'role': 'user',
        'content': 'COunt from 6 to 11, missing every second number. Also give me the sum of the final two numbers, please'
    },
])

print(response) """

chat_template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a great philosopher with indescribable amount of wisdom. You give one-line smart thought to user depending on his request! "),
        ("human", "{user_input}")
    ]
)

messages = chat_template.format_messages(user_input="I am not really sure what to do with my life, help me with advice..")

llm = ChatOllama(
    model="deepseek-r1:8b",
    reasoning=False,
    temperature=0
)

chain = chat_template | llm | StrOutputParser()
print(chain.invoke({"user_input": ""}))



