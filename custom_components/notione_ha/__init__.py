import logging
from datetime import timedelta
import requests
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.helpers.discovery import async_load_platform

_LOGGER = logging.getLogger(__name__)
DOMAIN = "notione_ha"

LOGIN_URL = "https://auth.notinote.me/public/user/authorize/login"
DEVICES_URL = "https://api.notinote.me/secured/internal/devicelist"
GEOCODE_URL = "https://nominatim.openstreetmap.org/reverse"

async def async_setup(hass: HomeAssistant, config: dict):
    conf = config.get(DOMAIN)
    if conf is None:
        _LOGGER.error("Brak sekcji 'notione_ha:' w configuration.yaml!")
        return False

    username = str(conf.get("username", "")).strip()
    password = str(conf.get("password", "")).strip()
    notione_id = str(conf.get("notione_id", "")).strip()

    async def async_fetch_data():
        def _fetch():
            # 1. Logowanie
            login_headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/json",
                "Origin": "https://panel.notione.com",
                "Referer": "https://panel.notione.com/"
            }

            login_payload = {
                "email": username,
                "password": password,
                "scope": "NOTI"
            }

            try:
                resp = requests.post(LOGIN_URL, json=login_payload, headers=login_headers, timeout=10)
                if resp.status_code == 400:
                    login_payload_alt = {"login": username, "password": password, "scope": "NOTI"}
                    resp = requests.post(LOGIN_URL, json=login_payload_alt, headers=login_headers, timeout=10)

                resp.raise_for_status()
            except Exception as err:
                raise UpdateFailed(f"Błąd logowania do notiOne: {err}")

            res_json = resp.json()
            token = res_json.get("token") or res_json.get("accessToken") or res_json.get("access_token")
            if not token:
                raise UpdateFailed(f"Brak tokenu w odpowiedzi API")

            # 2. Pobranie urządzeń
            dev_headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "application/json, text/plain, */*",
                "Authorization": f"Bearer {token}"
            }

            try:
                dev_resp = requests.get(DEVICES_URL, headers=dev_headers, timeout=10)
                dev_resp.raise_for_status()
            except Exception as err:
                raise UpdateFailed(f"Błąd pobierania urządzeń: {err}")

            devices = dev_resp.json().get("deviceList", [])

            # 3. Wyszukanie urządzenia
            target_device = None
            for dev in devices:
                dev_name = str(dev.get("name", "")).strip()
                dev_uid = str(dev.get("id", "")).strip()
                dev_mac = str(dev.get("deviceId", "")).strip()

                if notione_id in dev_name or notione_id in dev_uid or notione_id in dev_mac:
                    target_device = dev
                    break

            if not target_device:
                raise UpdateFailed(f"Nie znaleziono urządzenia: '{notione_id}'")

            last_pos = target_device.get("lastPosition", {})
            lat = last_pos.get("latitude")
            lng = last_pos.get("longitude")

            if lat is None or lng is None:
                raise UpdateFailed("Brak współrzędnych GPS")

            lat_f, lng_f = float(lat), float(lng)

            # 4. Reverse Geocoding via OpenStreetMap (Nominatim)
            address_str = f"{lat_f}, {lng_f}"
            street = ""
            number = ""
            city = ""

            try:
                geo_headers = {"User-Agent": "HomeAssistant-notiOne-Integration/1.0"}
                geo_params = {
                    "lat": lat_f,
                    "lon": lng_f,
                    "format": "json",
                    "addressdetails": 1,
                    "accept-language": "pl"
                }
                geo_resp = requests.get(GEOCODE_URL, params=geo_params, headers=geo_headers, timeout=5)
                if geo_resp.status_code == 200:
                    geo_data = geo_resp.json().get("address", {})
                    street = geo_data.get("road") or geo_data.get("pedestrian") or ""
                    number = geo_data.get("house_number", "")
                    city = geo_data.get("city") or geo_data.get("town") or geo_data.get("village") or ""

                    if street and city:
                        if number:
                            address_str = f"{street} {number}, {city}"
                        else:
                            address_str = f"{street}, {city}"
                    elif city:
                        address_str = city
            except Exception as e:
                _LOGGER.warning("Błąd pobierania adresu z OSM: %s", e)

            return {
                "latitude": lat_f,
                "longitude": lng_f,
                "address": address_str,
                "street": street,
                "street_number": number,
                "city": city
            }

        try:
            return await hass.async_add_executor_job(_fetch)
        except Exception as err:
            _LOGGER.error("Błąd aktualizacji notiOne: %s", err)
            raise UpdateFailed(err)

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name="notiOne HA Coordinator",
        update_method=async_fetch_data,
        update_interval=timedelta(seconds=300),
    )

    await coordinator.async_refresh()

    hass.data[DOMAIN] = {
        "coordinator": coordinator
    }

    async def handle_set_interval(call):
        seconds = call.data.get("seconds", 300)
        coordinator.update_interval = timedelta(seconds=seconds)
        await coordinator.async_refresh()

    hass.services.async_register(DOMAIN, "set_interval", handle_set_interval)

    hass.async_create_task(async_load_platform(hass, "sensor", DOMAIN, {}, config))
    hass.async_create_task(async_load_platform(hass, "device_tracker", DOMAIN, {}, config))

    return True
