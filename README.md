<img src="assets/logo.svg" alt="Open Appliance Profiles logo" width="120">

# Open Appliance Profiles

**How much power does a washing machine draw, and when?** This is an open
dataset of real load profiles: power curves of washing machines, dishwashers,
dryers and other household appliances, measured with smart plugs, one CSV file
per cycle.

![Power curve of a washing machine cycle](assets/example.svg)

**[Browse all recordings](data/README.md)**

## Why?

Energy labels tell you how much energy a cycle uses, but not *when*.
Real power curves help to:

- match appliance cycles to solar production, e.g. balcony PV
- simulate household loads and battery storage
- develop appliance detection (NILM) and home automation

## Add your appliance

Got a smart plug that measures power? Record one cycle and
[submit it with this form](https://github.com/open-appliance-profiles/open-appliance-profiles/issues/new?template=recording.yml).
You do not need to know Git. [CONTRIBUTING.md](CONTRIBUTING.md) explains what
makes a good recording.

## Use the data

Each curve is a plain CSV file with seconds since start and watts. Details are
in the [format description](data/README.md#format), which is still an early
draft (v0.1).

## License

Data and metadata: [CC BY 4.0](LICENSE-DATA). Please credit "Open Appliance
Profiles contributors" with a link to this repository. Code in `tools/`:
[MIT](tools/LICENSE).
