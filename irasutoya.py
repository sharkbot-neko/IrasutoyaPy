import httpx
from bs4 import BeautifulSoup
from typing import List

class Irasuto:
    alt: str # img > alt
    src: str # img > src

    def __init__(self, alt: str = "", src: str = ""):
        self.alt = alt
        self.src = src

    @property
    def url(self): # srcをurlにリダイレクト
        return self.src

class Irasutos:
    title: str # div > class=title > text
    postdate: str # div > class=entry-post-date > text
    irasutos: List[Irasuto] # div > class=separator > img > src

    @property
    def irasutos_count(self):
        return len(self.irasutos)

class IrasutoyaClient:
    def __init__(self):
        self.BASE_URL = "https://www.irasutoya.com"
        self.TIMEOUT = 10.0

    def get_url_path(self, url: str):
        return url.removeprefix("https://www.irasutoya.com")

    async def fetch_irasuto(self, path: str):
        async with httpx.AsyncClient(timeout=self.TIMEOUT) as client:
            response = await client.get(self.BASE_URL + path)
            response.raise_for_status()
            text = response.text

            soup = BeautifulSoup(text, "html.parser")

            title = soup.find("div", class_="title").text.strip()
            postdate = soup.find("div", class_="entry-post-date").text.split("：")[1].strip()

            images = soup.find_all("div", class_="separator")
            images_a_list = [img.find_all("a") for img in images]
            images_list = []
            for images_a in images_a_list:
                for img in images_a:
                    irasutoClass = Irasuto(img.find("img").get("alt"), img.find("img").get("src"))
                    images_list.append(irasutoClass)

            irasuto = Irasutos()
            irasuto.title = title
            irasuto.postdate = postdate
            irasuto.irasutos = images_list

            return irasuto