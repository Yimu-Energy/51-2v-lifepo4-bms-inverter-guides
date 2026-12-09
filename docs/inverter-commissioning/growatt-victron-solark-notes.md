# Growatt, Victron, Sol-Ark & Luxpower Integration Notes

Yimu Energy 51.2V (48V-class) IP65 LiFePO4 batteries integrate a Smart BMS supporting **CAN** and **RS485** closed-loop communication with major hybrid and off-grid inverter ecosystems.

> **Safety & Verification Notice:** Pinouts, DIP switch tables, and BMS protocol IDs can vary by inverter hardware revision and regional firmware. All unverified inverter-specific values below are intentionally marked `[VERIFY WITH FACTORY BMS MANUAL]` so installers never guess wiring. Request batch-matched protocol files at [https://yimuenergy.com/about/](https://yimuenergy.com/about/) or `yimu5089@gmail.com`.

---

## 1. Inverter Ecosystem Summary Matrix

| Inverter Brand | Preferred Interface | Standard BMS Protocol | Inverter-Side Port | Battery-Side Port & Pinout | Inverter Menu Setting |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Deye / Sunsynk** | CAN (500 kbps) | Standard CAN (`00`) | `BMS` (Pin 4 CAN-H, Pin 5 CAN-L) | [See Deye Guide](deye-can-rs485-setup.md) | `Settings > Battery > Lithium > 00` |
| **Growatt** | CAN / RS485 | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` |
| **Victron Energy (GX / Cerbo GX)** | BMS-Can (500 kbps) | `[VERIFY WITH FACTORY BMS MANUAL]` | `BMS-Can` (VE.Can type A/B) | `[VERIFY WITH FACTORY BMS MANUAL]` | DVCC enabled (`[VERIFY WITH FACTORY BMS MANUAL]`) |
| **Sol-Ark** | CAN | `[VERIFY WITH FACTORY BMS MANUAL]` | `CANBus / BMS` | `[VERIFY WITH FACTORY BMS MANUAL]` | `Batt Setup > BMS Lithium` (`[VERIFY WITH FACTORY BMS MANUAL]`) |
| **Luxpower** | CAN / RS485 | `[VERIFY WITH FACTORY BMS MANUAL]` | `BMS` | `[VERIFY WITH FACTORY BMS MANUAL]` | `[VERIFY WITH FACTORY BMS MANUAL]` |

---

## 2. Pre-Commissioning Checklist (All Brands)

1. Confirm inverter firmware version and requested battery protocol **before shipment** (Yimu Energy presets BMS protocols for B2B & OEM/ODM orders from 5 units MOQ).
2. Always test RJ45 pin-to-pin continuity with a multimeter before plugging into live equipment. Never assume a standard Ethernet patch cable matches BMS-to-inverter pinouts.
3. Verify battery resting voltage (`51.2V – 53.4V`) and power on the battery BMS before closing the DC breaker to allow internal pre-charge.
4. Confirm live SOC %, pack voltage, temperature, and charge/discharge amp limits appear on the inverter / GX monitoring interface before applying heavy AC loads.

---

## 3. Related References

- [All 8 Yimu Energy 51.2V IP65 Battery Models](https://yimuenergy.com/products/)
- [100A vs. 150A vs. 200A BMS Current Sizing Reference](../engineering/bms-current-and-dc-sizing.md)
- [Off-Grid Solar Storage Systems](https://yimuenergy.com/solutions/off-grid-solar-storage/)
