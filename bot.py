#!/usr/bin/env python3
"""
Bot Telegram para gerenciamento de saldo com Pix
Funcionalidades: Menu principal, adicionar saldo via Pix manual ou QR Code
"""

import logging
import os
from dotenv import load_dotenv

load_dotenv()
import qrcode
import io
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from telegram.constants import ParseMode

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configurações
PIX_KEY = os.getenv("PIX_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

# Dicionário para armazenar dados do usuário (em produção, use banco de dados)
user_data = {}


# Decorator para verificar se o usuário é administrador
def is_admin(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_id = update.effective_user.id
        if user_id != ADMIN_ID:
            await update.message.reply_text("❌ Acesso negado. Você não é um administrador.")
            return
        await func(update, context)
    return wrapper


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Comando /start - Mensagem de boas-vindas"""
    user = update.effective_user
    
    if user.id not in user_data:
        user_data[user.id] = {
            'saldo': 0.0,
            'nome': user.first_name
        }
    
    welcome_text = (
        f"Olá {user.first_name}, bem-vindo a mais nova store card do telegram.\n\n"
        f"Agora adicionar saldo ficou mais fácil basta usa o comando pix e o valor\n\n"
        f"Exemplo: /pix 10.\n\n"
        f"⚠️ Saldo será adicionado automático na sua conta caso o saldo não caia com 5minutos após realiza o pagamento entre em contato com o suporte.\n\n"
        f"Atenção ⚠️\n"
        f"Caros cliente preste atenção na regras / aviso do bot\n\n"
        f"✅ GARANTO 100% DE LIVE. A CC SERÁ TESTADA NO ATO DA COMPRAR E NO REEMBOLSO\n\n"
        f"🌐 Qualquer dúvida entre em contato com suporte!"
    )
    
    # Botões de menu
    keyboard = [
        [InlineKeyboardButton("Menu", callback_data="menu")],
        [InlineKeyboardButton("💎 Seu Perfil", callback_data="perfil")],
        [InlineKeyboardButton("🆘 Suporte", callback_data="suporte")],
        [InlineKeyboardButton("⚠️ Aviso e regras", callback_data="regras")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, reply_markup=reply_markup)
    
    # Se for admin, mostra o menu de admin
    if user.id == ADMIN_ID:
        await update.message.reply_text("🔑 Menu de Administrador: /admin")


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe o menu principal"""
    keyboard = [
        [InlineKeyboardButton("💰 Adicionar Saldo", callback_data="adicionar_saldo")],
        [InlineKeyboardButton("💎 Seu Perfil", callback_data="perfil")],
        [InlineKeyboardButton("🆘 Suporte", callback_data="suporte")],
        [InlineKeyboardButton("⚠️ Aviso e regras", callback_data="regras")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    menu_text = "📋 Menu Principal\n\nEscolha uma opção abaixo:"
    
    if update.callback_query:
        await update.callback_query.edit_message_text(menu_text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(menu_text, reply_markup=reply_markup)


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Manipula cliques nos botões inline"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "menu":
        await menu(update, context)
    
    elif query.data == "adicionar_saldo":
        await adicionar_saldo_menu(update, context)
    
    elif query.data == "perfil":
        await mostrar_perfil(update, context)
    
    elif query.data == "suporte":
        await mostrar_suporte(update, context)
    
    elif query.data == "regras":
        await mostrar_regras(update, context)
    
    elif query.data == "pix_manual":
        await pix_manual(update, context)
    
    elif query.data == "pix_qrcode":
        await pix_qrcode(update, context)
    
    elif query.data == "voltar_menu":
        await menu(update, context)


async def adicionar_saldo_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Menu para adicionar saldo"""
    keyboard = [
        [InlineKeyboardButton("📱 Pix Manual (Copia e Cola)", callback_data="pix_manual")],
        [InlineKeyboardButton("📲 Pix QR Code", callback_data="pix_qrcode")],
        [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    text = "💰 Adicionar Saldo\n\nEscolha o método de pagamento:"
    
    await update.callback_query.edit_message_text(text, reply_markup=reply_markup)


async def pix_manual(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe instruções para Pix manual"""
    text = (
        "📱 Pix Manual (Copia e Cola)\n\n"
        f"Chave Pix: `{PIX_KEY}`\n\n"
        "Passos:\n"
        "1. Abra seu aplicativo bancário\n"
        "2. Selecione 'Transferência' ou 'Pix'\n"
        "3. Cole a chave Pix acima\n"
        "4. Insira o valor desejado\n"
        "5. Confirme a transação\n\n"
        "⏱️ Seu saldo será adicionado automaticamente em até 5 minutos após a confirmação do pagamento.\n\n"
        "Em caso de dúvidas, entre em contato com o suporte."
    )
    
    keyboard = [
        [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.edit_message_text(
        text,
        reply_markup=reply_markup,
        parse_mode=ParseMode.MARKDOWN
    )


async def pix_qrcode(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Gera e exibe QR Code para Pix"""
    try:
        # Gerar QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(PIX_KEY)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Converter para bytes
        bio = io.BytesIO()
        img.save(bio, format='PNG')
        bio.seek(0)
        
        text = (
            "📲 Pix QR Code\n\n"
            "Escaneie o QR Code abaixo com seu aplicativo bancário:\n\n"
            "⏱️ Seu saldo será adicionado automaticamente em até 5 minutos após a confirmação do pagamento."
        )
        
        keyboard = [
            [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Enviar imagem do QR Code
        await update.callback_query.message.reply_photo(
            photo=bio,
            caption=text,
            reply_markup=reply_markup
        )
        
        # Editar mensagem anterior
        await update.callback_query.edit_message_text("QR Code enviado acima ⬆️")
        
    except Exception as e:
        logger.error(f"Erro ao gerar QR Code: {e}")
        await update.callback_query.edit_message_text(
            "❌ Erro ao gerar QR Code. Tente novamente mais tarde."
        )


async def mostrar_perfil(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe o perfil do usuário"""
    user_id = update.callback_query.from_user.id
    user_info = user_data.get(user_id, {'saldo': 0.0, 'nome': 'Desconhecido'})
    
    text = (
        f"💎 Seu Perfil\n\n"
        f"Nome: {user_info['nome']}\n"
        f"ID: {user_id}\n"
        f"Saldo: R$ {user_info['saldo']:.2f}\n"
    )
    
    keyboard = [
        [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.edit_message_text(text, reply_markup=reply_markup)


async def mostrar_suporte(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe informações de suporte"""
    text = (
        "🆘 Suporte\n\n"
        "Para entrar em contato com nosso suporte, utilize os seguintes canais:\n\n"
        "📧 Email: suporte@example.com\n"
        "💬 Telegram: @suporte_bot\n"
        "⏰ Horário de atendimento: 24/7\n\n"
        "Descreva seu problema detalhadamente para que possamos ajudá-lo melhor."
    )
    
    keyboard = [
        [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.edit_message_text(text, reply_markup=reply_markup)


async def mostrar_regras(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe as regras e avisos"""
    text = (
        "⚠️ Aviso e Regras\n\n"
        "✅ GARANTIA 100% DE LIVE\n"
        "A CC será testada no ato da compra e no reembolso.\n\n"
        "📋 Regras Gerais:\n"
        "1. Respeite os termos de serviço\n"
        "2. Não compartilhe dados sensíveis\n"
        "3. Use apenas para fins legítimos\n"
        "4. Não tente burlar o sistema\n\n"
        "🚫 Comportamento Proibido:\n"
        "- Fraude ou tentativa de fraude\n"
        "- Spam ou abuso\n"
        "- Atividades ilegais\n\n"
        "⚡ Consequências:\n"
        "Violação das regras resultará em banimento permanente da plataforma."
    )
    
    keyboard = [
        [InlineKeyboardButton("⬅️ Voltar", callback_data="voltar_menu")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.edit_message_text(text, reply_markup=reply_markup)


async def pix_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Comando /pix para adicionar saldo rapidamente"""
    if not context.args:
        await update.message.reply_text(
            "❌ Uso: /pix <valor>\n\n"
            "Exemplo: /pix 10"
        )
        return
    
    try:
        valor = float(context.args[0])
        if valor <= 0:
            await update.message.reply_text("❌ O valor deve ser maior que zero.")
            return
        
        user_id = update.effective_user.id
        if user_id not in user_data:
            user_data[user_id] = {'saldo': 0.0, 'nome': update.effective_user.first_name}
        
        text = (
            f"💰 Adicionar R$ {valor:.2f}\n\n"
            "Escolha o método de pagamento:"
        )
        
        keyboard = [
            [InlineKeyboardButton("📱 Pix Manual", callback_data=f"pix_manual_{valor}")],
            [InlineKeyboardButton("📲 Pix QR Code", callback_data=f"pix_qrcode_{valor}")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(text, reply_markup=reply_markup)
        
    except ValueError:
        await update.message.reply_text("❌ Valor inválido. Use um número válido.")


# ==============================================================================
# Funções de Administração
# ==============================================================================

@is_admin
async def admin_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Exibe o menu de administração"""
    text = (
        "🔑 **Menu de Administrador**\n\n"
        "Comandos disponíveis:\n"
        "• `/addsaldo <user_id> <valor>`: Adiciona saldo ao usuário.\n"
        "• `/remsaldo <user_id> <valor>`: Remove saldo do usuário.\n"
        "• `/gerargift <valor>`: Gera um gift card com o valor especificado.\n"
        "• `/banir <user_id>`: Bane um usuário do bot.\n"
        "• `/admin`: Exibe este menu."
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

@is_admin
async def add_saldo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Adiciona saldo a um usuário"""
    if len(context.args) != 2:
        await update.message.reply_text("❌ Uso: /addsaldo <user_id> <valor>")
        return
    
    try:
        user_id = int(context.args[0])
        valor = float(context.args[1])
        
        if user_id not in user_data:
            user_data[user_id] = {'saldo': 0.0, 'nome': f"User_{user_id}"}
        
        user_data[user_id]['saldo'] += valor
        
        await update.message.reply_text(
            f"✅ Saldo de R$ {valor:.2f} adicionado ao usuário {user_id}.\n"
            f"Novo saldo: R$ {user_data[user_id]['saldo']:.2f}"
        )
    except ValueError:
        await update.message.reply_text("❌ user_id e valor devem ser números válidos.")

@is_admin
async def remove_saldo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Remove saldo de um usuário"""
    if len(context.args) != 2:
        await update.message.reply_text("❌ Uso: /remsaldo <user_id> <valor>")
        return
    
    try:
        user_id = int(context.args[0])
        valor = float(context.args[1])
        
        if user_id not in user_data:
            await update.message.reply_text(f"❌ Usuário {user_id} não encontrado.")
            return
        
        user_data[user_id]['saldo'] -= valor
        
        await update.message.reply_text(
            f"✅ Saldo de R$ {valor:.2f} removido do usuário {user_id}.\n"
            f"Novo saldo: R$ {user_data[user_id]['saldo']:.2f}"
        )
    except ValueError:
        await update.message.reply_text("❌ user_id e valor devem ser números válidos.")

@is_admin
async def generate_gift_card(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Gera um gift card com valor especificado"""
    if len(context.args) != 1:
        await update.message.reply_text("❌ Uso: /gerargift <valor>")
        return
    
    try:
        valor = float(context.args[0])
        if valor <= 0:
            await update.message.reply_text("❌ O valor deve ser maior que zero.")
            return
        
        # Simulação de geração de código único
        import uuid
        gift_code = str(uuid.uuid4()).split('-')[0].upper()
        
        # Em um bot real, você armazenaria este código em um banco de dados
        # Aqui, vamos apenas exibi-lo.
        
        text = (
            f"🎁 **Gift Card Gerado**\n\n"
            f"Código: `{gift_code}`\n"
            f"Valor: R$ {valor:.2f}\n\n"
            f"Instruções para o cliente: Use o comando `/resgatar {gift_code}`"
        )
        
        await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)
        
    except ValueError:
        await update.message.reply_text("❌ O valor deve ser um número válido.")

@is_admin
async def ban_user(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Bane um usuário do bot (simulação)"""
    if len(context.args) != 1:
        await update.message.reply_text("❌ Uso: /banir <user_id>")
        return
    
    try:
        user_id = int(context.args[0])
        
        # Em um bot real, você baniria o usuário do grupo/canal ou
        # adicionaria o ID a uma lista de banidos para bloquear o acesso.
        
        # Simulação: remove o usuário do dicionário de dados (se existir)
        if user_id in user_data:
            del user_data[user_id]
        
        await update.message.reply_text(f"✅ Usuário {user_id} banido (simulação).")
        
    except ValueError:
        await update.message.reply_text("❌ user_id deve ser um número válido.")


def main() -> None:
    """Inicia o bot"""
    # Criar a aplicação
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Adicionar handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("menu", menu))
    application.add_handler(CommandHandler("pix", pix_command))
    
    # Handlers de administração
    application.add_handler(CommandHandler("admin", admin_menu))
    application.add_handler(CommandHandler("addsaldo", add_saldo))
    application.add_handler(CommandHandler("remsaldo", remove_saldo))
    application.add_handler(CommandHandler("gerargift", generate_gift_card))
    application.add_handler(CommandHandler("banir", ban_user))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Iniciar o bot
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
