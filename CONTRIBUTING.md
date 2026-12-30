# Contributing

Open an issue with the form "Submit a recording" and attach your CSV file. A
maintainer adds it to the repository. Pull requests using the
[templates](templates) are welcome too.

By contributing, you confirm that you measured the data yourself and agree to
publish it under [CC BY 4.0](LICENSE-DATA).

**Good recordings**

- One complete cycle, from just before the start until the appliance is idle
- Active power in watts, ideally every 1 to 10 seconds or on every change
- Raw values, and no other device on the same meter
- Measured by yourself

**Program names:** Enter the name as printed on the appliance and do not
translate it. If you can, also pick the closest
[program category](data/README.md#program-names).

**Privacy:** Issues and attached files are public. Timestamps show when the
appliance was running, so replace them with seconds since start if you do not
want to share that. Files in `data/` never contain exact dates, clock times or
serial numbers. The optional `recorded_year` holds only the year, so that
recordings can show how consumption changes as an appliance ages.

**Safety:** Only use a meter that is rated for the appliance's continuous load.
Never open or modify fixed wiring, e.g. for ovens and hobs. Leave that to a
qualified electrician.
