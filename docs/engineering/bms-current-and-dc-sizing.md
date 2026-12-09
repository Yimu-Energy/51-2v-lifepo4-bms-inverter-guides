# 100A vs. 150A vs. 200A BMS — Current Sizing, Copper Cable & DC Protection

Matching usable kilowatt-hours (kWh) is only half of residential 51.2V LiFePO4 system sizing. The other half is matching the inverter's peak DC draw to the battery's **continuous BMS discharge current rating (`100A`, `150A`, or `200A`)**.

- **Full Product Lineup:** [5–20 kWh IP65 LiFePO4 Solar Batteries](https://yimuenergy.com/products/)

---

## 1. Loaded-Voltage Power Math (Why `51.2V × Amps` Overstates Safe Load)

Multiplying nominal `51.2V × 100A = 5,120W` overstates real AC inverter capacity for two physical reasons:
1. **Inverter Conversion Loss (~92% efficiency example):** Delivering `5,000W` AC requires `5,000W ÷ 0.92 ≈ 5,435W` DC input.
2. **Loaded Voltage Sag at Lower SOC:** At an illustrative loaded voltage of `48.0V`, a `5 kW` AC load draws `5,435W ÷ 48.0V = 113.2A DC`, exceeding a single `100A` BMS continuous rating.

```text
Required DC Current (A) = Continuous AC Load (W) ÷ Inverter Efficiency ÷ Minimum Design Loaded Voltage (V)
```

*(Note: `48.0V` and `92%` are worked calculation examples, not universal minimums. Always confirm minimum design voltage, thermal derating, and surge ratings in the exact battery and inverter datasheets.)*

| BMS Continuous Rating | Nominal DC Power (51.2V) | Calculated AC Output (48.0V, 92% Eff., Before Margin) | Typical C-Rate | Matching Yimu 51.2V IP65 Models |
| :--- | :--- | :--- | :--- | :--- |
| **100A BMS** | 5,120 W | **~4.4 kW** | 1.0C (on 100Ah) | [YB100 (5.12 kWh wall)](https://yimuenergy.com/yb100/) · [YJ100 (5.12 kWh rack)](https://yimuenergy.com/yj100/) |
| **150A BMS** | 7,680 W | **~6.6 kW** | 0.75C (on 200Ah) | [YB200 (10.24 kWh wall)*](https://yimuenergy.com/yb200/) · [YJ200 (10.24 kWh rack)](https://yimuenergy.com/yj200/) |
| **200A BMS** | 10,240 W | **~8.8 kW** | 0.5C–0.67C (300–400Ah) | [YL300 (15.36 kWh)](https://yimuenergy.com/yl300/) · [YL400 (20.48 kWh)](https://yimuenergy.com/yl400/) · [YD300](https://yimuenergy.com/yd300/) · [YD400](https://yimuenergy.com/yd400/) |

*\*Note: `YB200` ships standard with a `150A` BMS and offers an optional `200A` BMS configuration.*

---

## 2. Copper Cable Cross-Section & DC OCPD Reference

Select conductors and overcurrent protection devices (OCPDs—fuses or DC breakers) based on installed ampacity, round-trip voltage drop, terminal temperature ratings, prospective fault current, and local electrical codes (e.g., NFPA 70 / NEC or IEC standards).

| Design Current | Copper Cable Cross-Section Reference | Illustrative OCPD Arithmetic (Where 125% Rule Applies) | Engineering Checks Before Selection |
| :--- | :--- | :--- | :--- |
| **100A** | `4 AWG` (≈21.2 mm²) or `25 mm²` metric | `100A × 1.25 = 125A` | Verify equipment terminal rating, installed ampacity, and round-trip drop |
| **150A** | `1/0 AWG` (≈53.5 mm²) or `50 mm²` metric | `150A × 1.25 = 187.5A` | Check bundling/temperature derating and time-current curve |
| **200A** | `2/0 AWG` (≈67.4 mm²) or `70 mm²` metric | `200A × 1.25 = 250A` | Confirm conductor ampacity meets or exceeds OCPD rating under local code |
| **300A–400A Main Bus** | `4/0 AWG` (≈107 mm²) or parallel approved conductors | Size main and branch protection separately | Verify busbar rating, equal branch lengths, and fault interrupt capacity |

> **DC Voltage Rating Warning:** Always check maximum battery charging voltage (up to `58.4V` on some 16S profiles) and prospective short-circuit fault current. A fuse or breaker rated only `58V DC` maximum is unsuitable if charging voltage reaches `58.4V`; specify **60V+ DC-rated** protection with adequate interrupting capacity (e.g., Class-T fuses or appropriately rated DC MCCBs).

---

## 3. Single 200A Cabinet vs. Parallel 100A / 150A Bank

| Design Factor | 1× 200A Cabinet (`YL300`/`YL400`/`YD300`/`YD400`) | 2× 100A Parallel (`YB100`/`YJ100`) | 2× 150A Parallel (`YB200`/`YJ200`) |
| :--- | :--- | :--- | :--- |
| **Nominal / Usable Energy (90% DoD)** | 15.36–20.48 kWh (13.82–18.43 kWh) | 10.24 kWh (9.22 kWh) | 20.48 kWh (18.43 kWh) |
| **Planning Current Budget** | **200A** (single unified BMS) | **~170A–180A** (allowing 10–15% sharing margin) | **~255A–270A** (allowing 10–15% sharing margin) |
| **Wiring & Labor** | Lowest (1 DC cable pair, no busbar required) | Moderate (busbar + equal-length leads + DIP IDs) | Moderate (busbar + equal-length leads + DIP IDs) |
| **Single-Unit Fault Redundancy** | Single unit | If 1 unit trips, 100A (~4.4 kW) remains | If 1 unit trips, 150A (~6.6 kW) remains |

---

## 4. Honest Engineering Boundaries

- **Inductive Motor Surges:** Running power does not equal motor starting inrush (well pumps, HVAC compressors). Confirm peak surge current vs. duration in both battery and inverter manuals.
- **Zero-Degree Charging Limit:** Standard LiFePO4 cells must **not** be charged below `0°C` unless equipped with active thermal heating.
- **No Daisy-Chaining Parallel Power Leads:** Always use a shared copper DC busbar with equal-length positive and negative leads for parallel banks.
