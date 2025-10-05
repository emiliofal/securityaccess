from sklearn.ensemble import IsolationForest
import numpy as np
from config import WHITELIST_IP

def calcola_rischio(accesso):
    mese, giorno, ora, ip = accesso
    rischio = 0

    # IP non in whitelist → +2
    if ip not in WHITELIST_IP:
        rischio += 2

    # Orario notturno → +1
    h = int(ora.split(":")[0])
    if h < 6 or h > 22:
        rischio += 1

    # Accessi da IP diversi → +1 (puoi raffinare)
    # Accessi ravvicinati → +1 (se hai timestamp)

    return rischio


def rileva_anomalie(accessi):
    dati = []
    for mese, giorno, ora, ip in accessi:
        h, m, s = map(int, ora.split(":"))
        tempo = h * 3600 + m * 60 + s
        ip_val = sum([int(x) for x in ip.split(".")])
        dati.append([tempo, ip_val])

    model = IsolationForest(contamination=0.05)
    pred = model.fit_predict(np.array(dati))
    return [accessi[i] for i in range(len(pred)) if pred[i] == -1]


