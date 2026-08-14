import logging
from homeassistant.components.sensor import SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from . import DOMAIN

_LOGGER = logging.getLogger(__name__)

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    if discovery_info is None:
        return

    coordinator = hass.data[DOMAIN]["coordinator"]

    sensors = [
        NotiOneMainSensor(coordinator),
        NotiOneLatitudeSensor(coordinator),
        NotiOneLongitudeSensor(coordinator),
        NotiOneLocationSensor(coordinator),
    ]

    async_add_entities(sensors, True)

class NotiOneBaseSensor(CoordinatorEntity, SensorEntity):
    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_has_entity_name = True

class NotiOneMainSensor(NotiOneBaseSensor):
    _attr_name = "Notione Ha"
    _attr_unique_id = "notione_ha_main_status"
    _attr_icon = "mdi:car-connected"

    @property
    def state(self):
        return "Online" if self.coordinator.last_update_success else "Offline"

class NotiOneLatitudeSensor(NotiOneBaseSensor):
    _attr_name = "Notione Ha Latitude"
    _attr_unique_id = "notione_ha_latitude_val"
    _attr_icon = "mdi:map-marker-outline"

    @property
    def state(self):
        return self.coordinator.data.get("latitude") if self.coordinator.data else None

class NotiOneLongitudeSensor(NotiOneBaseSensor):
    _attr_name = "Notione Ha Longitude"
    _attr_unique_id = "notione_ha_longitude_val"
    _attr_icon = "mdi:map-marker-outline"

    @property
    def state(self):
        return self.coordinator.data.get("longitude") if self.coordinator.data else None

class NotiOneLocationSensor(NotiOneBaseSensor):
    _attr_name = "Notione Ha Location"
    _attr_unique_id = "notione_ha_location_str"
    _attr_icon = "mdi:map-marker-radius"

    @property
    def state(self):
        if not self.coordinator.data:
            return "Pobieranie adresu..."
        return self.coordinator.data.get("address")

    @property
    def extra_state_attributes(self):
        if not self.coordinator.data:
            return {}
        return {
            "street": self.coordinator.data.get("street"),
            "street_number": self.coordinator.data.get("street_number"),
            "city": self.coordinator.data.get("city")
        }
