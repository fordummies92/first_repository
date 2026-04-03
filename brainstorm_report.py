import os
import random
from datetime import datetime
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

TOPICS = [
    "Il futuro delle città galleggianti",
    "Un'app per comunicare con le piante",
    "Un sistema scolastico senza voti",
    "Turismo interplanetario low-cost",
    "Un social network solo per sogni",
    "Biblioteche di esperienze sensoriali",
    "Cucina molecolare per bambini",
    "Architettura ispirata alle colonie di formiche",
]

SYSTEM_PROMPT = """Sei un esperto facilitatore di brainstorming creativo.
Il tuo compito è generare un report di brainstorming ricco, creativo e strutturato.
Usa markdown con sezioni chiare, emoji appropriate, e idee originali.
Sii entusiasta e visionario."""


def brainstorm(topic: str) -> str:
    prompt = f"""Conduci una sessione di brainstorming completa sul tema:
**{topic}**

Il report deve includere:
1. **Introduzione** — perché questo tema è interessante oggi
2. **Idee principali** (almeno 6, numerate)
3. **Sfide e ostacoli** da superare
4. **Opportunità nascoste** che potrebbero sorprendere
5. **Un'idea folle ma possibile** — la più audace di tutte
6. **Prossimi passi** concreti per chi volesse approfondire

Sii creativo, concreto e ispirante."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text


def generate_report(topic: str, content: str) -> str:
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    return f"""# Brainstorming Report
**Tema:** {topic}
**Data:** {date_str}
**Generato da:** Claude (claude-sonnet-4-6)

---

{content}

---
*Report generato automaticamente con `brainstorm_report.py`*
"""


def main():
    topic = random.choice(TOPICS)
    print(f"Tema selezionato: {topic}\n")
    print("Brainstorming in corso...")

    content = brainstorm(topic)
    report = generate_report(topic, content)

    filename = f"brainstorm_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    output_path = os.path.join(os.path.dirname(__file__), filename)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"\nReport salvato in: {filename}")
    print("\n" + "=" * 60)
    print(report)


if __name__ == "__main__":
    main()
