import json
from pathlib import Path

from app.core.logger import logger

METRICS_FILE = Path("app/storage/metrics.json")


class MetricsService:

    def __init__(self):
        self._initialize_file()

    def _initialize_file(self):
        if not METRICS_FILE.exists():
            default_data = {
                "total_requests": 0,
                "spam_blocked": 0,
                "ai_failures": 0
            }

            METRICS_FILE.write_text(
                json.dumps(default_data, indent=4),
                encoding="utf-8"
            )

    def get_metrics(self) -> dict:
        try:
            with open(METRICS_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        except Exception as exc:
            logger.exception(exc)

            return {
                "total_requests": 0,
                "spam_blocked": 0,
                "ai_failures": 0
            }

    def increment(self, key: str):

        metrics = self.get_metrics()

        if key in metrics:
            metrics[key] += 1

        with open(METRICS_FILE, "w", encoding="utf-8") as file:
            json.dump(metrics, file, indent=4)


metrics_service = MetricsService()