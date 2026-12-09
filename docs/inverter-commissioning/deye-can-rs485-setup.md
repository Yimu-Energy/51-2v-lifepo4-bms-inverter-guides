# Deye Hybrid Inverter + 51.2V IP65 LiFePO4 Battery Commissioning Guide

> **Quick Engineering Summary:** A reliable Deye low-voltage (`48V` class) hybrid inverter + 51.2V LiFePO4 setup starts with DC current sizing (`AC Load W ÷ 51.2V ÷ 0.92`), then a verified RJ45 CAN connection on Deye's dedicated `BMS` port (**Pin 4 = CAN-H, Pin 5 = CAN-L**), and finally enabling **Lithium Mode** (`00` on standard CAN profiles) and confirming live telemetry under `Li-BMS`.

For full product specs, see [15kWh 51.2V 300Ah Floor-Standing LiFePO4 Battery (YL300)](https://yimuenergy.com/yl300/) and the full [5-20kWh IP65 LiFePO4 Solar Batteries Wholesale Catalog](https://yimuenergy.com/products/).

---

## 1. Matching Deye Low-Voltage Inverter Tiers to Battery Continuous BMS Current

Every Deye LV residential hybrid inverter (e.g., `SUN-5K/8K-SG01LP1`, `SG04LP1`, `SUN-8K/10K/12K-SG04LP3`) operates on a nominal 48V DC bus (40V–60V operating window). Modern 16S **51.2V LiFePO4 batteries** operate between `44.8V` and `57.6V`.

**DC Current Sizing Formula:**
```text
DC Discharge Current (A) = Inverter AC Load (W) ÷ 51.2 V ÷ 0.92
```

*Example:* An **8 kW** Deye inverter near full backup load pulls ~**170A DC** (and its hardware limit reaches **190A**). A single 100A-rated 5.12 kWh pack cannot sustain full backup load and will trip its BMS unless `Max A Discharge` is capped.

| Deye LV Inverter Tier | Typical Inverter Max DC Rating | Recommended Continuous Bank Current | Suggested Yimu 51.2V IP65 Setup |
| :--- | :--- | :--- | :--- |
| **5 kW** (`SUN-5K-SG03/04LP1`) | ~120A | 100A – 150A | 1× [YB200 (10.24 kWh, 150A)](https://yimuenergy.com/yb200/) or 2× [YJ100 (5.12 kWh, 100A)](https://yimuenergy.com/yj100/) |
| **8 kW** (`SUN-8K-SG01LP1`) | 190A | 200A | 1× [YL300 (15.36 kWh, 200A)](https://yimuenergy.com/yl300/) or 1× [YD300 (15.36 kWh, 200A)](https://yimuenergy.com/yd300/) |
| **10 kW** (`SUN-10K-SG04LP3`) | 210A | 200A – 300A | 1× [YL400 (20.48 kWh, 200A)](https://yimuenergy.com/yl400/) (cap inverter at 200A) or 2× [YJ200 (10.24 kWh)](https://yimuenergy.com/yj200/) (300A combined) |
| **12 kW – 15 kW+** (`SUN-12K-SG04LP3`) | 240A+ | 300A – 400A | 2× YL300 / YL400 in parallel (400A) or 2× [YD400](https://yimuenergy.com/yd400/) towers (400A) |

---

## 2. CAN vs. RS485 Wiring & RJ45 Pinout

CAN bus is strongly preferred over RS485 for residential lithium setups because differential CAN signaling resists switching noise near high-current DC cables and handles multi-unit parallel banks cleanly.

- **Standard Deye BMS Port (RJ45) CAN Pins:**
  - **Pin 4:** `CAN-H`
  - **Pin 5:** `CAN-L`
- **Do Not Mix Up Pins 1–3 / Pin 6:** Pins 1–3 are commonly assigned to RS485 and Pin 6 may carry ground on certain hardware revisions. Avoid unverified Ethernet patch cables that bridge unused pins.
- **Verify Straight-Through vs. Crossover Mapping:** Most Deye-ready packs use a straight-through Pin 4-to-4 and Pin 5-to-5 cable. Always confirm the exact battery-side RJ45 pinout diagram shipped with your crate (`[VERIFY WITH FACTORY BMS MANUAL]` for custom OEM pinouts).

---

## 3. Six-Step Commissioning Checklist

1. **Verify DC Polarity & Open-Circuit Voltage:** Check positive/negative leads, cable gauge, and DC breaker rating. Resting 16S LiFePO4 voltage should measure `51.2V – 53.4V`.
2. **Connect CAN Cable to the `BMS` Port:** Plug the tested RJ45 cable from the master battery's `CAN` port into Deye's dedicated `BMS` port (never `Meter`, `Modbus`, or `Parallel`).
3. **Power Up Battery First:** Switch on the battery BMS first so internal pre-charge stabilizes DC bus capacitors, then close the external DC breaker and power on the Deye inverter.
4. **Enable Lithium Mode:** On Deye LCD go to `Settings > Battery Setup` → select **Lithium** (not `Use Batt V`), enable **Activate Battery** if required, and select the confirmed **Lithium Mode code** (typically `00` for standard CAN; `[VERIFY WITH FACTORY BMS MANUAL]` if using regional firmware).
5. **Confirm Live `Li-BMS` Screen:** Tap the battery icon on the main dashboard → open `Li-BMS` and confirm live SOC %, pack voltage, temperature, and charge/discharge amp limits with zero `F58` alarms.
6. **Set Amp Caps & Reserve SOC:** Confirm `Max A Charge`, `Max A Discharge`, and shutdown/backup SOC (typically `10% – 20%` for 80%–90% DoD).

---

## 4. Parallel Bank Rules

- **Model Parallel Limits:**
  - Wall-Mounted (`YB100/YB200`) & Server Rack (`YJ100/YJ200`): up to **16 units/modules**
  - Floor-Standing (`YL300/YL400`): up to **15 units** (`307.2 kWh` max)
  - Stackable (`YD300/YD400`): up to **4 towers** (`81.92 kWh` max)
- **Pre-Balance Voltage:** Keep resting voltage difference across parallel units under **`0.5V`** (~5% SOC) before closing breakers.
- **Star-Topology Busbar Wiring:** Run equal-length positive and negative cables from every unit to a shared copper DC busbar rather than daisy-chaining high currents through one pack.
- **Master-Slave Addressing:** Set DIP/screen IDs sequentially starting at Master (`Address 1`). Connect only the Master `CAN` port to the inverter; link slaves via battery-to-battery RS485 (`[VERIFY WITH FACTORY BMS MANUAL]` for exact DIP switch table).

---

## 5. Troubleshooting `F58` & Common Faults

| Symptom / Warning | Most Likely Root Cause | Field Fix |
| :--- | :--- | :--- |
| **`F58` BMS Communication Fault** | Wrong RJ45 port, Pin 4/5 CAN mismatch, wrong Lithium Mode code, or wrong master DIP address | Move cable to `BMS` port, test Pin 4 (`CAN-H`) / Pin 5 (`CAN-L`), confirm protocol code (`00`), and reboot BMS + inverter |
| **Trips Under Heavy Startup Load** | Inverter DC draw exceeds single battery BMS limit (e.g., 8 kW on 100A BMS) | Temporarily cap `Max A Discharge`; upgrade to 200A unit (`YL300`/`YD300`) or add parallel module |
| **SOC Drifts or Jumps** | Left in open-loop `Use Batt V` mode | Switch to closed-loop `Lithium` CAN mode and run one 100% charge cycle to recalibrate |
| **Uneven Current in Parallel Bank** | Unequal cable lengths, loose lug torque, or voltage mismatch | Use equal-length cables to a shared busbar, torque lugs to spec, and verify all slave IDs in `Li-BMS` |
| **No Charging in Cold Weather** | Ambient temperature ≤0°C tripped low-temp charge protection | Install IP65 unit in a temperature-moderated garage/utility room within `0°C–55°C` charge range |
