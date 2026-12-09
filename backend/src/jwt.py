from datetime import timedelta

from fastapi_jwt import JwtAuthorizationCredentials, JwtAccessBearer, JwtRefreshBearer

from backend.config import CONFIG
from backend.models.user import User

ACCESS_EXPIRES = timedelta(minutes=CONFIG.access_expires_minutes)
REFRESH_EXPIRES = timedelta(days=CONFIG.refresh_expires_days)

access_security = JwtAccessBearer(
    CONFIG.authjwt_secret_key,
    access_expires_delta=ACCESS_EXPIRES,
    refresh_expires_delta=REFRESH_EXPIRES,
)

refresh_security = JwtRefreshBearer(
    CONFIG.authjwt_secret_key,
    access_expires_delta=ACCESS_EXPIRES,
    refresh_expires_delta=REFRESH_EXPIRES,
)

async def user_from_credentials(auth: JwtAuthorizationCredentials) -> User | None:
    return await User.by_email(auth.subject["username"])

async def user_from_token(token: str) -> User | None:
    payload = access_security._decode(token)
    return await User.by_email(payload["subject"]["username"])