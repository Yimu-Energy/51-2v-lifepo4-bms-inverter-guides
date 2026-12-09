# Growatt, Victron, Sol-Ark & Luxpower — BMS Integration Checklist

Yimu Energy **51.2V (48V-class) IP65 LiFePO4 batteries** include Smart BMS hardware with **CAN and RS485** interfaces compatible with major residential hybrid and off-grid inverter ecosystems, including **Growatt, Victron Energy, Sol-Ark, Luxpower, Sunsynk, SMA, GoodWe, Sungrow, Sofar, and Voltronic**.

> **Engineering Safety Note:** Specific RJ45 pin assignments, inverter protocol selection codes, and BMS DIP switch positions can vary by inverter model and battery firmware revision. Fields marked `[VERIFY WITH FACTORY BMS MANUAL]` must be confirmed against the Yimu Energy factory BMS manual shipped with your batch before energizing.

---

## 1. Pre-Commissioning Compatibility Checklist

Before connecting any closed-loop communication cable:

1. **Confirm Inverter DC Operating Window:** Verify the inverter accepts a 16S LiFePO4 voltage window (`44.8V – 57.6V` typical operating range, up to `58.4V` max charge depending on profile).
2. **Match Continuous BMS Amps:** Verify inverter `Max Charge / Discharge Current` does not exceed the battery bank's continuous BMS rating (`100A`, `150A`, or `200A` per unit; see [BMS Current & DC Sizing Guide](../engineering/bms-current-and-dc-sizing.md)).
3. **Confirm Protocol & Cable Pinout:** Never assume a standard T568B Ethernet patch cable matches both the inverter `BMS/CAN` port and the battery `CAN` port.

---

## 2. Brand-by-Brand Integration Parameters

| Inverter Brand | Target Port | Bus Type | Inverter Protocol / Setting | RJ45 Pinout (Inverter Side) | Battery DIP / Protocol Setting |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Deye / Sunsynk / Sol-Ark** | `BMS` / `CAN` | CAN (preferred) | `Lithium` Mode (`00` typical for standard CAN; `[VERIFY WITH FACTORY BMS MANUAL]`) | Pin 4 = CAN-H, Pin 5 = CAN-L (Deye LV standard) | `[VERIFY WITH FACTORY BMS MANUAL]` |
| **Growatt** (SPF / SPH) | `BMS` | CAN or RS485 | `[VERIFY WITH FACTORY BMS MANUAL]` (e.g., Protocol `L01`–`L52` depending on SPF vs. SPH) | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` |
| **Victron Energy** (Cerbo GX / Venus OS) | `BMS-Can` (500 kbps) | CAN | Enable `BMS-Can` 500 kbps in Venus OS DVCC settings (`[VERIFY WITH FACTORY BMS MANUAL]`) | Victron `BMS-Can` standard (`[VERIFY WITH FACTORY BMS MANUAL]` for crossover cable) | `[VERIFY WITH FACTORY BMS MANUAL]` |
| **Luxpower** (LXP / SNA) | `BMS` / `CAN` | CAN | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` |
| **Voltronic / Axpert** | `BMS` | RS485 / CAN | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` |

---

## 3. Open-Loop Fallback Guidelines (Only When Closed-Loop Is Unavailable)

If commissioning a legacy inverter without closed-loop BMS communication:
- Set bulk/absorption charge voltage, float voltage, and low-DC cut-off strictly within the specific Yimu battery datasheet limits (`[VERIFY WITH FACTORY BMS MANUAL]` for exact model charge/float voltages).
- Manually cap inverter `Max Charge Current` and `Max Discharge Current` below the battery's continuous BMS rating with a safety margin.
- Note that SOC % calculated by voltage alone on LiFePO4's flat discharge curve will drift; closed-loop CAN/RS485 communication is always recommended for residential deployments.

---

## 4. Pre-Shipment Factory Protocol Preset (OEM/ODM & Distributors)

For distributors and EPCs standardizing on a specific inverter brand (e.g., Growatt SPH, Victron Cerbo GX, or Sol-Ark 15K), Yimu Energy presets the target BMS communication profile and tests closed-loop communication prior to crating.

- **Product Matrix:** [https://yimuenergy.com/products/](https://yimuenergy.com/products/)
- **OEM/ODM & Factory Verification:** [https://yimuenergy.com/about/](https://yimuenergy.com/about/)
