# Bot Telegram - Gerenciador de Saldo com Pix

Um bot completo para Telegram que permite gerenciar saldo de usuários com suporte a pagamentos via Pix (manual e QR Code).

## 🎯 Funcionalidades

- **Comando /start**: Mensagem de boas-vindas com menu principal
- **Menu Principal**: Navegação intuitiva com botões inline
- **Adicionar Saldo**: Dois métodos de pagamento via Pix:
  - **Pix Manual (Copia e Cola)**: Exibe a chave Pix para transferência manual
  - **Pix QR Code**: Gera e envia QR Code para escaneamento
- **Perfil do Usuário**: Exibe informações e saldo atual
- **Suporte**: Informações de contato e atendimento
- **Regras e Avisos**: Termos de serviço e políticas do bot
- **Comando /pix**: Atalho rápido para adicionar saldo (ex: `/pix 10`)

## 📋 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Token de bot do Telegram (obtenha em [@BotFather](https://t.me/BotFather))

## 🚀 Instalação

### 1. Clonar ou baixar o projeto

```bash
cd telegram-pix-bot
```

### 2. Criar ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e preencha com suas informações:

```bash
cp .env.example .env
```

Edite o arquivo `.env` com:
- `BOT_TOKEN`: Token obtido do BotFather
- `PIX_KEY`: Sua chave Pix (CPF, CNPJ, email ou telefone)
- `SUPPORT_CHAT_ID`: ID do seu chat (opcional)
- `SUPPORT_EMAIL`: Email de suporte
- `SUPPORT_USERNAME`: Seu usuário no Telegram

## 🔧 Configuração

### Obter Token do Bot

1. Abra o Telegram e procure por [@BotFather](https://t.me/BotFather)
2. Envie o comando `/newbot`
3. Escolha um nome para seu bot
4. Escolha um username para seu bot (deve terminar em "bot")
5. Copie o token fornecido e coloque em `.env`

### Configurar Chave Pix

A chave Pix pode ser:
- **CPF**: 12345678900
- **CNPJ**: 12345678000190
- **Email**: seu@email.com
- **Telefone**: +5511999999999

## 📝 Como Usar

### Iniciar o bot

```bash
source venv/bin/activate  # Ativar ambiente virtual
python3 bot.py
```

### Comandos disponíveis

| Comando | Descrição |
|---------|-----------|
| `/start` | Inicia o bot e exibe o menu principal |
| `/menu` | Exibe o menu principal |
| `/pix <valor>` | Atalho para adicionar saldo (ex: `/pix 10`) |

### Fluxo de Uso

1. **Usuário inicia o bot** com `/start`
2. **Menu principal** é exibido com opções:
   - 💰 Adicionar Saldo
   - 💎 Seu Perfil
   - 🆘 Suporte
   - ⚠️ Aviso e regras
3. **Ao clicar em "Adicionar Saldo"**:
   - Escolhe entre Pix Manual ou QR Code
   - Recebe instruções ou QR Code
   - Realiza o pagamento
4. **Saldo é atualizado** automaticamente (simulado)

## 🏗️ Estrutura do Projeto

```
telegram-pix-bot/
├── bot.py                 # Arquivo principal do bot
├── requirements.txt       # Dependências do projeto
├── .env.example          # Exemplo de variáveis de ambiente
├── .env                  # Variáveis de ambiente (não versionar)
└── README.md             # Este arquivo
```

## 🔐 Segurança

- **Nunca** compartilhe seu `BOT_TOKEN`
- **Nunca** faça commit do arquivo `.env` no Git
- Use `.env.example` como template
- Adicione `.env` ao `.gitignore`

## 📚 Dependências

- **python-telegram-bot**: Biblioteca oficial para criar bots no Telegram
- **qrcode**: Geração de QR Codes
- **pillow**: Processamento de imagens
- **python-dotenv**: Carregamento de variáveis de ambiente

## 🛠️ Personalização

### Mudar Mensagens

Edite as strings de texto em `bot.py` nas funções correspondentes:
- `start()`: Mensagem de boas-vindas
- `mostrar_suporte()`: Informações de suporte
- `mostrar_regras()`: Regras e avisos

### Adicionar Novos Botões

No dicionário `keyboard`, adicione novos `InlineKeyboardButton`:

```python
keyboard = [
    [InlineKeyboardButton("Novo Botão", callback_data="novo_botao")],
]
```

### Integrar com Banco de Dados

Substitua o dicionário `user_data` por uma conexão com banco de dados (SQLite, PostgreSQL, etc.)

## 🐛 Troubleshooting

### Erro: "Invalid token"
- Verifique se o token em `.env` está correto
- Certifique-se de que copiou o token completo do BotFather

### Erro: "Webhook already set"
- Se usar webhook, certifique-se de que não há outro bot usando a mesma URL
- Use `polling` (padrão) para desenvolvimento local

### QR Code não aparece
- Verifique se a biblioteca `qrcode` e `pillow` estão instaladas
- Tente reinstalar: `pip install --upgrade qrcode pillow`

## 📞 Suporte

Para dúvidas sobre a biblioteca `python-telegram-bot`, consulte a [documentação oficial](https://python-telegram-bot.readthedocs.io/).

## 📄 Licença

Este projeto é fornecido como está, sem garantias. Use por sua conta e risco.

## 🤝 Contribuições

Sinta-se livre para fazer fork, melhorar e enviar pull requests!

---

**Desenvolvido com ❤️ usando python-telegram-bot**
