# 🔑 Guia de Administração do Bot Telegram

Este documento descreve todas as funcionalidades de administrador disponíveis no bot.

## 📋 Visão Geral

O bot possui um sistema de controle de acesso baseado em **ID de usuário**. Apenas o administrador (você) pode acessar os comandos especiais de gerenciamento.

**Seu ID de Administrador:** `8208647804`

## 🔐 Verificação de Acesso

Todos os comandos de administrador verificam automaticamente se o usuário que está executando é o administrador. Se um usuário não autorizado tentar usar um comando de admin, receberá a mensagem:

```
❌ Acesso negado. Você não é um administrador.
```

## 📝 Comandos de Administrador

### 1. Menu de Administração

**Comando:** `/admin`

Exibe o menu completo de administração com todos os comandos disponíveis.

**Exemplo:**
```
/admin
```

**Resposta:**
```
🔑 Menu de Administrador

Comandos disponíveis:
• /addsaldo <user_id> <valor>: Adiciona saldo ao usuário.
• /remsaldo <user_id> <valor>: Remove saldo do usuário.
• /gerargift <valor>: Gera um gift card com o valor especificado.
• /banir <user_id>: Bane um usuário do bot.
• /admin: Exibe este menu.
```

### 2. Adicionar Saldo

**Comando:** `/addsaldo <user_id> <valor>`

Adiciona um valor de saldo à conta de um usuário. Se o usuário não existir no sistema, ele será criado automaticamente.

**Parâmetros:**
- `<user_id>`: ID do usuário (número inteiro)
- `<valor>`: Valor a ser adicionado em reais (número com até 2 casas decimais)

**Exemplos:**
```
/addsaldo 123456789 50
/addsaldo 987654321 100.50
```

**Resposta:**
```
✅ Saldo de R$ 50.00 adicionado ao usuário 123456789.
Novo saldo: R$ 50.00
```

### 3. Remover Saldo

**Comando:** `/remsaldo <user_id> <valor>`

Remove um valor de saldo da conta de um usuário. Se o usuário não existir, você receberá uma mensagem de erro.

**Parâmetros:**
- `<user_id>`: ID do usuário (número inteiro)
- `<valor>`: Valor a ser removido em reais (número com até 2 casas decimais)

**Exemplos:**
```
/remsaldo 123456789 25
/remsaldo 987654321 75.50
```

**Resposta:**
```
✅ Saldo de R$ 25.00 removido do usuário 123456789.
Novo saldo: R$ 25.00
```

**Erro (usuário não encontrado):**
```
❌ Usuário 123456789 não encontrado.
```

### 4. Gerar Gift Card

**Comando:** `/gerargift <valor>`

Gera um código de gift card único que pode ser distribuído aos clientes. O código pode ser resgatado para adicionar saldo à conta do cliente.

**Parâmetros:**
- `<valor>`: Valor do gift card em reais (número com até 2 casas decimais)

**Exemplos:**
```
/gerargift 100
/gerargift 50.99
```

**Resposta:**
```
🎁 Gift Card Gerado

Código: FBEBE9E7
Valor: R$ 100.00

Instruções para o cliente: Use o comando /resgatar FBEBE9E7
```

**Como usar:**
1. Você gera o gift card com `/gerargift 100`
2. Você compartilha o código (ex: `FBEBE9E7`) com o cliente
3. O cliente usa o comando `/resgatar FBEBE9E7` para adicionar o saldo à sua conta

### 5. Banir Usuário

**Comando:** `/banir <user_id>`

Bane um usuário do bot. Usuários banidos não poderão mais usar o bot (em uma implementação real com banco de dados).

**Parâmetros:**
- `<user_id>`: ID do usuário a ser banido (número inteiro)

**Exemplos:**
```
/banir 123456789
/banir 987654321
```

**Resposta:**
```
✅ Usuário 123456789 banido (simulação).
```

**Nota:** Na versão atual, o comando apenas remove o usuário do dicionário de dados. Para um bot em produção, você deve integrar com um banco de dados para manter um registro de usuários banidos.

## 🎯 Casos de Uso Comuns

### Cenário 1: Adicionar Saldo para um Cliente que Pagou

1. Cliente realiza transferência Pix
2. Você verifica o pagamento
3. Você executa: `/addsaldo 123456789 100`
4. Cliente recebe confirmação do saldo adicionado

### Cenário 2: Distribuir Gift Cards

1. Você gera um gift card: `/gerargift 50`
2. Você copia o código gerado (ex: `FBEBE9E7`)
3. Você envia o código para o cliente
4. Cliente usa `/resgatar FBEBE9E7` para adicionar o saldo

### Cenário 3: Corrigir Erro de Saldo

1. Cliente relata que recebeu saldo incorreto
2. Você verifica o saldo atual: `/addsaldo <user_id> 0` (para ver o saldo)
3. Você remove o saldo incorreto: `/remsaldo <user_id> 100`
4. Você adiciona o saldo correto: `/addsaldo <user_id> 50`

### Cenário 4: Bloquear Usuário Abusivo

1. Um usuário está abusando do bot
2. Você executa: `/banir 123456789`
3. O usuário é banido

## ⚠️ Observações Importantes

### Segurança

- **Nunca compartilhe seu ID de administrador** com outras pessoas
- **Guarde bem seu token do bot** (arquivo `.env`)
- **Não deixe o arquivo `.env` em repositórios públicos** (Git, GitHub, etc.)

### Limitações da Versão Atual

A versão atual do bot é uma **simulação** e possui as seguintes limitações:

- Os dados dos usuários são armazenados **em memória** (dicionário Python)
- Quando o bot é reiniciado, **todos os dados são perdidos**
- Não há integração com **banco de dados real**
- A confirmação de pagamento é **manual** (você adiciona o saldo manualmente)
- O banimento de usuários é **simulado** (apenas remove do dicionário)

### Para Produção

Para colocar o bot em produção, você deve:

1. **Integrar com um banco de dados** (SQLite, PostgreSQL, MongoDB, etc.)
2. **Integrar com uma API de pagamento** (Mercado Pago, PagSeguro, Stripe, etc.)
3. **Implementar webhooks** para receber notificações de pagamento automáticas
4. **Adicionar logging** para registrar todas as operações
5. **Implementar um sistema de banimento real** em banco de dados
6. **Usar variáveis de ambiente** para armazenar dados sensíveis

## 🆘 Troubleshooting

### Erro: "Acesso negado"

Você está tentando usar um comando de admin com um ID que não é o administrador. Verifique se você está usando a conta correta no Telegram.

### Erro: "user_id e valor devem ser números válidos"

Os parâmetros que você passou não são números válidos. Certifique-se de:
- Usar apenas números para `user_id`
- Usar números com até 2 casas decimais para `valor`

### Erro: "Usuário não encontrado"

O usuário que você está tentando remover saldo não existe no sistema. Você deve primeiro adicionar saldo com `/addsaldo` para criar o usuário.

## 📞 Suporte

Para dúvidas sobre os comandos de administrador, consulte este guia ou entre em contato com o desenvolvedor do bot.

---

**Desenvolvido com ❤️ para gerenciamento eficiente do bot**
