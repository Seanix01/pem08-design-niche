"""
Конфигурация приложения
"""
import os
import logging
import sys
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

# === Настройка логирования ===
def setup_logging():
    """Настройка логирования для всего приложения"""
    log_format = "%(asctime)s | %(levelname)-8s | %(name)-25s | %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Основной логгер
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Уменьшаем логи от сторонних библиотек
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("selenium").setLevel(logging.WARNING)
    logging.getLogger("WDM").setLevel(logging.WARNING)
    
    return logging.getLogger("competitor_monitor")

# Инициализация логгера
logger = setup_logging()


class Settings(BaseSettings):
    """Настройки приложения"""

    # API ключ. Поддерживает оба варианта:
    # - OPENAI_API_KEY — прямой ключ от OpenAI
    # - PROXY_API_KEY — ProxyAPI (российский прокси)
    # При наличии OPENAI_API_KEY используется он, иначе fallback на ProxyAPI.
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    proxy_api_key: str = os.getenv("PROXY_API_KEY", "")
    proxy_api_base_url: str = "https://api.proxyapi.ru/openai/v1"
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_vision_model: str = os.getenv("OPENAI_VISION_MODEL", "gpt-4o-mini")

    @property
    def active_api_key(self) -> str:
        """Активный API-ключ — приоритет у прямого OpenAI."""
        return self.openai_api_key or self.proxy_api_key

    @property
    def active_base_url(self) -> str:
        """Активный base URL — зависит от того, какой ключ задан."""
        if self.openai_api_key:
            return self.openai_base_url
        return self.proxy_api_base_url

    # === Ниша и конкуренты (для адаптации под дизайн-агентства) ===
    niche: str = os.getenv("NICHE", "дизайн и анимация")
    competitor_urls: list = [
        "https://www.artlebedev.ru",     # Студия Артемия Лебедева
        "https://aic.ru",                # AIC
        "https://www.redkeds.com",       # Red Keds
        "https://embacy.io",              # Embacy
        "https://setters.ru",             # Setters
    ]

    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    # История
    history_file: str = "history.json"
    max_history_items: int = 10

    # Парсер
    parser_timeout: int = 15
    parser_user_agent: str = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()

