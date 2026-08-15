# notiOne Home Assistant Integration

Custom integration for Home Assistant allowing you to track **notiOne** locators using GPS and Bluetooth.

## Features

* 📍 Location tracking on the Home Assistant map using `device_tracker`.
* 🌍 Address geocoding using OpenStreetMap Nominatim.
* 🏠 Human-readable address including street, house number, and city.
* 📊 Dedicated entities for:

  * device status,
  * GPS latitude,
  * GPS longitude,
  * full location/address.
* 🚗 Custom map icon for the notiOne device.

> `__pycache__/` may be created automatically by Python and does not need to be included in the project repository.

## Installation

### Manual Installation

1. Copy the `custom_components/notione_ha` folder to:

   ```text
   /config/custom_components/
   ```

2. Verify the directory structure:

   ```text
   /config/custom_components/notione_ha/
   ├── __init__.py
   ├── manifest.json
   ├── sensor.py
   └── device_tracker.py
   ```

3. Configure the notiOne credentials in `secrets.yaml`.

4. Add the integration configuration to `configuration.yaml`.

5. Restart Home Assistant.

## Configuration

Add the following section to your `configuration.yaml`:

```yaml
notione_ha:
  username: !secret notione_username
  password: !secret notione_password
  notione_id: !secret notione_id
```

### Secrets

Define your credentials in:

```text
/config/secrets.yaml
```

Example:

```yaml
notione_username: "your_email@domain.com"
notione_password: "your_password"
notione_id: "22377" # Device ID or name from the notiOne application
```

> **Security:** Never commit real credentials or `secrets.yaml` to a public GitHub repository.

## New Entities, Sensors

After installation, the integration creates the following entities:

```text
device_tracker.notione_ha_position
sensor.notione_ha_latitude
sensor.notione_ha_longitude
sensor.notione_ha_location
```
These sensors provide the GPS coordinates and the current human-readable location.

### Device Tracker

```text
device_tracker.notione_ha_position
```

The `device_tracker` entity provides the GPS position of the notiOne locator and can be displayed on a Home Assistant map.

## OpenStreetMap Integration

Home Assistant can use the device tracker to obtain a human-readable address from the GPS coordinates.

Go to:

```text
Settings
  → Devices & Services
    → Add Integration
```

Search for:

```text
Places: OpenStreetMap Sensor
```

Add the integration and configure the following tracked entity:

```text
device_tracker.notione_ha_position
```

The OpenStreetMap integration uses the GPS coordinates from the device tracker to resolve the position into a human-readable address.

## Dashboard Map

You can display the notiOne location directly on a Home Assistant dashboard using a **Map card**.

Example:

```yaml
type: map
entities:
  - entity: person.xxx
  - entity: device_tracker.notione_ha_position
theme_mode: auto
title: NotiOne Location
```

The `person.xxx` entity is optional and can be removed if it is not needed.

The important entity is:

```text
device_tracker.notione_ha_position
```

> **Note:** If your actual entity ID is different, for example `device_tracker.notione_01_07_position`, use the entity ID shown in **Settings → Devices & Services → Entities**.

## Custom Icon

You can assign a custom icon/image to the notiOne device displayed on the Home Assistant map.

### 1. Copy the icon

Create the following directory if it does not already exist:

```text
/config/www/
```

Copy your icon to this directory, for example:

```text
/config/www/car.png
```

Files stored in `/config/www/` are available in Home Assistant through the `/local/` URL path.

For example:

```text
/config/www/car.png
```

is available as:

```text
/local/car.png
```

### 2. Configure the Device Tracker

Add the following entry to `customize.yaml`:

```yaml
device_tracker.notione_ha_position:
  entity_picture: "/local/car.png"
```

If your actual entity ID is different, use that entity ID instead. For example:

```yaml
device_tracker.notione_01_07_position:
  entity_picture: "/local/car.png"
```

### 3. Reload the Configuration

After modifying `customize.yaml`, reload the appropriate Home Assistant configuration or restart Home Assistant.

The notiOne device should then use the specified image as its entity picture.

## Example Dashboard

The map will display the current GPS position of the notiOne locator.

## Troubleshooting

### Integration Not Available

Verify that the integration files are located in:

```text
/config/custom_components/notione_ha/
```

and that the following files exist:

```text
__init__.py
manifest.json
sensor.py
device_tracker.py
```

### Configuration Check

You can check the Home Assistant configuration using:

```bash
ha core check
```

### Check Logs

Check:

```text
Settings
  → System
    → Logs
```

for errors related to `notione_ha`.

### Entity ID

If the entity ID differs from the examples in this README, check:

```text
Settings
  → Devices & Services
    → Entities
```

and use the actual entity ID generated by the integration.

## Security

Store your notiOne credentials in `secrets.yaml` rather than directly in `configuration.yaml`.

Example:

```yaml
notione_username: "your_email@domain.com"
notione_password: "your_password"
notione_id: "22377"
```

Do not publish real credentials in GitHub repositories, README files, screenshots, or issue reports.

## License

This project is provided for personal and educational use.
