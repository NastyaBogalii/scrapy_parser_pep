import datetime

from pathlib import Path


BASE_DIR = Path(__file__).parent.parent
RESULTS_DIR_NAME = 'results'
RESULTS_DIR = BASE_DIR / RESULTS_DIR_NAME

STATUS_SUMMARY_FILE_TEMPLATE = 'status_summary_{time}.csv'

DATETIME_FORMAT = '%Y-%m-%d_%H-%M-%S'

BOT_NAME = 'pep_parse'
SPIDERS_NAME = f'{BOT_NAME}.spiders'
SPIDER_MODULES = [SPIDERS_NAME]
NEWSPIDER_MODULE = SPIDERS_NAME

ROBOTSTXT_OBEY = True

ITEM_PIPELINES = {
    f'{BOT_NAME}.pipelines.PepParsePipeline': 300,
}

FEEDS = {
    f'{RESULTS_DIR_NAME}/pep_%(time)s.csv': {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': False,
    },
}
