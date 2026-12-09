# Solar Assistant and Home Assistant monitoring

Generic workflow for RS485/USB or inverter telemetry. Supplied sources identify CAN/RS485 but not software profiles, register maps, baud rates, or adapter pinouts.

Potential paths include BMS RS485 to a compatible isolated serial/USB adapter, inverter telemetry pass-through, or an approved gateway. Supported path for exact model/software: [VERIFY WITH FACTORY BMS MANUAL]. Do not wire adapters based only on connector shape.

1. Record battery/BMS, inverter/firmware, software, and adapter models.
2. Obtain approved interface, pinout, protocol, baud rate, and data map: [VERIFY WITH FACTORY BMS MANUAL].
3. Isolate as required; confirm polarity, shielding, grounding, and termination.
4. Configure only documented profiles and serial settings: [VERIFY WITH FACTORY BMS MANUAL].
5. Begin read-only; compare SOC, pack voltage, temperature, alarms, and current limits with device displays.
6. Label data source and timestamp; distinguish BMS readings from inverter values or estimates.

| Symptom | Check |
|---|---|
| No data | Port, driver, continuity, power, approved interface |
| Garbled readings | Baud/protocol/serial format, cable, shielding, termination |
| SOC/current mismatch | Source, timestamp, units, estimated vs reported values |
| Register labels mismatch | Stop guessing; request current map: [VERIFY WITH FACTORY BMS MANUAL] |
| Data stops when inverter connects | Confirm simultaneous monitoring/pass-through support |

Exact registers, scaling, signedness, alarms, polling interval, baud rate, and adapter wiring: [VERIFY WITH FACTORY BMS MANUAL].
