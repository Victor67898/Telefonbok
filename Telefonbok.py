import json
import os

_DATA_FILE = os.path.join(os.path.dirname(__file__), "kontakter.json")

telefonbok = {}


def load_telefonbok():
    global telefonbok
    try:
        with open(_DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                telefonbok = {str(k): str(v) for k, v in data.items()}
            else:
                telefonbok = {}
    except FileNotFoundError:
        telefonbok = {}
    except Exception as e:
        print("Kunde inte läsa kontaktfilen:", e)
        telefonbok = {}


def save_telefonbok():
    try:
        tmp = _DATA_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(telefonbok, f, ensure_ascii=False, indent=2)
        os.replace(tmp, _DATA_FILE)
    except Exception as e:
        print("Kunde inte spara kontaktfilen:", e)


def lagg_till_kontakt():
    namn = input("Ange namn: ")
    nummer = input("Ange telefonnummer: ")
    telefonbok[namn] = nummer
    save_telefonbok()
    print(f"{namn} har lagts till.")

def visa_kontakter():
    if not telefonbok:
        print("Telefonboken är tom.")
    else:
        print("Kontakter:")
        for namn, nummer in telefonbok.items():
            print(f"{namn}: {nummer}")

def sok_kontakt():
    namn = input("Ange namn att söka efter: ")
    if namn in telefonbok:
        print(f"{namn}: {telefonbok[namn]}")
    else:
        print("Kontakt hittades inte.")

def ta_bort_kontakt():
    namn = input("Ange namn att ta bort: ")
    if namn in telefonbok:
        del telefonbok[namn]
        save_telefonbok()
        print(f"{namn} har tagits bort.")
    else:
        print("Kontakt hittades inte.")


def uppdatera_kontakt():
    """Uppdatera namn och/eller nummer för en befintlig kontakt.

    Användaren kan lämna fälten tomma för att behålla nuvarande värden.
    Vid namnbyte hanteras krock med befintligt namn genom att fråga om
    användaren vill skriva över den andra kontakten.
    """
    namn = input("Ange namn att uppdatera: ")
    if namn not in telefonbok:
        print("Kontakt hittades inte.")
        return

    nuvarande_nummer = telefonbok[namn]
    print(f"Nuvarande: {namn}: {nuvarande_nummer}")
    nytt_namn = input(f"Ange nytt namn (tomt för att behålla '{namn}'): ").strip()
    nytt_nummer = input(f"Ange nytt nummer (tomt för att behålla '{nuvarande_nummer}'): ").strip()

    if not nytt_namn:
        nytt_namn = namn
    if not nytt_nummer:
        nytt_nummer = nuvarande_nummer

    # Om användaren byter namn och det nya namnet redan finns
    if nytt_namn != namn and nytt_namn in telefonbok:
        svar = input(f"Det finns redan en kontakt med namnet '{nytt_namn}'. Vill du skriva över den? (j/n): ").strip().lower()
        if svar != 'j':
            print("Uppdatering avbröts.")
            return

    # Utför uppdatering
    telefonbok[nytt_namn] = nytt_nummer
    if nytt_namn != namn:
        # ta bort det gamla namnet
        try:
            del telefonbok[namn]
        except KeyError:
            pass

    save_telefonbok()
    print(f"{nytt_namn} har uppdaterats.")

def meny():
    while True:
        print("\n--- Telefonbok ---")
        print("1. Lägg till kontakt")
        print("2. Visa kontakter")
        print("3. Sök kontakt")
        print("4. Ta bort kontakt")
        print("5. Uppdatera kontakt")
        print("6. Avsluta")

        val = input("Välj ett alternativ: ")

        if val == "1":
            lagg_till_kontakt()
        elif val == "2":
            visa_kontakter()
        elif val == "3":
            sok_kontakt()
        elif val == "4":
            ta_bort_kontakt()
        elif val == "5":
            uppdatera_kontakt()
        elif val == "6":
            save_telefonbok()
            print("Hejdå!")
            break
        else:
            print("Ogiltigt val, försök igen.")


load_telefonbok()


if __name__ == "__main__":
    meny()