import scrapy


class CarrosSpider(scrapy.Spider):
    name = "carros"
    start_urls = [
            "https://www.olx.com.br/autos-e-pecas/carros-vans-e-utilitarios/ \
            estado-sp/grande-campinas/campinas?q=pajero%20tr4&f=c&rs=2012"
    ]

    def parse(self, response):
        for carro in response.css("section.undefined"):
            yield {
                "car": carro.xpath("div/div/a/text()")
            }
