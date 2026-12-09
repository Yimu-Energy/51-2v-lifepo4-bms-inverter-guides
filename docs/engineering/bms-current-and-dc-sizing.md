# 100A vs. 150A vs. 200A BMS Current Sizing & DC Protection Reference

> **Quick Engineering Summary:** Compare **100A vs. 150A vs. 200A BMS** ratings using loaded voltage and inverter efficiency—not nominal `51.2V × A` alone. At an illustrative `48.0V` loaded voltage and `92%` inverter efficiency, continuous AC output is roughly **4.4 kW (100A)**, **6.6 kW (150A)**, and **8.8 kW (200A)** before reserve margin. Actual limits depend on the specific battery datasheet, inverter specs, ambient temperature, and motor-starting surge requirements.

Explore the full lineup at [5-20kWh IP65 LiFePO4 Solar Batteries Wholesale](https://yimuenergy.com/products/).

---

## 1. Loaded-Voltage Sizing Formula

Multiplying `51.2V × 100A = 5,120W` overstates safe continuous AC inverter load because:
1. Inverter DC-to-AC conversion losses (~92% efficiency example) require higher DC input (`5,000W ÷ 0.92 ≈ 5,435W`).
2. Loaded terminal voltage drops at lower SOC and under heavy discharge (e.g., `5,435W ÷ 48.0V = 113.2A DC`), which exceeds a 100A continuous BMS rating.

```text
Required DC Current (A) = Continuous AC Load (W) ÷ Inverter Efficiency ÷ Minimum Design Loaded Voltage (V)
```

| BMS Continuous Rating | Nominal DC Power (`51.2V`) | Calculated AC Output (`48.0V`, `92%` Eff.; Before Margin) | Typical Planning Fit | Matching Yimu 51.2V IP65 Models |
| :--- | :--- | :--- | :--- | :--- |
| **100A BMS** | 5,120 W | **~4.4 kW** | Baseline backup circuits (<3.8–4.4 kW steady) | [YB100 (5.12 kWh wall)](https://yimuenergy.com/yb100/) · [YJ100 (5.12 kWh rack)](https://yimuenergy.com/yj100/) |
| **150A BMS** | 7,680 W | **~6.6 kW** | 5–6 kW hybrid systems (verify motor surges) | [YB200 (10.24 kWh wall)*](https://yimuenergy.com/yb200/) · [YJ200 (10.24 kWh rack)](https://yimuenergy.com/yj200/) |
| **200A BMS** | 10,240 W | **~8.8 kW** | 8 kW systems; 10 kW full load exceeds this 48V example | [YL300 (15.36 kWh)](https://yimuenergy.com/yl300/) · [YL400 (20.48 kWh)](https://yimuenergy.com/yl400/) · [YD300](https://yimuenergy.com/yd300/) · [YD400](https://yimuenergy.com/yd400/) |

*\*Note: YB200 ships standard with a 150A BMS and offers an optional 200A BMS configuration.*

---

## 2. Copper Cable Cross-Section & DC Overcurrent Protection (Reference)

> **Engineering Boundary:** The figures below are cross-section references and arithmetic examples, **not** universal code-approved combinations. Always calculate installed ampacity, round-trip voltage drop (both positive and negative leads), temperature/bundling derating, terminal temperature limits, and local NEC / IEC electrical code requirements.

| Design Current | Copper Cable Cross-Section Reference | Illustrative 125% OCPD Math | Verification Notes |
| :--- | :--- | :--- | :--- |
| **100A** | `4 AWG` (~21.2 mm²) or `25 mm²` metric | `100A × 1.25 = 125A` (where applicable) | Confirm equipment manual, round-trip voltage drop, and terminal rating |
| **150A** | `1/0 AWG` (~53.5 mm²) or `50 mm²` metric | `150A × 1.25 = 187.5A` | Apply ambient temperature & bundling derating |
| **200A** | `2/0 AWG` (~67.4 mm²) or `70 mm²` metric | `200A × 1.25 = 250A` | Confirm lug/terminal ampacity and DC breaker/fuse breaking capacity |
| **300A–400A Main Bus** | `4/0 AWG` (~107 mm²) or approved parallel conductors | Calculate main & branch OCPD separately | Verify busbar ampacity, equal branch cable lengths, and fault current |

**DC Voltage Rating Warning:** Check the maximum charging voltage (`up to 57.6V–58.4V` on 16S LiFePO4) and prospective short-circuit fault current. A fuse or breaker rated only `58V DC` is unsuitable; specify **`60V+ DC`** rated protection (such as Class-T fuses or appropriately rated DC breakers).

---

## 3. Single 200A Cabinet vs. Parallel 100A / 150A Bank

| Design Factor | 1× 200A Single Cabinet (`YL300/YL400/YD300/YD400`) | 2× 100A Parallel (`2× YB100/YJ100`) | 2× 150A Parallel (`2× YB200/YJ200`) |
| :--- | :--- | :--- | :--- |
| **Nominal / Usable Energy (90% DoD)** | 15.36–20.48 kWh (13.82–18.43 kWh) | 10.24 kWh (9.22 kWh) | 20.48 kWh (18.43 kWh) |
| **Illustrative Current Budget** | **200A** (single unified BMS) | **~170A – 180A** (allowing 10–15% sharing margin) | **~255A – 270A** (allowing 10–15% sharing margin) |
| **Calculated AC Output (`48V, 92%`)** | ~8.8 kW | ~7.5 – 7.9 kW | ~11.2 – 11.9 kW |
| **Wiring & Labor** | **Lowest:** 1 DC pair, no external busbar | Moderate: busbar + equal-length leads + DIP | Moderate: busbar + equal-length leads + DIP |

---

## 4. Five Common Causes of BMS Overcurrent Trips

1. **Inverter Max Discharge Current Left Above Battery Limit** in open-loop (`Use Batt V`) mode or after CAN loss.
2. **Low-SOC Current Spike** (~10% higher current at 48V vs. 53V for the same AC watts).
3. **Daisy-Chained Parallel Power Cables** instead of star-topology copper busbar wiring with equal-length leads.
4. **Thermal Derating** in hot, unventilated enclosures.
5. **Inverter Pre-Charge Inrush** when closing the DC breaker without powering the battery BMS switch first.
