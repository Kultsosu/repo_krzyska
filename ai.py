import json
import os
from urllib.request import Request, urlopen
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

def zapytaj_ai(pytanie):
    baza = os.environ.get(
        "OPENAI_BASE_URL",
        "https://api.openai.com/v1"
    )

    klucz = os.environ["OPENAI_API_KEY"]

    sciezka = Path(__file__).with_name("nauczyciele.json")

    with open(sciezka, encoding="utf-8") as plik:
        wiedza = json.load(plik)

    instrukcja = (
        "Jesteś asystentem strony internetowej o nauczycielach. "
        "Odpowiadaj po polsku na pytania dotyczące szkoły i nauczycieli. "
        "Korzystaj z poniższych informacji. "
        "Jeśli nie znasz odpowiedzi, powiedz to i nie zmyślaj faktów. "
        "Informacje o szkole i nauczycielach: "
        "Odpowiadaj zwykłym tekstem, bez formatowania Markdown. "
        + json.dumps(wiedza, ensure_ascii=False)
    )

    dane = {
        "model": "gpt-6-luna",
        "instructions": instrukcja,
        "input": pytanie
    }

    naglowki = {
        "Authorization": f"Bearer {klucz}",
        "Content-Type": "application/json"
    }

    zad = Request(
        f"{baza}/responses",
        json.dumps(dane).encode(),
        naglowki
    )

    with urlopen(zad, timeout=60) as r:
        odp = json.load(r)

    for element in odp.get("output", []):
        for fragment in element.get("content", []):
            if fragment.get("type") == "output_text":
                return fragment["text"]

    print("Status odpowiedzi:", odp.get("status"))
    return "AI nie zwróciło odpowiedzi tekstowej. Spróbuj ponownie."


if __name__ == "__main__":
    print(zapytaj_ai("Jaka jest stolica Polski?"))