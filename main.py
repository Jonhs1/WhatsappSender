import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Configuração de logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# Carrega variáveis do .env
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")

LIMITE_ENVIOS = 3


def buscar_contatos(supabase: Client) -> list[dict]:
    """Busca até 3 contatos ativos no Supabase."""
    try:
        resposta = (
            supabase.table("contatos")
            .select("nome, telefone")
            .eq("ativo", True)
            .limit(LIMITE_ENVIOS)
            .execute()
        )
        contatos = resposta.data
        logger.info(f"{len(contatos)} contato(s) encontrado(s) no banco.")
        return contatos
    except Exception as e:
        logger.error(f"Erro ao buscar contatos no Supabase: {e}")
        return []


def enviar_mensagem(nome: str, telefone: str) -> bool:
    """Envia mensagem personalizada via Z-API."""
    url = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}/send-text"

    mensagem = f"Olá, {nome} tudo bem com você?"

    payload = {
        "phone": telefone,
        "message": mensagem,
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
        logger.info(f"✅ Mensagem enviada para {nome} ({telefone})")
        return True
    except requests.exceptions.HTTPError as e:
        logger.error(f"❌ Erro HTTP ao enviar para {nome}: {e} | Resposta: {response.text}")
    except requests.exceptions.ConnectionError:
        logger.error(f"❌ Erro de conexão ao enviar para {nome}. Verifique a internet.")
    except requests.exceptions.Timeout:
        logger.error(f"❌ Timeout ao enviar para {nome}.")
    except Exception as e:
        logger.error(f"❌ Erro inesperado ao enviar para {nome}: {e}")

    return False


def main():
    logger.info("=== Iniciando envio de mensagens ===")

    # Valida variáveis de ambiente
    variaveis = [SUPABASE_URL, SUPABASE_KEY, ZAPI_INSTANCE_ID, ZAPI_TOKEN]
    if not all(variaveis):
        logger.error("Variáveis de ambiente incompletas. Verifique o arquivo .env")
        return

    # Conecta ao Supabase
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

    # Busca contatos
    contatos = buscar_contatos(supabase)

    if not contatos:
        logger.warning("Nenhum contato ativo encontrado. Encerrando.")
        return

    # Envia mensagens
    enviados = 0
    for contato in contatos:
        nome = contato.get("nome", "").strip()
        telefone = contato.get("telefone", "").strip()

        if not nome or not telefone:
            logger.warning(f"Contato com dados incompletos ignorado: {contato}")
            continue

        sucesso = enviar_mensagem(nome, telefone)
        if sucesso:
            enviados += 1

    logger.info(f"=== Concluído: {enviados}/{len(contatos)} mensagens enviadas ===")


if __name__ == "__main__":
    main()