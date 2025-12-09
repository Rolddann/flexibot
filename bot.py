from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)
import os

# ---------------- CONFIG (IMPORTANTE PARA RAILWAY) ---------------- #

TOKEN = os.getenv("TOKEN")   # Railway leerá tu token desde Variables


# ---------------- MENÚ PRINCIPAL ---------------- #

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Netflix", callback_data="netflix"),
         InlineKeyboardButton("Disney+", callback_data="disney")],

        [InlineKeyboardButton("Amazon Prime", callback_data="prime"),
         InlineKeyboardButton("DAZN", callback_data="dazn")],

        [InlineKeyboardButton("Crunchyroll", callback_data="crunchy")],

        [InlineKeyboardButton("⬅️ Volver al menú", callback_data="menu")]
    ]

    reply = InlineKeyboardMarkup(keyboard)

    if update.callback_query:
        await update.callback_query.edit_message_text(
            "🎬 *Panel FlexiAccounts*\n\nSelecciona una plataforma:",
            reply_markup=reply,
            parse_mode="Markdown"
        )
    else:
        await update.message.reply_text(
            "🎬 *Panel FlexiAccounts*\n\nSelecciona una plataforma:",
            reply_markup=reply,
            parse_mode="Markdown"
        )


# ---------------- RESPUESTAS A LOS BOTONES ---------------- #

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "menu":
        return await start(update, context)

    plataformas = {
        "netflix":     ("🍿 *Netflix*", "30€ al año"),
        "disney":      ("🐭 *Disney+*", "30€ al año"),
        "prime":       ("📦 *Amazon Prime Video*", "5€ al mes"),
        "dazn":        ("🥊 *DAZN*", "25€ al año"),
        "crunchy":     ("🟠 *Crunchyroll*", "20€ al año")
    }

    if data in plataformas:
        titulo, texto = plataformas[data]
        return await query.edit_message_text(
            f"{titulo}\n\n{texto}\n\n👤 *Contacto administrador:* @Rolddan",
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton("⬅️ Volver", callback_data="menu")]]
            ),
            parse_mode="Markdown"
        )


# ---------------- BIENVENIDA AUTOMÁTICA ---------------- #

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for user in update.message.new_chat_members:
        await update.message.reply_text(
            f"👋 ¡Bienvenido {user.full_name}!\nAquí tienes el menú de FlexiAccounts:"
        )
        await start(update, context)


# ---------------- INICIAR EL BOT ---------------- #

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))

app.run_polling()

