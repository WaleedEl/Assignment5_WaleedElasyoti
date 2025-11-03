# api/dependencies/config.py
from urllib.parse import quote_plus

class conf:
    host = "localhost"
    database = "sandwich_maker_api"
    port = 3306
    user = "root"          # or the dedicated user you create in part B
    password = "waleed123"  # <-- put the ACTUAL password here

# Build a safe SQLAlchemy URL (escapes special chars in password)
_pwd = quote_plus(conf.password)
DATABASE_URL = (
    f"mysql+pymysql://{conf.user}:{_pwd}@{conf.host}:{conf.port}/{conf.database}"
)
