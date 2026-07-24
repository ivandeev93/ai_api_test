import json
import time
from pathlib import Path

from app.core.exceptions import RateLimitException
from app.core.logger import logger
from app.services.metrics_service import metrics_service


RATE_LIMIT_FILE = Path("app/storage/ratelimit.json")


class RateLimitService:

    def __init__(self):
        self._initialize_file()

    def _initialize_file(self):
        if not RATE_LIMIT_FILE.exists():
            RATE_LIMIT_FILE.write_text(
                "{}",
                encoding="utf-8",
            )

    def check(
        self,
        ip: str,
        limit: int,
        window: int,
    ) -> None:

        try:
            with open(
                RATE_LIMIT_FILE,
                "r",
                encoding="utf-8",
            ) as file:
                data = json.load(file)

            current_time = int(time.time())

            requests = data.get(ip, [])

            # оставляем только запросы из текущего окна
            requests = [
                timestamp
                for timestamp in requests
                if current_time - timestamp < window
            ]

            if len(requests) >= limit:
                metrics_service.increment("spam_blocked")
                raise RateLimitException()

            requests.append(current_time)

            data[ip] = requests

            with open(
                RATE_LIMIT_FILE,
                "w",
                encoding="utf-8",
            ) as file:
                json.dump(
                    data,
                    file,
                    indent=4,
                )

        except RateLimitException:
            raise

        except Exception as exc:
            logger.exception(exc)

            # Если файл лимитов сломан,
            # не блокируем пользователей.
            return


rate_limit_service = RateLimitService()