"""Runtime configuration, read from the environment."""
import os


class Settings:
    def __init__(self) -> None:
        self.env = os.environ.get("SL_ENV", "dev")
        self.db_dsn = os.environ.get("SL_DB_DSN", "sqlite:///./stocklattice.db")
        self.token_pepper_ref = os.environ.get("SL_TOKEN_PEPPER_REF", "kms://pepper")
        self.page_size = int(os.environ.get("SL_PAGE_SIZE", "50"))


settings = Settings()
