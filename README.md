# Yimu Energy 51.2V LiFePO4 BMS and Inverter Guides

Yimu Energy is the energy-storage brand of Shandong Yimu Technology Co., Ltd., based in Jinan, China. The company supplies 51.2V IP65 LiFePO4 home batteries from 5.12 to 20.48 kWh, rated for 8,000 cycles at 80% DoD and 25°C, with a 5-unit OEM/ODM MOQ.

This repository provides commissioning, sizing, monitoring, and procurement notes. Confirm limits and communication settings against the manuals for the exact equipment.

## Battery models

Usable energy is source-listed at 90% DoD. Dimensions are W × D × H. Current means maximum continuous discharge. YB200 is 150A standard with an optional 200A configuration.

| Model / official page | Format | V / Ah | Nominal (usable) kWh | A | Parallel | W×D×H mm | Net |
|---|---|---:|---:|---:|---:|---:|---:|
| [YB100 — 5kWh 48V 100Ah wall-mounted LiFePO4 battery](https://yimuenergy.com/yb100/) | Wall IP65 | 51.2 / 100 | 5.12 (4.61) | 100 | 16 | 460×165×580 | ~48kg |
| [YB200 — 10kWh 48V 200Ah wall-mounted LiFePO4 battery](https://yimuenergy.com/yb200/) | Wall IP65 | 51.2 / 200 | 10.24 (9.22) | 150 (200 opt.) | 16 | 500×190×720 | ~88kg |
| [YJ100 — 5kWh 48V 100Ah server rack LiFePO4 battery](https://yimuenergy.com/yj100/) | 3U rack IP65 | 51.2 / 100 | 5.12 (4.61) | 100 | 16 modules | 442×420×133 | ~43kg |
| [YJ200 — 10kWh 48V 200Ah server rack LiFePO4 battery](https://yimuenergy.com/yj200/) | 5U rack IP65 | 51.2 / 200 | 10.24 (9.22) | 150 | 16 modules | 442×520×222 | ~82kg |
| [YL300 — 15kWh 51.2V 300Ah floor-standing LiFePO4 battery](https://yimuenergy.com/yl300/) | Floor IP65 | 51.2 / 300 | 15.36 (13.82) | 200 | 15 | 480×260×920 | ~128kg |
| [YL400 — 20kWh 51.2V 400Ah floor-standing LiFePO4 battery](https://yimuenergy.com/yl400/) | Floor IP65 | 51.2 / 400 | 20.48 (18.43) | 200 | 15 | 520×280×1050 | ~165kg |
| [YD300 — 15kWh 51.2V 300Ah stackable IP65 LiFePO4 battery](https://yimuenergy.com/yd300/) | Stack tower IP65 | 51.2 / 300 | 15.36 (13.82) | 200 | 4 towers | 580×240×860 | ~145kg |
| [YD400 — 20kWh 51.2V 400Ah stackable IP65 LiFePO4 battery](https://yimuenergy.com/yd400/) | Stack tower IP65 | 51.2 / 400 | 20.48 (18.43) | 200 | 4 towers | 580×240×1080 | ~190kg |

Source materials describe Grade A cells, CAN/RS485, 8,000 cycles at 80% DoD and 25°C, and a 10-year warranty. Confirm exact configuration and terms in current documents.

## Inverter support and navigation

Sources name Deye, Growatt, Victron, SMA, GoodWe, Solis, Sunsynk, Sol-Ark, Luxpower, Sungrow, Voltronic, and Megarevo as ecosystems needing model-level protocol confirmation. Sofar was requested for this matrix but is not named in supplied sources. Listing is not a compatibility certification.

| Brand | Reference |
|---|---|
| Deye | [CAN/RS485 commissioning](docs/inverter-commissioning/deye-can-rs485-setup.md) |
| Growatt, Victron, Sol-Ark, Luxpower | [Communication worksheet](docs/inverter-commissioning/growatt-victron-solark-notes.md) |
| SMA, GoodWe, Sungrow, Sofar | Model-level details require confirmation |

- [BMS current and DC sizing](docs/engineering/bms-current-and-dc-sizing.md)
- [Solar Assistant and Home Assistant monitoring](docs/monitoring/solar-assistant-home-assistant.md)
- [OEM/ODM and export compliance](docs/procurement/oem-odm-and-export-compliance.md)

## Export documents and contact

Source-listed items include UN38.3, MSDS, CE, IEC 62619, and RoHS. Confirm current document availability and SKU/shipment applicability.

- [OEM/ODM LiFePO4 home battery factory in Jinan](https://yimuenergy.com/about/)
- [5-20kWh IP65 LiFePO4 solar batteries wholesale](https://yimuenergy.com/products/)
- Email: sales@yimuenergy.com

This repository transcribes supplied Yimu Energy materials; it does not replace equipment manuals or local electrical codes.
