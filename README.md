<img src="assets/logo.svg" alt="Open Appliance Profiles logo" width="120">

# Open Appliance Profiles

**How much power does a washing machine draw, and when?** This is an open
dataset of real load profiles: power curves of washing machines, dishwashers,
dryers and other household appliances, measured with smart plugs, one CSV file
per cycle.

![Power curve of a washing machine cycle](assets/example.svg)

**[Browse all recordings](data/README.md)**

## Why?

Energy labels are based on standard tests, often of a single eco program, and
do not show *when* the energy is used.
Real power curves help to:

- see what appliances really use at home, including programs the energy label
  does not cover
- match appliance cycles to solar production, e.g. balcony PV
- simulate household loads and battery storage
- develop appliance detection (NILM) and home automation
- spot unusual behavior, e.g. a failing heating element, by comparing your
  appliance with others of the same model

**Why not just measure at home?** For your own appliance, you should. Shared
curves add what a single household cannot: a reference when you have no
earlier measurement of your own, a look at appliances before you buy them, and
enough variety to develop methods that work beyond one home.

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
