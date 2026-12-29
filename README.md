# Open Appliance Profiles

Open, community-contributed power consumption profiles of household
appliances, recorded cycle by cycle.

> **Status:** early draft. The data format may still change.

## Why?

Energy labels tell you how much energy a cycle uses, but not *when*.
Real power curves help to:

- match appliance cycles to solar production, e.g. balcony PV
- simulate household loads and battery storage
- develop appliance detection (NILM) and home automation

## What is in a profile?

- **Power curve:** CSV with seconds since start and active power in watts
- **Metadata:** appliance type, manufacturer, model, program and meter

Profiles contain raw measurements without resampling. They must not
contain absolute timestamps, serial numbers or other personal data.

## Contributing

Contribution guidelines will follow once the data format is stable.

## Safety

Only measure with equipment rated for the appliance's continuous load.
Never open or modify fixed wiring. Leave that to a qualified electrician.

## License

Planned: data under CC BY 4.0, code under MIT.
