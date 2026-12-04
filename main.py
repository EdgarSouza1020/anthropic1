'''imports'''
import anthropic
from dotenv import load_dotenv

load_dotenv()

def main():
    '''Chama API da anthropic'''
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system="Responda sempre em português",
        messages=[
            {
                "role": "user",
                "content": "Hello, Claude",
            }
        ],
    )
    for block in message.content:
        if block.type == "text":
            print(block.text)


if __name__ == "__main__":
    main()
