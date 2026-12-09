# Deye Hybrid Inverter — 51.2V IP65 LiFePO4 CAN/RS485 Setup & F58 Troubleshooting

This commissioning reference covers closed-loop BMS integration between **Yimu Energy 48V-class (51.2V) IP65 LiFePO4 batteries** (`YB100`, `YB200`, `YJ100`, `YJ200`, `YL300`, `YL400`, `YD300`, `YD400`) and **Deye low-voltage 48V hybrid inverters** (such as `SUN-5K/8K-SG01LP1`, `SG04LP1`, and `SUN-8K/10K/12K-SG04LP3`).

- **Related Battery Models:** [YL300 15.36 kWh Floor-Standing](https://yimuenergy.com/yl300/) · [YL400 20.48 kWh Floor-Standing](https://yimuenergy.com/yl400/) · [YB200 10.24 kWh Wall-Mounted](https://yimuenergy.com/yb200/) · [All 8 IP65 Models](https://yimuenergy.com/products/)

---

## 1. DC Current Sizing Formula & Deye Tier Matching

Deye low-voltage residential hybrid inverters operate on a nominal 48V DC bus (typically 40V–60V window). Modern 16S `51.2V` LiFePO4 packs operate cleanly between `44.8V` and `57.6V`.

```text
DC Discharge Current (A) = Continuous Inverter AC Load (W) ÷ 51.2 V ÷ 0.92 (Efficiency)
```

- Example: An **8 kW** Deye inverter near full backup load draws roughly **170A DC** (hardware limit reaches **190A**). A single 100A-rated `5.12 kWh` pack (`YB100` / `YJ100`) cannot carry full 8 kW backup load and will trip its BMS overcurrent protection.

| Deye LV Inverter Tier | Typical Max DC Rating | Recommended Bank Continuous Rating | Suggested Yimu 51.2V IP65 Configuration |
| :--- | :--- | :--- | :--- |
| **5 kW** (`SUN-5K-SG03/04LP1`) | ~120A | 100A – 150A | 1× [YB200 (10.24 kWh, 150A)](https://yimuenergy.com/yb200/) or 2× [YJ100 (5.12 kWh, 100A each)](https://yimuenergy.com/yj100/) |
| **8 kW** (`SUN-8K-SG01LP1`) | 190A | 200A | 1× [YL300 (15.36 kWh, 200A)](https://yimuenergy.com/yl300/) or 1× [YD300 (15.36 kWh, 200A)](https://yimuenergy.com/yd300/) |
| **10 kW** (`SUN-10K-SG04LP3`) | 210A | 200A – 300A | 1× [YL400 (20.48 kWh, 200A)](https://yimuenergy.com/yl400/) (cap inverter at 200A) or 2× [YJ200 (10.24 kWh, 150A each)](https://yimuenergy.com/yj200/) |
| **12 kW – 15 kW+** (`SUN-12K-SG04LP3`) | 240A+ | 300A – 400A | 2× YL300 / YL400 in parallel (400A) or 2× [YD400](https://yimuenergy.com/yd400/) towers |

---

## 2. CAN vs. RS485 BMS Wiring & RJ45 Pinout

**CAN bus is strongly preferred** over RS485 for residential Deye installations due to superior noise immunity near high-current DC cables and cleaner multi-module parallel handling.

- **Standard Deye RJ45 `BMS` Port CAN Pins:**
  - **Pin 4:** `CAN-H`
  - **Pin 5:** `CAN-L`
- **Avoid Mixing RS485 Pins:** Pins 1–3 are commonly assigned to RS485 and Pin 6 may carry ground on certain hardware revisions. Do **not** use an unverified off-the-shelf Ethernet patch cable without checking pin continuity; straight-through `Pin 4-to-4` and `Pin 5-to-5` (with unused pins isolated if required by your batch) is standard.
- **Battery-Side RJ45 Pinout Confirmation:** `[VERIFY WITH FACTORY BMS MANUAL]` *(Confirm exact RJ45 pin mapping and DIP switch table for your specific Yimu BMS hardware revision before energizing.)*

---

## 3. 6-Step Commissioning Checklist

1. **Check DC Polarity & Open-Circuit Voltage:** Verify positive/negative polarity, cable gauge, and DC breaker rating. Resting voltage on a 16S LiFePO4 pack is normally `51.2V – 53.4V`.
2. **Connect Master Battery `CAN` Port to Deye `BMS` Port:** Do **not** plug into `Meter`, `Modbus`, or `Parallel` ports.
3. **Power Up Battery First:** Turn on the battery BMS switch first so its internal pre-charge circuit stabilizes DC bus capacitors, then close the external DC breaker and power on the Deye inverter.
4. **Enable Lithium Mode on Deye LCD:** Navigate to `Settings > Battery Setup` → select **`Lithium`** (never `Use Batt V` for closed-loop). Enable `Activate Battery` if prompted, and set **Lithium Mode code** (`00` for standard CAN protocol; confirm exact code if using regional firmware: `[VERIFY WITH FACTORY BMS MANUAL]`).
5. **Confirm Live Data on `Li-BMS` Screen:** Tap the battery icon on the main dashboard → open `Li-BMS`. Confirm live SOC %, pack voltage, cell temperature, and charge/discharge amp limits appear with zero `F58` alarms.
6. **Verify Amp Caps & Reserve SOC:** Review `Max A Charge`, `Max A Discharge`, and minimum backup SOC (typically `10% – 20%` for `80% – 90% DoD`).

---

## 4. Parallel Bank Wiring Rules

- **Model Parallel Limits:**
  - Wall-Mounted (`YB100` / `YB200`) & Server Rack (`YJ100` / `YJ200`): up to **16 units/modules**
  - Floor-Standing (`YL300` / `YL400`): up to **15 units** (up to `307.2 kWh`)
  - Stackable (`YD300` / `YD400`): up to **4 towers** (up to `81.92 kWh`)
- **Pre-Balance Voltage:** Keep resting voltage difference between parallel packs **under 0.5V** (~5% SOC) before closing breakers.
- **Star Topology via Busbar:** Run equal-length positive and negative cables from each pack to a shared copper DC busbar; do not daisy-chain high currents through one pack's terminals.
- **Master-Slave Addressing:** Set DIP/screen addresses sequentially starting at Master (`Address 1`, `[VERIFY WITH FACTORY BMS MANUAL]` for exact DIP bit table). Connect only the Master `CAN` port to Deye; link slave packs via battery-to-battery RS485 ports.

---

## 5. Troubleshooting Matrix (`F58` & Overload Trips)

| Symptom / Warning | Most Likely Root Cause | On-Site Resolution |
| :--- | :--- | :--- |
| **`F58` BMS Communication Fault** | Wrong RJ45 port, Pin 4/5 CAN mismatch, wrong Lithium Mode code, or wrong Master DIP address | Move cable to Deye `BMS` port, verify Pin 4 (`CAN-H`) / Pin 5 (`CAN-L`), confirm Lithium Mode code, and reboot BMS + inverter |
| **Trip Under Heavy Startup Load** | Inverter DC draw exceeds single-unit BMS limit (e.g., 8 kW inverter on one 100A pack) | Lower `Max A Discharge` to test; upgrade to a 200A pack (`YL300`/`YD300`) or add a parallel unit |
| **SOC Reading Drifts or Jumps** | Inverter left in open-loop `Use Batt V` mode on LiFePO4's flat voltage curve | Switch to closed-loop `Lithium` CAN mode and run one 100% full charge cycle for SOC calibration |
| **Uneven Current Across Parallel Packs** | Unequal DC cable lengths, loose lug torque, or voltage mismatch at startup | Use equal-length leads to a shared DC busbar, torque lugs to spec, and verify all slave IDs in `Li-BMS` |
| **No Charging Near 0°C** | Low-temperature charge protection tripped (standard LiFePO4 cannot charge below 0°C) | Relocate or shelter IP65 units within the `0°C – 55°C` charging temperature window |

---

*For factory pre-set CAN profiles and OEM/ODM sample testing, see [OEM/ODM & Export Compliance](https://yimuenergy.com/about/) or visit [yimuenergy.com](https://yimuenergy.com/).*
