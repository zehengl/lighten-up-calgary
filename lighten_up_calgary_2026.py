from datetime import datetime
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from seleniumbase import Driver
from tqdm import tqdm

from lighten_up_calgary_2023 import LightenUpCalgary2023


class LightenUpCalgary2026(LightenUpCalgary2023):
    @classmethod
    def get_addresses(self):
        pages = ["calgary-nw", "calgary-ne", "calgary-sw", "calgary-se", "surroundings"]

        records = []
        last_updated = datetime.now().isoformat()
        driver = Driver(browser="chrome", guest_mode=True)
        for location in pages:
            url = urljoin(self.base_url, location)
            driver.get(url)
            markup = driver.get_page_source()
            soup = BeautifulSoup(markup, "html.parser")

            divs = soup.find_all("address")

            for address_div in tqdm(divs, desc=f"{location}"):
                if not address_div:
                    continue

                address = address_div.get_text().replace("\xa0", "")

                lat, lng, address = LightenUpCalgary2023.get_geocode(address)
                if not lat or not lng or not address:
                    continue
                record = dict(
                    address=address,
                    quadrant=location,
                    lat=lat,
                    lng=lng,
                    last_updated=last_updated,
                )
                records.append(record)

        return records
