import os
import random
from math import comb
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
MINAS = 5
CASILLAS = 25

def probabilidad_segura(abiertas: int) -> float:
    """Probabilidad de que la siguiente casilla sea segura, suponiendo 5 minas."""
    restantes = CASILLAS - abiertas
    minas_restantes = MINAS
    if abiertas < 0 or abiertas >= CASILLAS or abiertas > CASILLAS - MINAS:
        raise ValueError("Cantidad de casillas abiertas no válida.")
    return (restantes - minas_restantes) / restantes

def probabilidad_sobrevivir(cantidad: int) -> float:
    """Probabilidad de abrir 'cantidad' casillas seguras consecutivas."""
    if cantidad < 0 or cantidad > CASILLAS - MINAS:
        raise ValueError("Cantidad fuera de rango.")
    return comb(CASILLAS - MINAS, cantidad) / comb(CASILLAS, cantidad)

async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        "💎 MINES ASSISTANT — BetPlay 5×5\n\n"
        "Configuración: 25 casillas y 5 minas.\n\n"
        "Comandos:\n"
        "/probabilidad [abiertas] — probabilidad de que la próxima sea segura.\n"
        "/riesgo [cantidad] — probabilidad de sobrevivir esa cantidad de aperturas.\n"
        "/estrategia — ejemplo de riesgo para 1 a 5 aperturas.\n"
        "/ayuda — mostrar comandos.\n\n"
        "⚠️ No predigo la ubicación de las minas. Cada tablero es aleatorio; "
        "estos cálculos no identifican casillas seguras ni garantizan ganancias."
    )
    await update.message.reply_text(texto)

async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await inicio(update, context)

async def probabilidad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        abiertas = int(context.args[0]) if context.args else 0
        p = probabilidad_segura(abiertas)
        await update.message.reply_text(
            f"Con {abiertas} casillas ya abiertas:\n"
            f"Probabilidad matemática de que la siguiente sea segura: {p*100:.2f}%\n"
            f"Riesgo de mina: {(1-p)*100:.2f}%\n\n"
            "Esto no indica dónde están las minas."
        )
    except (ValueError, IndexError):
        await update.message.reply_text("Uso: /probabilidad 2  (indica cuántas casillas ya abriste)")

async def riesgo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        cantidad = int(context.args[0])
        p = probabilidad_sobrevivir(cantidad)
        await update.message.reply_text(
            f"Con 5 minas en 25 casillas:\n"
            f"Probabilidad de abrir {cantidad} casilla(s) seguras seguidas: {p*100:.2f}%\n"
            f"Probabilidad de encontrar al menos una mina: {(1-p)*100:.2f}%\n\n"
            "Es una probabilidad teórica, no una predicción del tablero."
        )
    except (ValueError, IndexError):
        await update.message.reply_text("Uso: /riesgo 3  (cantidad de aperturas seguras consecutivas)")

async def estrategia(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lineas = ["📊 Riesgo teórico con 5 minas:"]
    for n in range(1, 6):
        p = probabilidad_sobrevivir(n)
        lineas.append(f"{n} apertura(s): {p*100:.2f}% de sobrevivir; {(1-p)*100:.2f}% de perder.")
    lineas.append("\nNo existe una secuencia de casillas que sea más segura por su posición.")
    await update.message.reply_text("\n".join(lineas))

def main():
    if not TOKEN:
        raise RuntimeError("Falta la variable de entorno TELEGRAM_BOT_TOKEN.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", inicio))
    app.add_handler(CommandHandler("ayuda", ayuda))
    app.add_handler(CommandHandler("probabilidad", probabilidad))
    app.add_handler(CommandHandler("riesgo", riesgo))
    app.add_handler(CommandHandler("estrategia", estrategia))
    app.run_polling()

if __name__ == "__main__":
    main()
