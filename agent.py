import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """Sei un assistente AI utile e preciso.
Rispondi sempre in modo chiaro e conciso."""


def run_agent(user_message: str) -> str:
    """Invia un messaggio all'agente e restituisce la risposta."""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )
    return response.content[0].text


def main():
    print("Agente Claude avviato. Scrivi 'esci' per terminare.\n")
    while True:
        user_input = input("Tu: ").strip()
        if user_input.lower() in ("esci", "exit", "quit"):
            print("Arrivederci!")
            break
        if not user_input:
            continue
        risposta = run_agent(user_input)
        print(f"Agente: {risposta}\n")


if __name__ == "__main__":
    main()
