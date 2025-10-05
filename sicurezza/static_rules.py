from datetime import datetime, timedelta
from config import WHITELIST_IP, SOGLIA_ACCESSI, INTERVALLO_MINUTI, ORARI_INSOLITI

def normalizza_mese(mese):
    mesi_map = {
        "Gen": "Jan", "Feb": "Feb", "Mar": "Mar", "Apr": "Apr", "Mag": "May",
        "Giu": "Jun", "Lug": "Jul", "Ago": "Aug", "Set": "Sep", "Ott": "Oct",
        "Nov": "Nov", "Dic": "Dec",
        "Jan": "Jan", "Feb": "Feb", "Mär": "Mar", "Apr": "Apr", "Mai": "May",
        "Jun": "Jun", "Jul": "Jul", "Aug": "Aug", "Sep": "Sep", "Okt": "Oct",
        "Nov": "Nov", "Dez": "Dec"
    }
    return mesi_map.get(mese, mese)


def accessi_frequenti(accessi):
    ip_map = {}
    sospetti = []

    for mese, giorno, ora, ip in accessi:
        mese = normalizza_mese(mese)
        timestamp = datetime.strptime(f"{mese} {giorno} {ora}", "%b %d %H:%M:%S")
        ip_map.setdefault(ip, []).append(timestamp)

    for ip, times in ip_map.items():
        times.sort()
        for i in range(len(times)):
            count = 1
            for j in range(i+1, len(times)):
                if (times[j] - times[i]).total_seconds() <= INTERVALLO_MINUTI * 60:
                    count += 1
                else:
                    break
            if count > SOGLIA_ACCESSI:
                sospetti.append(ip)
                break
    return sospetti

def accessi_notturni(accessi):
    sospetti = []
    for mese, giorno, ora, ip in accessi:
        h = int(ora.split(":")[0])
        if h >= ORARI_INSOLITI[0] and h < ORARI_INSOLITI[1]:
            sospetti.append((ip, f"{mese} {giorno} {ora}"))
    return sospetti

def ip_non_autorizzati(accessi):
    return [ip for _, _, _, ip in accessi if ip not in WHITELIST_IP]


