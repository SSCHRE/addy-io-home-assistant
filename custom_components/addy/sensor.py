import logging
from .sensors.aliases import AddyAliasesSensor
from .coordinator import AddyDataCoordinator
from .const import CONF_API_KEY

_LOGGER = logging.getLogger(__name__)
ALIASES_API_URL = "https://app.addy.io/api/v1/aliases?page[size]=50"

async def async_setup_entry(hass, config_entry, async_add_entities):
    api_key = config_entry.data[CONF_API_KEY]

    aliases_coordinator = AddyDataCoordinator(hass, api_key, ALIASES_API_URL)
    await aliases_coordinator.async_config_entry_first_refresh()

    sensors = [
        AddyAliasesSensor(aliases_coordinator, api_key)
    ]
    
    async_add_entities(sensors, True)
