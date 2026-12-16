import os

from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address

load_dotenv()

# Identifica a cada visitante por su IP.
# En producción, uvicorn se arrancará con --proxy-headers para que llegue
# la IP real del visitante a través de Caddy (cabecera X-Forwarded-For).
limiter = Limiter(key_func=get_remote_address)

# Límites configurables desde el .env. Varios límites se separan con ";".
# Formato: "<cantidad>/<periodo>", por ejemplo "10/minute;100/day".
CHAT_RATE_LIMIT = os.getenv("CHAT_RATE_LIMIT", "10/minute;100/day")
UPLOAD_RATE_LIMIT = os.getenv("UPLOAD_RATE_LIMIT", "3/minute;20/day")