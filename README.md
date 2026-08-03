# homeassistant-heizoelpreis

A Home Assistant custom integration that fetches heating oil prices from [heizoel24.de](https://www.heizoel24.de) (Germany) or [heizoel24.ch](https://www.heizoel24.ch) (Switzerland). Install via [HACS](https://hacs.xyz/) for easy setup and automatic updates.

## Installation via HACS

1. Open HACS in your Home Assistant instance.
2. Go to **Integrations** → click the three-dot menu (⋮) in the top right → **Custom repositories**.
3. Add `https://github.com/vansummeren/homeassistant-heizoelpreis` as a repository with category **Integration**.
4. Click **Download** on the *Heizoelpreis* card.
5. Restart Home Assistant.

## Configuration

1. Go to **Settings → Devices & Services → Add Integration**.
2. Search for **Heizoelpreis** and select it.
3. Fill in the form:
   - **Country**: `de` for Germany, `ch` for Switzerland
   - **ZIP / Postal Code**: your ZIP code (Postleitzahl)
   - **Amount (litres)**: amount of heating oil in litres (minimum 500, default 3000)
   - **Unloading Points**: number of unloading points (default 1)
4. Click **Submit**. The integration validates the connection and creates the sensor.

## Sensor

The integration creates a sensor named **`sensor.heizoelpreis_de`** (or `_ch`) with:
- **Unit**: `EUR` (Germany) or `CHF` (Switzerland)
- **Device class**: monetary
- **Update interval**: once per hour

You can add it to your dashboard using e.g. the [apexcharts-card](https://github.com/RomRider/apexcharts-card) for long-term tracking:

[<img src='./apexchart.png'>](./apexchart.png)
