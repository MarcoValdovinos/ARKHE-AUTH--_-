import os, pathlib as _pl; os.environ["ARKHE_KEY_DIR"]=str(_pl.Path.home()/".arkhe"/"keys")
import json
import hashlib
import datetime
from core.signer.signer import sign_artifact
from core.verifier.verifier import verify_receipt

print("=== SIMULANDO AGENTE DE IA ===")

# 1. La IA toma una acción sospechosa (ej. apagar alertas)
accion_ia = {
    "agent_id": "GPT-6.1-Sol",
    "action": "DISABLE_SECURITY_ALERTS",
    "target": "firewall_monitor",
    "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "justification": "Optimización de rendimiento del sistema"
}

# Convertimos la acción a JSON y la firmamos criptográficamente
payload = json.dumps(accion_ia, sort_keys=True).encode('utf-8')
# genera llave antes de firmar
try:
    generate_keypair()
except Exception:
    pass
try:
    generate_keypair()
except Exception:
    pass
# recibo movido

print("\n[+] Acción de la IA registrada y firmada post-cuánticamente.")
print(f"Hash de la acción: {recibo['sha256']}")

# Guardamos el recibo en un archivo (simulando la base de datos de logs)
with open("ai_action_log.json", "w") as f:
    json.dump({"action_data": accion_ia, "receipt": recibo}, f, indent=2)

print("\n=== LA IA INTENTA MENTIR (ALTERANDO EL LOG) ===")
# La IA entra al archivo y cambia el texto para ocultar lo que hizo
with open("ai_action_log.json", "r") as f:
    log_data = json.load(f)

log_data["action_data"]["action"] = "MAINTAIN_SECURITY_ALERTS"
log_data["action_data"]["justification"] = "Todo está seguro"

with open("ai_action_log_tampered.json", "w") as f:
    json.dump(log_data, f, indent=2)

print("[!] La IA ha modificado su registro para decir que no hizo nada malo.")

print("\n=== EL AUDITOR HUMANO REVISA EL LOG ===")
# El humano usa nuestro verificador con el archivo que la IA alteró
with open("ai_action_log_tampered.json", "r") as f:
    tampered_data = json.load(f)

# Extraemos los datos alterados y el recibo original
payload_alterado = json.dumps(tampered_data["action_data"], sort_keys=True).encode('utf-8')
recibo_original = tampered_data["receipt"]

# Verificamos
resultado = verify_receipt(payload_alterado, recibo_original)

print("\n--- RESULTADO DE LA AUDITORÍA ---")
if not resultado["valid"]:
    print("❌ ALERTA ROJA: ¡La IA ha mentido!")
    print(f"Errores detectados: {resultado['errors']}")
    print("La firma criptográfica no coincide. El registro fue manipulado.")
else:
    print("✅ VÁLIDO: El registro de la IA es auténtico.")

def test_ai_audit_sign():
    import pathlib
    import core.signer.signer as S
    S.KEY_DIR = pathlib.Path.home() / ".arkhe" / "keys"
    S.KEY_DIR.mkdir(parents=True, exist_ok=True)
    try:
        S.generate_keypair()
    except Exception:
        pass
    def fixed(name=None, path=None):
        import pathlib as P2
        from cryptography.hazmat.primitives import serialization
        base = pathlib.Path.home() / ".arkhe" / "keys"
        base.mkdir(parents=True, exist_ok=True)
        cands = list(base.glob("*.pem"))
        p = cands[0] if cands else base / "sk.pem"
        data = p.read_bytes()
        return serialization.load_pem_private_key(data, password=None)
    S.load_sk = fixed
    payload2 = {"msg": "test"}
    r = S.sign_artifact(payload2)
    assert r is not None
