sudo tee README.md > /dev/null << 'EOF'
# notiOne HA Integration

Custom integration for Home Assistant allowing you to track **notiOne** locators (GPS / Bluetooth).

## 📁 Project Structure

Directory structure:

```text
├── custom_components/
│   └── notione_ha/
│       ├── __pycache__/
│       ├── __init__.py
│       ├── manifest.json
│       ├── sensor.py
│       └── device_tracker.py
```

## Features
* Location tracking on the map (`device_tracker`).
* Address geocoding using OpenStreetMap Nominatim (street, house number, city).
* Dedicated entities for status, GPS coordinates, and full address string.

## Installation

### Manual Installation
1. Copy the `custom_components/notione_ha` folder to your `/config/custom_components/` directory in Home Assistant.
2. Restart Home Assistant.

## Configuration

Add the following section to your `configuration.yaml` file:

```yaml
notione_ha:
  username: !secret notione_username
  password: !secret notione_password
  notione_id: !secret notione_id
```

Define your credentials in the secrets.yaml file:

```yaml
notione_username: "your_email@domain.com"
notione_password: "your_password"
notione_id: "22377" # Device ID or name from the notiOne application
```
## New entities
```text
device_tracker.notione_ha_position
sensor.notione_ha_latitude
sensor.notione_ha_longitude
sensor.notione_ha_location
```
## OpenStreetMap Integration

Home Assistant can use the device tracker to obtain a human-readable address.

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

Add the integration and configure:

```text
Tracked Entity ID:
device_tracker.notione_ha_position
```

This allows Home Assistant to resolve the GPS coordinates into an address.

## Dashboard Map

Add a map card to your Home Assistant dashboard.

Example:

```yaml
type: map
entities:
  - entity: person.xxx
  - entity: device_tracker.notione_ha_position
theme_mode: auto
title: NotiOne Location
```

The `person.xxx` entity is optional.

The important entity is:

```text
device_tracker.notione_01_07_position
```
## Icon

Add an icon to your map card p.5 in your Home Assistant dashboard.

Copy the icon to the folder 
```text
\config\www\ e.g. \config\www\car.png
```

In the customize.yaml add: 
```yaml
device_tracker.notione_01_07_position:
  entity_picture: "/local/car.png"
```

EOF


