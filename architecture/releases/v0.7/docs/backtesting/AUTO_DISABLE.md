# Automatic Strategy Disable

Сигналы деградации:

- rolling ROI;
- rolling CLV;
- drawdown;
- calibration;
- drift;
- data-quality incidents.

States:

- ACTIVE_PAPER;
- WARNING;
- PAUSED_AUTO;
- REVIEW;
- RETIRED.

Используется hysteresis: pause и resume thresholds различаются.
