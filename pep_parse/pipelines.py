from collections import defaultdict
from datetime import datetime

import csv

from .settings import (
    DATETIME_FORMAT,
    STATUS_SUMMARY_FILE_TEMPLATE,
    RESULTS_DIR,
)


class PepParsePipeline:
    def __init__(self):
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    def open_spider(self, spider):
        self.results = defaultdict(int)

    def process_item(self, item, spider):
        self.results[item["status"]] += 1
        return item

    def close_spider(self, spider):
        file_path = RESULTS_DIR / STATUS_SUMMARY_FILE_TEMPLATE.format(
            time=datetime.now().strftime(DATETIME_FORMAT)
        )
        with open(
            file_path,
            mode="w",
            encoding="utf-8",
            newline="",
        ) as csvfile:
            writer = csv.writer(
                csvfile,
                dialect=csv.unix_dialect,
                quoting=csv.QUOTE_MINIMAL,
            )
            writer.writerows(
                [
                    ["Статус", "Количество"],
                    *self.results.items(),
                    ["Total", sum(self.results.values())],
                ]
            )
