'''imports'''
import anthropic
from dotenv import load_dotenv

load_dotenv()

def main():
    client = anthropic.Anthropic()
    
    message = client.messages.create(
        max_tokens=50,
        model="claude-haiku-4-5",
        system="Responda de maneira muito breve",
        messages=[
            {
                "role": "user",
                "content": "Quanto é 2*5?",
            }
        ]
    )
    
    for block in message.content:
        if block.type == "text":
            print(block.text)

    
    
if __name__ == "__main__":
    main()
