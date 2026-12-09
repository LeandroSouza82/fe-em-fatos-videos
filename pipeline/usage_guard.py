"""Trava de uso da voz do Google: contador mensal de caracteres."""
import json, datetime
from config import LEDGER, MONTHLY_CHAR_CAP

class CapExceeded(RuntimeError):
    pass

def _month():
    return datetime.date.today().strftime("%Y-%m")

def _load():
    return json.loads(LEDGER.read_text()) if LEDGER.exists() else {}

def used_this_month():
    return _load().get(_month(), 0)

def reserve(chars, label=""):
    """Bloqueia antes de gastar se o mês passar da trava; senão registra o uso."""
    data = _load(); m = _month(); cur = data.get(m, 0)
    if cur + chars > MONTHLY_CHAR_CAP:
        raise CapExceeded(f"Trava acionada: {cur}+{chars} > {MONTHLY_CHAR_CAP} no mês {m}")
    data[m] = cur + chars
    data.setdefault("log", []).append({"mes": m, "chars": chars, "item": label,
                                       "quando": datetime.datetime.now().isoformat(timespec="seconds")})
    LEDGER.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    return data[m]
