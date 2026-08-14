sudo tee README.md > /dev/null << 'EOF'
# notiOne HA Integration

Custom integration for Home Assistant allowing you to track **notiOne** locators (GPS / Bluetooth).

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
EOF


