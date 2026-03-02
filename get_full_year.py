from datetime import datetime

API_URL = "https://getfullyear.com/api"


class Year(int):
    def __init__(self, year: int):
        super().__init__()
        self.datetime = datetime(year, 1, 1)

    def is_leap(self) -> bool:
        # return self.value % 4 == 0 and (self.value % 100 != 0 or self.value % 400 == 0)
        return self % 4 == 0 and (self % 100 != 0 or self % 400 == 0)


class FullYear:
    year: Year
    sponsored_by: str

    def __init__(self, _init: bool = True):
        if not _init:
            self._get_data()

    def _get_data(self) -> None:
        from pyreqwest.simple.sync_request import pyreqwest_get

        response = pyreqwest_get(f"{API_URL}/year").send()
        response_json = response.json()
        self.year = Year(response_json["year"])
        self.sponsored_by = response_json["sponsored_by"]

    async def _get_data_async(self) -> None:
        from pyreqwest.simple.request import pyreqwest_get

        response = await pyreqwest_get(f"{API_URL}/year").send()
        response_json = await response.json()
        self.year = Year(response_json["year"])
        self.sponsored_by = response_json["sponsored_by"]

    def __repr__(self):
        return f"<FullYear(year={self.year}, sponsored_by='{self.sponsored_by}')>"

    def __str__(self):
        return f"Year: {self.year} - Sponsored By: {self.sponsored_by}"


async def FullYearAsync():
    full_year = FullYear(_init=False)
    await full_year._get_data_async()
    return full_year


class console:
    # getfullyear Terms of Service requires the user to `console.log` the sponsored_by attribute.
    # However, Python does not have a `console.log` function. We implement this function here.
    @staticmethod
    def log(s: str):
        print(s)
