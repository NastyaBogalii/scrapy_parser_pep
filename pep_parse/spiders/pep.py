import re
from urllib.parse import urljoin

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        tables = response.css('table.pep-zero-table tbody')
        for tbody in tables:
            for row in tbody.css('tr'):
                abbr = row.css('td:first-child abbr::attr(title)').get()
                status = abbr.strip() if abbr else 'Unknown'

                link_elem = row.css('td:nth-child(2) a.pep.reference.internal')
                href = link_elem.attrib.get('href')
                if not href:
                    continue

                pep_url = urljoin(response.url, href)

                title_elem = row.css('td:nth-child(3) a::text').get()
                name = title_elem.strip() if title_elem else 'Unknown title'

                yield scrapy.Request(
                    pep_url,
                    callback=self.parse_pep,
                    cb_kwargs={'initial_status': status, 'name': name},
                )

    def parse_pep(self, response, initial_status, name):
        item = PepParseItem()

        match = re.search(r'pep-(\d+)', response.url)
        number = match.group(1) if match else 'Unknown'
        status_candidate = None
        dl = response.css('dl.rfc2822.field-list.simple')
        if dl:
            for dt in dl.css('dt'):
                if dt.css('::text').get().strip() == 'Status':
                    dd = dt.xpath('following-sibling::dd[1]')
                    if dd:
                        status_candidate = dd.css('::text').get().strip()
                        break

        status = status_candidate if status_candidate else initial_status

        item['number'] = number
        item['name'] = name
        item['status'] = status

        return item
