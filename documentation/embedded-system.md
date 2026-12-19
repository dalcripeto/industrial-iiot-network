# Embedded system

Packet Tracer Python MCU uses GPIO and IoEClient. Pins 0 temperature, 1 humidity, 2 alarm, 3 LCD, 4 door command, 5 smoke, 6 reset, 7–9 RGB. Temperature conversion ADC*200/1023−100; humidity and smoke ADC*100/1023. Smoke is a normalized index, not calibrated concentration.

| State | RGB | Alarm |
|---|---|---|
|NORMAL|Green|Off|
|WARNING|Yellow|Off|
|FIRE ALARM|Red|On|
|RECOVERY|Blue|On|

Experimental thresholds: temperature warning/alarm/safe 40/50/35 °C; smoke 10/50/5. Either alarm threshold latches the alarm. Both readings must be below safe thresholds and a rising reset edge must occur to clear it. Nominal sampling 50 ms, LCD 1 s, telemetry 5 s plus state changes. Timing is loop-based, not guaranteed real time.

Telemetry: temperature, humidity, smoke index, system state, alarm and emergency door command (not position feedback). Edge server rules control networked actuators. Alarm state is volatile; no explicit sensor fault diagnostics or persistence. Educational simulation only.
