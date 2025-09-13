import scrapy
from datetime import datetime


class CarrosSpider(scrapy.Spider):
    name = "carros"
    start_urls = [
        "https://www.olx.com.br/autos-e-pecas/carros-vans-e-utilitarios/i"
        "estado-sp/grande-campinas/campinas?q=pajero%20tr4&f=c&rs=2012"
    ]

    def parse(self, response):
        for carro in response.xpath('//a[@data-testid="adcard-link"]'):
            yield {
                "titulo": carro.xpath('./h2/text()').get(),
                "link": carro.xpath('./@href').get(),
                "preco": carro.xpath('following::h3[1]/text()').get(),
                "imagem": carro.xpath('following::picture/img[1]/@src').get(),
                "datetime": datetime.now(),
            }

        # Paginação
        next_page = response.xpath('//a[@aria-label="Próxima"]/@href').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse, meta={"playwright": True})
