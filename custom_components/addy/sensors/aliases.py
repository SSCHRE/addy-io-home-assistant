from homeassistant.components.sensor import SensorEntity


class AddyAliasesSensor(SensorEntity):
    _attr_name = "Addy Aliases"
    _attr_icon = "mdi:email-multiple"

    def __init__(self, coordinator, entry_id):
        self.coordinator = coordinator
        self._attr_unique_id = f"addy_aliases_{entry_id}"

    async def async_added_to_hass(self):
        self.async_on_remove(
            self.coordinator.async_add_listener(self.async_write_ha_state)
        )

    @property
    def native_value(self):
        aliases = self.coordinator.data.get("data", [])
        return len(aliases)

    @property
    def extra_state_attributes(self):
        aliases_raw = self.coordinator.data.get("data", [])
        meta = self.coordinator.data.get("meta", {})

        emails = sorted(a["email"] for a in aliases_raw)

        return {
            "emails": emails,
            "total": meta.get("total"),
            "per_page": meta.get("per_page"),
            "current_page": meta.get("current_page"),
        }
