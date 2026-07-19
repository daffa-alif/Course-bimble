import redis

from app.config import settings

redis_client = redis.Redis(
    host=settings.redis_host,
    port=settings.redis_port,
    db=settings.redis_db,
    decode_responses=True,
    # Laragon bundles Redis 5.x, which predates the RESP3 HELLO handshake
    # that redis-py defaults to -- force RESP2 so it can connect.
    protocol=2,
)
