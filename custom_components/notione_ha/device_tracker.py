from homeassistant.components.device_tracker import TrackerEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from . import DOMAIN

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    if discovery_info is None:
        return

    coordinator = hass.data[DOMAIN]["coordinator"]
    async_add_entities([NotiOneDeviceTracker(coordinator)], True)


class NotiOneDeviceTracker(CoordinatorEntity, TrackerEntity):
    def __init__(self, coordinator):
        super().__init__(coordinator)
        self.entity_id = "device_tracker.notione_ha_position"
        self._attr_name = "NotiOne HA Position"

    @property
    def latitude(self):
        data = self.coordinator.data or {}
        try:
            return float(data.get("latitude"))
        except (TypeError, ValueError):
            return None

    @property
    def longitude(self):
        data = self.coordinator.data or {}
        try:
            return float(data.get("longitude"))
        except (TypeError, ValueError):
            return None

    @property
    def entity_picture(self):
        # Wykorzystanie obrazu skoda_kamiq.png ze ścieżki /config/www/
        return "/local/skoda_kamiq.png"

    @property
    def source_type(self):
        return "gps"
