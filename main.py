import requests
import datetime
import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()

# Lê a chave da API do .env
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("⚠️ A variável OPENAI_API_KEY não foi encontrada no .env!")

# Endpoint da OpenAI
url = "https://api.openai.com/dashboard/billing/credit_grants"

headers = {
    "Authorization": f"Bearer {OPENAI_API_KEY}",
}

def verificar_creditos():
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Erro ao consultar créditos: {response.status_code}")
        print(response.text)
        return

    data = response.json()

    total = data.get("total_granted", 0)
    usado = data.get("total_used", 0)
    restante = data.get("total_available", 0)
    vencimento = data.get("grants", {}).get("data", [{}])[0].get("expires_at", None)

    print(f"\n🔎 Créditos OpenAI:")
    print(f"→ Total recebido:    ${total:.2f}")
    print(f"→ Total usado:       ${usado:.2f}")
    print(f"→ Disponível agora:  ${restante:.2f}")

    if vencimento:
        expira_em = datetime.datetime.fromtimestamp(vencimento)
        print(f"→ Expira em:         {expira_em.strftime('%Y-%m-%d %H:%M:%S')}")

    if restante < 1.00:
        print("\n⚠️  Atenção: você está com menos de $1 em crédito!")

if __name__ == "__main__":
    verificar_creditos()
