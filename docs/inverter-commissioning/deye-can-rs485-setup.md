# Deye CAN/RS485 commissioning

Summarized from the supplied Deye draft. Verify exact battery SKU, inverter model/revision, firmware, cable, and profile before use.

## DC current estimate

Planning formula: `DC current (A) = inverter AC load (W) ÷ 51.2V ÷ 0.92`. An 8,000W load is about 170A at those assumptions. Actual current depends on loaded voltage, efficiency, temperature, and transient load.

## CAN wiring

The source draft identifies standard low-voltage Deye BMS RJ45 CAN pins: Pin 4 = CAN-H; Pin 5 = CAN-L. Verify the exact hardware revision and battery port pinout. Use a tested straight-through cable (4-to-4, 5-to-5) only after checking both ends. A connector fitting does not prove safety. Do not use Meter, Modbus, or parallel ports.

Battery-side mapping: [VERIFY WITH FACTORY BMS MANUAL]. Exact inverter revision mapping/profile: [VERIFY WITH FACTORY BMS MANUAL]. Exact model/firmware protocol selection: [VERIFY WITH FACTORY BMS MANUAL].

## Six-step commissioning

1. Record battery model, inverter model/revision, firmware, and approved interface.
2. With isolated equipment, check polarity, voltage, terminals, cables, and DC protection.
3. Connect confirmed battery master BMS port to the labeled inverter BMS port.
4. Follow manuals for power-up. The supplied draft says battery BMS first, allow precharge, then DC breaker and inverter; confirm current manuals.
5. Select Lithium only with a confirmed model-specific profile. Do not substitute voltage-only mode where BMS communication is required. Setting: [VERIFY WITH FACTORY BMS MANUAL].
6. Confirm live SOC, voltage, temperature, alarms, current limits, and no F58. Keep charge/discharge limits within battery limits.

## Parallel banks

Source-listed maximums: 16 wall/rack units, 15 floor units, or 4 towers. Confirm inverter support. Follow approved topology and lead/busbar design. Master/slave sequence, DIP table, addressing, termination: [VERIFY WITH FACTORY BMS MANUAL].

## F58 troubleshooting

| Possible cause | Check |
|---|---|
| Wrong port or pin mapping | Verify port, both pinouts, polarity, and cable continuity. |
| Protocol/profile mismatch | Confirm profile for exact model and firmware. |
| Parallel address/master issue | Verify approved topology. DIP positions: [VERIFY WITH FACTORY BMS MANUAL]. |
| BMS current limit | Compare demand with continuous rating/live limit; reduce load or use approved bank design. |
| SOC drift | Verify live BMS communications and profile; voltage estimate is not BMS SOC. |
| Intermittent fault under load | Isolate and inspect terminals, leads, polarity, and pack voltage balance per manuals. |
| Cold-charge protection | Check temperature; source says standard LiFePO4 charging below 0°C is restricted due to lithium-plating risk. |

A protocol code called typical in the draft is not model/firmware approval: [VERIFY WITH FACTORY BMS MANUAL].

See the [15kWh 51.2V 300Ah floor-standing LiFePO4 battery](https://yimuenergy.com/yl300/) and [5-20kWh IP65 LiFePO4 solar batteries wholesale](https://yimuenergy.com/products/).
