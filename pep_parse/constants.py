from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
RESULTS_DIR_NAME = 'results'

RESULTS_DIR = BASE_DIR / RESULTS_DIR_NAME
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

STATUS_SUMMARY_FILE_TEMPLATE = 'status_summary_{time}.csv'

DATETIME_FORMAT = '%Y-%m-%d_%H-%M-%S'
