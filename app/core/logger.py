import logging
from pathlib import Path

from app.core.request_context import request_id_context


LOG_DIR = Path("app/storage/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"


class RequestIdFilter(logging.Filter):

    def filter(self, record):

        record.request_id = request_id_context.get()

        return True


formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(request_id)s | %(message)s"
)

file_handler = logging.FileHandler(
    LOG_FILE,
    encoding="utf-8",
)

file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)

logger = logging.getLogger("backend-test")

logger.setLevel(logging.INFO)

logger.addHandler(file_handler)

logger.addHandler(console_handler)

logger.addFilter(RequestIdFilter())

logger.propagate = False