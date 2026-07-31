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
        name = response.css('h1.page-title::text').get()
        if not name:
            return

        number_match = re.search(r'\bPEP\s+(\d+)\b', name, re.IGNORECASE)
        if not number_match:
            url_match = re.search(r'/pep-(\d+)/', response.url)
            if not url_match:
                return
            number = url_match.group(1).zfill(4)
        else:
            number = number_match.group(1).zfill(4)

        clean_name = re.sub(
            r'^PEP\s*[-–—]?\s*\d+\s*[:–—\-]?\s*',
            '',
            name,
            flags=re.IGNORECASE
        ).strip()

        status_node = response.css('dt:contains("Status")')
        if status_node:
            status = status_node.xpath(
                'following-sibling::dd[1]//text()').get()
            status = (status or '').strip() or 'Unknown'
        else:
            status = 'Unknown'

        yield PepParseItem({
            'number': number,
            'name': clean_name,
            'status': status,
        })
