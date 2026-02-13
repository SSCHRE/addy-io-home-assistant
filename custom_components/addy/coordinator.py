import aiohttp
import asyncio
import logging
from datetime import timedelta
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator
from homeassistant.helpers.aiohttp_client import async_get_clientsession

_LOGGER = logging.getLogger(__name__)
UPDATE_INTERVAL = timedelta(minutes=5)


class AddyDataCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, api_key, api_url):
        super().__init__(
            hass,
            _LOGGER,
            name=f"Addy data: {api_url}",
            update_interval=UPDATE_INTERVAL,
        )
        self.api_key = api_key
        self.api_url = api_url
        self.data = {}

    async def _async_update_data(self):
        session = async_get_clientsession(self.hass)
        headers = {"Authorization": f"Bearer {self.api_key}"}
        timeout = aiohttp.ClientTimeout(total=10)

        all_aliases = []
        page = 1
        page_size = 50

        while True:
            params = {
                "page[number]": str(page),
                "page[size]": str(page_size),
            }

            try:
                async with session.get(self.api_url, headers=headers, params=params, timeout=timeout) as resp:
                    resp.raise_for_status()
                    data = await resp.json()
            except (aiohttp.ClientError, asyncio.TimeoutError) as err:
                _LOGGER.warning(
                    "Addy API request failed on page %s: %s, keeping old data", page, err
                )
                return self.data

            all_aliases.extend(data.get("data", []))

            links = data.get("links", {})
            if not links.get("next"):
                break

            page += 1
            await asyncio.sleep(0.3)

        return {"data": all_aliases, "meta": {"total": len(all_aliases)}}
