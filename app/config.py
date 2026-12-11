from pathlib import Path

# Основные директории проекта
APP_DIR = Path(__file__).resolve().parent
BASE_DIR = APP_DIR.parent
STATIC_DIR = BASE_DIR / "static"

# Информация о приложении
APP_TITLE = "Taskboard"
APP_VERSION = "0.1.0"

USER = 'user'
