# notiOne HA Integration

Niestandardowa integracja dla Home Assistant pozwalająca na śledzenie lokalizatorów **notiOne** (GPS / Bluetooth).

## Funkcje
* Śledzenie pozycji na mapie (`device_tracker`).
* Geokodowanie adresu w języku polskim za pomocą OpenStreetMap (ulica, numer, miasto).
* Encje stanu, współrzędnych geograficznych oraz pełnego adresu.

## Instalacja

### Ręczna
1. Skopiuj katalog `custom_components/notione_ha` do folderu `/config/custom_components/` w swoim Home Assistant.
2. Zrestartuj Home Assistant.

## Konfiguracja

Dodaj poniższą sekcję do pliku `configuration.yaml`:

```yaml
notione_ha:
  username: !secret notione_username
  password: !secret notione_password
  notione_id: !secret notione_id
```

W pliku `secrets.yaml` zdefiniuj dane dostępowe:

```yaml
notione_username: "twoj_email@domena.pl"
notione_password: "twoje_haslo"
notione_id: "22377"
```
