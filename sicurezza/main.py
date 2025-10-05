from db_loader import carica_accessi
from static_rules import accessi_frequenti, accessi_notturni, ip_non_autorizzati
from ai_detector import rileva_anomalie, calcola_rischio

def main():
    accessi = carica_accessi()

    print("🔒 Regole statiche:")
    print(" - Accessi frequenti:", accessi_frequenti(accessi))
    print(" - Accessi notturni:", accessi_notturni(accessi))
    print(" - IP non autorizzati:", ip_non_autorizzati(accessi))

    print("\n🧠 Intelligenza artificiale:")
    sospetti_ai = rileva_anomalie(accessi)

    # Calcola rischio per ogni accesso sospetto
    sospetti_con_rischio = [(s, calcola_rischio(s)) for s in sospetti_ai]

    print("\n📊 Rischi calcolati per ogni accesso sospetto:")
    for accesso, rischio in sospetti_con_rischio:
        print(f" - Accesso: {accesso} → Rischio: {rischio}")


if __name__ == "__main__":
    main()




