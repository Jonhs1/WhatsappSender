# 📱 WhatsApp Sender — Supabase + Z-API

> Lê contatos cadastrados no Supabase e envia mensagens personalizadas via WhatsApp usando a Z-API.

---

## ✨ Funcionalidades

- ✅ Busca contatos diretamente do banco de dados (Supabase)
- ✅ Envia mensagens personalizadas com o nome de cada contato
- ✅ Suporte a até 3 envios por execução
- ✅ Logs detalhados de sucesso e erro
- ✅ Variáveis de ambiente via `.env` (sem expor credenciais)

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Uso |
|---|---|
| [Python 3](https://python.org) | Linguagem principal |
| [Supabase](https://supabase.com) | Banco de dados dos contatos |
| [Z-API](https://z-api.io) | Envio de mensagens via WhatsApp |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Gerenciamento de variáveis de ambiente |
| [requests](https://pypi.org/project/requests/) | Requisições HTTP para a Z-API |

---

## 📁 Estrutura do projeto

```
whatsapp-sender/
├── main.py           # Código principal
├── .env              # Variáveis de ambiente (não subir no Git)
├── .env.example      # Modelo de variáveis de ambiente
├── .gitignore        # Arquivos ignorados pelo Git
├── README.md         # Documentação
└── requirements.txt  # Dependências do projeto
```

---

## 🗄️ Setup da tabela no Supabase

Crie um projeto gratuito em [supabase.com](https://supabase.com) e crie uma tabela chamada `contatos` com as seguintes colunas:

| Coluna | Tipo | Descrição |
|---|---|---|
| `id` | `int8` | Gerado automaticamente |
| `nome` | `text` | Nome do contato |
| `telefone` | `text` | Número com DDI + DDD (ex: `5511987654321`) |
| `ativo` | `bool` | `true` = receberá a mensagem |

### Exemplo de dados

| nome | telefone | ativo |
|---|---|---|
| João Silva | 5511987654321 | true |
| Maria Souza | 5511976543210 | true |
| Pedro Lima | 5511965432109 | true |

> ⚠️ O telefone deve conter o código do país + DDD + número, sem espaços ou caracteres especiais.

---

## ⚙️ Variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e preencha com suas credenciais:

```bash
cp .env.example .env
```

```env
# Supabase
SUPABASE_URL=https://seu-projeto.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6...

# Z-API
ZAPI_INSTANCE_ID=seu_instance_id
ZAPI_TOKEN=seu_token
```

### Onde encontrar cada credencial

**Supabase:**
- Acesse **Project Settings → API → Legacy anon, service_role API keys**
- Copie a `Project URL` e a chave `anon / public`

**Z-API:**
- Acesse seu painel em [z-api.io](https://z-api.io)
- Clique na sua instância e copie o `Instance ID` e o `Token`

---

## 🚀 Como rodar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/whatsapp-sender.git
cd whatsapp-sender
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

> No Windows, use `py` no lugar de `python/pip` se necessário.

### 3. Configure o `.env`

Preencha o arquivo `.env` com suas credenciais conforme descrito acima.

### 4. Execute

```bash
python main.py
```

---

## 📋 Exemplo de saída

```
2024-01-15 10:30:00 [INFO] === Iniciando envio de mensagens ===
2024-01-15 10:30:01 [INFO] 3 contato(s) encontrado(s) no banco.
2024-01-15 10:30:02 [INFO] ✅ Mensagem enviada para João Silva (5511987654321)
2024-01-15 10:30:03 [INFO] ✅ Mensagem enviada para Maria Souza (5511976543210)
2024-01-15 10:30:04 [INFO] ✅ Mensagem enviada para Pedro Lima (5511965432109)
2024-01-15 10:30:04 [INFO] === Concluído: 3/3 mensagens enviadas ===
```

---

## 🔒 Segurança

- O arquivo `.env` está listado no `.gitignore` e **nunca deve ser enviado ao GitHub**
- Use sempre a chave `anon` do Supabase — nunca a `service_role`
- Não compartilhe seu Token da Z-API publicamente

---

## 📜 Autor

Projeto desenvolvido por **João Victor Miranda**