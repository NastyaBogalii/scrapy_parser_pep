from collections import defaultdict
from datetime import datetime
from pathlib import Path
import csv

BASE_DIR = Path(__file__).parent.parent
DATETIME_FORMAT_FILENAME = '%Y-%m-%dT%H-%M-%S'  # pep_2029-01-31T23-55-00.csv
DATETIME_FORMAT_CSV = '%Y-%m-%d_%H-%M-%S'      # status_summary_2029-01-31_23-55-00.csv


class PepParsePipeline:
    def __init__(self):
        self.results_dir = BASE_DIR / 'results'
        self.results_dir.mkdir(exist_ok=True)
        self.items = []
        self.status_counts = defaultdict(int)

    def open_spider(self, spider):
        self.items = []
        self.status_counts = defaultdict(int)

    def process_item(self, item, spider):
        status = item.get('status', 'Unknown')
        self.items.append(item)
        self.status_counts[status] += 1
        return item

    def close_spider(self, spider):
        time_str_filename = datetime.now().strftime(DATETIME_FORMAT_FILENAME)
        time_str_csv = datetime.now().strftime(DATETIME_FORMAT_CSV)

        # Файл со списком всех PEP: pep_ДатаВремя.csv
        list_filename = f'pep_{time_str_filename}.csv'
        list_path = self.results_dir / list_filename
        with open(list_path, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, dialect='unix')
            # Русские заголовки строго по ТЗ
            writer.writerow(['Номер', 'Название', 'Статус'])
            for it in self.items:
                writer.writerow([it['number'], it['name'], it['status']])

        # Файл сводки: status_summary_ДатаВремя.csv
        summary_filename = f'status_summary_{time_str_csv}.csv'
        summary_path = self.results_dir / summary_filename
        with open(summary_path, mode='w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, dialect='unix')
            writer.writerow(['Статус', 'Количество'])
            for status, count in self.status_counts.items():
                writer.writerow([status, count])
            writer.writerow(['Total', sum(self.status_counts.values())])
