"""Draw the power curve of a recording as an SVG image.

Usage:
    pip install pyyaml
    python tools/plot_recording.py recording.csv [more.csv ...]

The image is saved next to the CSV file, with the ending .svg. The first two
columns must be seconds since start and watts, the header names do not matter.
Title and total energy come from the .yaml files of the recording if they
exist. Otherwise the title is the file name and the energy is calculated.
"""

import csv
import sys
from html import escape
from pathlib import Path

import yaml

WIDTH, HEIGHT = 800, 380
LEFT, RIGHT, TOP, BOTTOM = 80, 24, 116, 56

# Time axis in minutes: longest recording, step between labels, long and short ticks
TIME_STEPS = [
    (20, 1, 1, 1),
    (250, 10, 5, 1),
    (750, 30, 10, 5),
    (1500, 120, 60, 10),
    (float("inf"), 1440, 720, 120),
]


def energy_kwh(curve):
    """Each value holds until the next row."""
    return sum(p * (t2 - t1) for (t1, p), (t2, _) in zip(curve, curve[1:])) / 3.6e6


def duration_text(seconds):
    minutes = round(seconds / 60)
    return f"{minutes // 60} h {minutes % 60:02d} min"


def program_label(cycle):
    temperature = cycle.get("temperature_c")
    return str(cycle["program"]) + (f", {temperature} °C" if temperature is not None else "")


def tick_step(maximum, steps):
    return next((s for s in steps if maximum / s <= 6), steps[-1])


def chart(curve, title, subtitle, energy):
    """Return an SVG image. The curve is a list of (seconds, watts)."""
    plot_w, plot_h = WIDTH - LEFT - RIGHT, HEIGHT - TOP - BOTTOM
    base = TOP + plot_h
    t_max = curve[-1][0]
    peak = max(p for _, p in curve)
    p_step = tick_step(peak, [10, 20, 50, 100, 200, 500, 1000, 2000])
    p_max = (int(peak // p_step) + 1) * p_step
    minutes = int(t_max / 60)
    label_step, long_step, short_step = next(s[1:] for s in TIME_STEPS if t_max / 60 <= s[0])

    def x(t):
        return LEFT + t / t_max * plot_w

    def y(p):
        return TOP + plot_h - max(p, 0) / p_max * plot_h

    # Keep the lowest and highest value per pixel, so that no peak gets lost.
    buckets = {}
    for t, p in curve:
        buckets.setdefault(int(x(t)), []).append((t, p))
    points = []
    for values in buckets.values():
        low = min(values, key=lambda v: v[1])
        high = max(values, key=lambda v: v[1])
        points += sorted({low, high})
    line = " ".join(f"{x(t):.1f},{y(p):.1f}" for t, p in points)

    title, subtitle = escape(title), escape(subtitle)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" font-family="system-ui, -apple-system, Segoe UI, '
        f'Helvetica, Arial, sans-serif" font-size="13" fill="#52514e">',
        f"<title>{title}, power in watts over time</title>",
        f'<rect width="{WIDTH}" height="{HEIGHT}" rx="8" fill="#ffffff"/>',
        f'<text x="{LEFT}" y="26" font-size="15" font-weight="600" fill="#0b0b0b">{title}</text>',
        f'<text x="{LEFT}" y="45">{subtitle}</text>',
    ]
    totals = [
        ("Total energy", f"{energy:.3f} kWh"),
        ("Maximum power", f"{peak:,.0f} W"),
        ("Total time", duration_text(t_max)),
    ]
    for i, (label, value) in enumerate(totals):
        out.append(f'<text x="{LEFT + i * 170}" y="70">{label}</text>')
        out.append(
            f'<text x="{LEFT + i * 170}" y="91" font-size="18" font-weight="600" '
            f'fill="#0b0b0b">{value}</text>'
        )
    for p in range(0, p_max + 1, p_step):
        color = "#a5a49f" if p == 0 else "#e6e5e1"
        out.append(f'<path d="M{LEFT} {y(p):.1f}H{WIDTH - RIGHT}" stroke="{color}"/>')
        out.append(f'<text x="{LEFT - 8}" y="{y(p) + 4.5:.1f}" text-anchor="end">{p:,}</text>')
    short = "".join(
        f"M{x(m * 60):.1f} {base}v4" for m in range(0, minutes + 1, short_step) if m % long_step
    )
    long = "".join(f"M{x(m * 60):.1f} {base}v8" for m in range(0, minutes + 1, long_step))
    if short:
        out.append(f'<path d="{short}" stroke="#a5a49f" stroke-width="0.75"/>')
    out.append(f'<path d="{long}" stroke="#52514e" stroke-width="1.5"/>')
    for m in range(0, minutes + 1, label_step):
        out.append(f'<text x="{x(m * 60):.1f}" y="{base + 23}" text-anchor="middle">{m}</text>')
    out += [
        f'<text x="{LEFT + plot_w / 2:.1f}" y="{base + 45}" text-anchor="middle">Time in min</text>',
        f'<text transform="translate(22 {TOP + plot_h / 2:.1f}) rotate(-90)" '
        f'text-anchor="middle">Power in W</text>',
        f'<polygon points="{LEFT},{base} {line} {WIDTH - RIGHT},{base}" fill="#0E6B62" fill-opacity="0.12"/>',
        f'<polyline points="{line}" fill="none" stroke="#0E6B62" stroke-width="1.5" stroke-linejoin="round"/>',
        "</svg>",
    ]
    return "\n".join(out) + "\n"


def recording_chart(curve, device, cycle):
    """Draw a recording with the metadata from device.yaml and its own .yaml file."""
    energy = cycle.get("energy_kwh")
    return chart(
        curve,
        f"{device['manufacturer']} {device['model']}: {program_label(cycle)}",
        device["type"].replace("_", " ").capitalize(),
        energy_kwh(curve) if energy is None else energy,
    )


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file))[1:]
    curve = [(float(row[0]), float(row[1])) for row in rows if row]
    if len(curve) < 2:
        raise ValueError("needs at least two values")
    if any(b[0] < a[0] for a, b in zip(curve, curve[1:])):
        raise ValueError("time must not go backwards")
    if curve[0][0] < 0 or curve[-1][0] <= 0:
        raise ValueError("first column must be seconds since start")
    return curve


def main(files):
    if not files:
        print(__doc__)
        return 1
    failed = False
    for path in map(Path, files):
        try:
            if path.suffix.lower() != ".csv":
                raise ValueError("not a .csv file")
            curve = read_csv(path)
            device_file, cycle_file = path.parent / "device.yaml", path.with_suffix(".yaml")
            if device_file.exists() and cycle_file.exists():
                device = yaml.safe_load(device_file.read_text(encoding="utf-8"))
                cycle = yaml.safe_load(cycle_file.read_text(encoding="utf-8"))
                svg = recording_chart(curve, device, cycle)
            else:
                svg = chart(curve, path.stem, "Power curve", energy_kwh(curve))
        except (OSError, ValueError, IndexError, KeyError, yaml.YAMLError) as error:
            print(f"error: {path}: {error}")
            failed = True
            continue
        path.with_suffix(".svg").write_text(svg, encoding="utf-8")
        print(path.with_suffix(".svg"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
