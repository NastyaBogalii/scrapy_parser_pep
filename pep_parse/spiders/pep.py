import re
import scrapy
from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = [f'https://{domain}/' for domain in allowed_domains]

    def parse(self, response):
        rows = response.css('table.pep-zero-table tbody tr')
        for row in rows:
            href = row.css('td:nth-child(2) a::attr(href)').get()
            if href:
                full_url = response.urljoin(href)
                yield scrapy.Request(full_url, callback=self.parse_pep)

    def parse_pep(self, response):
        number, name = response.css('.page-title::text').get().split(' – ')
        yield PepParseItem({
            'number': int(number.split()[1]),
            'name': name,
            'status': response.css(
                'dt:contains("Status") + dd abbr::text').get(),
        })
