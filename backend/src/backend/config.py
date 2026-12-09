from decouple import config
from pydantic import BaseModel


class Settings(BaseModel):
    root_url: str = config("ROOT_URL", default="http://localhost:8080")

    mongo_uri: str = config("MONGO_URI")
    mongo_db: str = config("MONGO_DB_NAME", default="orgvehro")

    authjwt_secret_key: str = config("SECRET_KEY")
    salt: bytes = config("SALT").encode()
    access_expires_minutes: int = config("ACCESS_EXPIRES_MINUTES", cast=int)
    refresh_expires_days: int = config("REFRESH_EXPIRES_DAYS", cast=int)

    testing: bool = config("TESTING", default=False, cast=bool)


CONFIG = Settings()
