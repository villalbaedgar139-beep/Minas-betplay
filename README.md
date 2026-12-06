# Mines Assistant (5x5, 5 minas)

Bot de Telegram en español para consultar probabilidades matemáticas de Mines.

## Importante
Este bot **no predice** la ubicación de las minas ni se conecta a BetPlay. No puede leer tableros privados ni garantizar ganancias. Solo calcula probabilidades teóricas suponiendo un tablero aleatorio con 25 casillas y 5 minas.

## Archivos
- `main.py`: código del bot.
- `requirements.txt`: dependencia de Python.

## Configuración
1. Crea el bot con `@BotFather` en Telegram y copia el token.
2. En el servicio donde alojes el proyecto, configura una variable secreta llamada `TELEGRAM_BOT_TOKEN` con ese token.
3. Instala dependencias: `pip install -r requirements.txt`
4. Ejecuta: `python main.py`

No publiques el token en GitHub ni lo compartas con nadie.

## Comandos
- `/start` o `/ayuda`
- `/probabilidad 2` — probabilidad de que la siguiente casilla sea segura después de 2 aperturas.
- `/riesgo 3` — probabilidad de sobrevivir 3 aperturas seguidas.
- `/estrategia` — tabla de probabilidades para 1 a 5 aperturas.

Para funcionamiento 24/7 debes desplegarlo en un servicio de alojamiento que mantenga un proceso Python activo. Un plan gratuito puede suspender procesos por inactividad o tener límites.
