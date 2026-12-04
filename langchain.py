from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()

modelo = ChatAnthropic(model="claude-haiku-4-5", max_tokens=1024)

resposta = modelo.invoke("Olá, Claude")
print(resposta.text)