# IP65 vs. IP20 Enclosures & Field Installation Rules

> **Quick Engineering Summary:** Under **IEC 60529**, an **IP20** battery is restricted to dry, climate-controlled indoor rooms with zero moisture protection. An **IP65** enclosure is dust-tight (Level 6) and protected against water jets from any direction (Level 5), making it suitable for unheated garages, damp basements, coastal homes, dusty workshops, and sheltered exterior walls—provided installers preserve shade, airflow clearance, drip loops, and sealed waterproof cable glands.

All 8 Yimu Energy 51.2V models ([YB100](https://yimuenergy.com/yb100/), [YB200](https://yimuenergy.com/yb200/), [YJ100](https://yimuenergy.com/yj100/), [YJ200](https://yimuenergy.com/yj200/), [YL300](https://yimuenergy.com/yl300/), [YL400](https://yimuenergy.com/yl400/), [YD300](https://yimuenergy.com/yd300/), [YD400](https://yimuenergy.com/yd400/)) feature **IP65-sealed enclosures**.

---

## 1. IEC 60529 Enclosure Comparison

| Technical Criterion | IP20 Enclosure | IP54 Enclosure | IP65 Enclosure |
| :--- | :--- | :--- | :--- |
| **Solid & Dust Protection** | Objects >12.5 mm only; open vents admit fine dust | Dust-protected; limited ingress over time | **Dust-tight (Level 6):** Complete seal against fine dust |
| **Water Protection** | **None (Level 0):** Zero drip or condensation protection | Splashing water only (Level 4) | **Water jets (Level 5):** Resists driving spray from any angle |
| **Permitted Locations** | Dry, climate-controlled indoor rooms | Clean dry garages | Unheated garages, damp basements, coastal rooms, workshops & sheltered exterior walls |

### Honest Engineering Boundaries
- **IP65 is NOT submersible:** Do not install in standing floodwater (which requires IP67/IP68). Elevate floor/rack units on a concrete plinth or mount wall units above flood lines.
- **No direct afternoon sun:** Sealed IP65 cabinets rely on passive heat dissipation; direct solar radiation can raise internal cell temperatures `10°C – 15°C` above ambient. Always mount under an overhead canopy or shaded wall.
- **0°C Charging Limit:** Standard LiFePO4 cells cannot be charged below `0°C` without thermal protection/heating. Keep charging ambient within `0°C – 55°C`.

---

## 2. Five Field Mistakes That Void IP65 Protection

1. **Unsealed Knockouts or Uncapped Communication Ports:** Always use IP65/IP68 compression glands matched to cable OD and cap unused RS485/CAN ports.
2. **Top-Entry Conduits Without Drip Loops:** Route cables bottom-up whenever possible and form a **U-shaped drip loop** below the gland.
3. **Mounting in Unshaded Direct Sunlight:** Provide an overhead sun/rain canopy and maintain `10 – 15 cm` airflow clearance.
4. **Skipping Garage Vehicle Protection:** Install steel bollards/wheel stops in residential garages for floor-standing or low wall-mounted units.
5. **Mixing Indoor IP20 Breakers Outside the Enclosure:** Ensure any external DC isolator/breaker box matches the site's IP/NEMA rating.
