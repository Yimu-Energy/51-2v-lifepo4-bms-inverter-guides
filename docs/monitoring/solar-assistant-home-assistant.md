# Solar Assistant & Home Assistant — Telemetry & Monitoring Integration Notes

Many installers and advanced homeowners monitor 51.2V LiFePO4 battery banks using **Solar Assistant** or **Home Assistant** alongside hybrid inverters (Deye, Growatt, Victron, Sol-Ark, Luxpower).

> **Verification Notice:** Specific BMS UART/RS485/RS232 baud rates, Modbus slave IDs, and register maps depend on the exact BMS board and firmware installed in your production batch. Items marked `[VERIFY WITH FACTORY BMS MANUAL]` must be confirmed with Yimu Energy engineering before deployment.

---

## 1. Two Common Monitoring Topologies

### Option A: Indirect Monitoring via Inverter (Recommended First Step)
When the battery Smart BMS is already connected to the hybrid inverter via closed-loop **CAN bus** (`Pin 4 = CAN-H, Pin 5 = CAN-L` on Deye LV), the inverter already receives live pack SOC %, voltage, current, and BMS limits.
- Connect Solar Assistant or Home Assistant (via ESPHome / Solarman / Modbus TCP) directly to the **inverter**.
- **Advantage:** Leaves the battery's primary `CAN` bus untouched and avoids bus contention on the BMS port.

### Option B: Direct Battery BMS Telemetry (RS485 / RS232)
If per-cell voltages and individual parallel pack temperatures are required:
- Use the battery's dedicated **RS232 or secondary RS485 monitoring port** (do *not* unplug or share the active inverter `CAN` link).
- Hardware required: Isolated USB-to-RS485 or USB-to-RS232 adapter (with proper ground isolation to avoid ground loops).
- **BMS Protocol / Baud Rate / Port Pinout:** `[VERIFY WITH FACTORY BMS MANUAL]`
- **Solar Assistant Battery Driver Selection:** `[VERIFY WITH FACTORY BMS MANUAL]` *(Confirm whether your batch uses standard Pylontech RS485/CAN, Pace BMS, or JK/Seplos-compatible telemetry.)*

---

## 2. Field Troubleshooting Checklist

1. **No Data / Timeout on USB-RS485:** Swap `A+` and `B-` data lines (`RS485-A` / `RS485-B`), confirm baud rate (`9600` vs `115200` depending on BMS port: `[VERIFY WITH FACTORY BMS MANUAL]`), and check master/slave DIP address.
2. **Intermittent Drops Near Inverter:** Keep RS485 twisted-pair cables physically separated from high-current DC battery leads and AC output conduits.
3. **Do Not Mix Bluetooth / Wi-Fi Modules with Inverter Control:** Bluetooth/Wi-Fi telemetry availability varies by battery series and is for local monitoring only—not an inverter closed-loop control link.

---

*For project-specific BMS protocol sheets or OEM monitoring customization, contact Yimu Energy via [yimuenergy.com/about/](https://yimuenergy.com/about/).*
