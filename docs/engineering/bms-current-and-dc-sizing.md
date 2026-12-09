# BMS current limits and DC sizing

Use exact battery/inverter manuals for design and operating limits.

## Continuous current

Approximate nominal DC power = 51.2V × current; it is not inverter AC output.

| Current | Source-listed models | Approx. nominal DC power | Boundary |
|---:|---|---:|---|
| 100A | YB100, YJ100 | 5.12kW | A single 100A BMS is not suitable for 8kW AC full load. |
| 150A | YB200 standard, YJ200 | 7.68kW | Confirm YB200 optional 200A configuration. |
| 200A | YB200 optional; YL/YD | 10.24kW | Does not guarantee 10kW AC; losses, voltage, surge and inverter limits apply. |

Use `I_DC = P_AC ÷ η ÷ V_loaded`. Source example at 48.0V and 92% efficiency: 100A ≈4.4kW AC, 150A ≈6.6kW, 200A ≈8.8kW before reserve; 8kW requires about 181A. These are calculations, not product guarantees.

## Conductors and protection

Source-listed cable references are not universal approvals:

| Current | Cable reference |
|---:|---|
| 100A | 4 AWG (~21.2mm²) |
| 150A | 1/0 AWG (~53.5mm²) |
| 200A | 2/0 AWG (~67.4mm²) |

Select by required installed ampacity, local code, material/insulation, ambient temperature, bundling derating, terminals, run length, voltage drop, and manuals. DC protection must suit maximum charge voltage, current, fault current, and interrupt capacity. 125% applies only where required by the applicable code/design. The source notes 16S may charge to 58.4V; a 58V-only device is insufficient for that stated maximum. A 60V+ marking alone does not establish suitability.

## Environmental limits

- IP65 is described as dust-tight and resistant to water jets; it does not allow submersion.
- IP65 does not mean freeze tolerant. Source says standard LiFePO4 charging below 0°C is restricted due to lithium-plating risk.
- Source usable energy is at 90% DoD; allow for conversion losses, aging, temperature, and load.
- Parallel limits by format: wall/rack up to 16, floor up to 15, tower up to 4. Confirm topology, balancing, current sharing, leads, busbars, and protection with the manufacturer.
