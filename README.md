<img src="assets/logo.svg" alt="Open Appliance Profiles logo" width="120">

# Open Appliance Profiles

Open, community-contributed power consumption profiles of household
appliances, recorded cycle by cycle.

> **Status:** early draft (format v0.1). The data format may still change.

## Why?

Energy labels tell you how much energy a cycle uses, but not *when*.
Real power curves help to:

- match appliance cycles to solar production, e.g. balcony PV
- simulate household loads and battery storage
- develop appliance detection (NILM) and home automation

## Structure

```text
data/<type>/<manufacturer>/<model>/
  device.yaml         # the appliance
  <program>_001.csv   # power curve of one cycle
  <program>_001.yaml  # metadata of that cycle
```

Example: `data/washing_machine/example-brand/wm-1234/eco-40-60_001.csv`

Manufacturer, model and program are written in lowercase Latin letters and
digits. Umlauts, accents and other scripts are transliterated (`ä` becomes
`ae`, `é` becomes `e`), everything else becomes `-`.

## CSV format

```csv
t_s,p_w
0,1.2
10,85.4
20,2043.7
```

- `t_s`: seconds since start of the recording, first value is 0
- `p_w`: active power in watts
- One header row, comma as separator, point as decimal separator, UTF-8
- Raw values, no resampling. Time steps may be irregular; each value holds
  until the next row.

## Metadata

The templates list all fields: [device.yaml](templates/device.yaml) and
[cycle.yaml](templates/cycle.yaml). Only a few are required. Unknown values
stay empty.

### Program names

`program` is the name as printed on the appliance, in the original language.
The optional `program_category` makes programs comparable across languages:

| Appliance | Categories |
|---|---|
| Washing machine, dryer | `eco`, `cotton`, `easy_care`, `mixed`, `delicates`, `wool`, `quick`, `other` |
| Dishwasher | `eco`, `auto`, `intensive`, `normal`, `quick`, `glass`, `other` |

Categories only help with searching. Programs in the same category can differ
a lot between manufacturers.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Data and metadata: [CC BY 4.0](LICENSE-DATA). Please credit "Open Appliance
Profiles contributors" with a link to this repository.
