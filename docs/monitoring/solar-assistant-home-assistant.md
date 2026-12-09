# Solar Assistant & Home Assistant Integration Notes

This document outlines common telemetry architectures for monitoring **Yimu Energy 51.2V (48V-class) IP65 LiFePO4 batteries** in **Solar Assistant** and **Home Assistant**.

> **Verification Notice:** Specific BMS UART/RS485/RS232 baud rates, Modbus register maps, and supported Solar Assistant driver profiles depend on the BMS board revision in your shipment. Items marked `[VERIFY WITH FACTORY BMS MANUAL]` must be confirmed with Yimu Energy engineering before deployment.

---

## 1. Two Standard Telemetry Architectures

### Option A: Inverter-Passthrough Monitoring (Simplest, Recommended First)
1. Connect the battery bank to your hybrid inverter (e.g., Deye, Growatt, Victron, Luxpower) via **closed-loop CAN** ([see Deye setup](https://github.com/Yimu-Energy/51-2v-lifepo4-bms-inverter-guides/blob/main/docs/inverter-commissioning/deye-can-rs485-setup.md)).
2. Connect Solar Assistant or Home Assistant (e.g., `SolarMAN`, `ESPHome`, or `Victron Venus OS / MQTT`) to the **inverter**.
3. **Pros:** Zero extra RS485/RS232 adapters on the battery; reads bank SOC, voltage, charge/discharge current, and inverter power in one place.
4. **Limitation:** Inverter passthrough typically reports bank-level totals rather than individual cell voltages (`Cell 1 – Cell 16`).

### Option B: Direct BMS Telemetry (Cell-Level Voltages & Per-Pack Data)
1. Connect an isolated USB-to-RS485 (or RS232, depending on model port) adapter from the Solar Assistant / Raspberry Pi host to the master battery's monitoring port.
2. **Port & Protocol Details:**
   - Port type (`RS485` / `RS232`): `[VERIFY WITH FACTORY BMS MANUAL]`
   - Baud rate (commonly `9600` or `115200` bps): `[VERIFY WITH FACTORY BMS MANUAL]`
   - Solar Assistant / BMS protocol driver selection: `[VERIFY WITH FACTORY BMS MANUAL]`
   - RS485 pinout (`A+`, `B-`, `GND`): `[VERIFY WITH FACTORY BMS MANUAL]`

---

## 2. Field Troubleshooting Checklist

- **Never share the same RS485 bus with an incompatible inverter port:** If your inverter uses CAN (`Pin 4/5`), keep monitoring adapters physically isolated on the designated monitoring port.
- **Use an isolated USB-to-RS485 converter** to avoid ground loops between the 51.2V DC system and AC-powered Raspberry Pi / mini-PC hosts.
- **Need exact Modbus/RS485 register tables for your OEM batch?** Contact `yimu5089@gmail.com` or visit [https://yimuenergy.com/about/](https://yimuenergy.com/about/) with your battery serial/model (`YB100–YD400`).
