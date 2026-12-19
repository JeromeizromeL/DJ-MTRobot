# DJ-MTRobot

## Spherical robot budget checker

![The 97 g design is under 100 g. Estimated runtime is 99.03 minutes against a 120-minute goal.](docs/overview.svg)

Run the checker with Python 3.10 or newer from the repository root.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python bom.py
python bom.py --battery 1200 26
python -m unittest -v
```

`--battery MAH GRAMS` replaces the capacity and mass of BAT-01 for one run.
To model other changes, edit a copy and use `--workbook path/to/copy.xlsx`.
Add `--check` to exit with status 1 if either target fails. A completed report
otherwise exits with 0. Invalid inputs exit with 2.

### What the numbers mean

The checker reads the first sheet of the [parts workbook](docs/Multi-Terrain%20Spherical%20Robot%20-%20Master%20BOM%20%26%20Component%20Catalog.xlsx).
It multiplies quantity (E) by unit mass (F) and average current (I) in rows
5–15. Runtime in minutes equals capacity in mAh (C23) × 0.85 × 60 divided
by total current in mA. This assumes constant draw and 85% usable capacity.
Bench measurements are needed to verify the estimates.

| Battery | Total mass | Average current | Estimated runtime |
| --- | ---: | ---: | ---: |
| Selected 1,000 mAh, 21.6 g | 97.00 g | 515 mA | 99.03 min |
| Catalog alternative 1,200 mAh, 26 g | 101.40 g | 515 mA | 118.83 min |

The sheet title sets a strict **under 100 g** target, though row 20 allows
exactly 100 g. The checker uses the stricter limit. The selected parts leave
3 g to the limit, while M16 suggests about 9 g. D25 marks the 120-minute
goal as met, but the parts draw 90 mA more than the 425 mA budget for two
hours on the selected battery. The checker recalculates from inputs and
leaves the workbook unchanged.

### Which design this covers

The spreadsheet models a small four-motor robot with a single-cell battery.
[The X-Sphere proposal](docs/proposal_X_sphere.pdf) describes a separate
915 g wet design including a 100 g payload, a 4S 1,300 mAh pack and a
31–60 minute mixed-duty profile. The [challenge](docs/robotics_challenge.pdf)
sets a system mass limit below 1 kg. [Clarification 3](docs/questions.pdf)
excludes the payload from that limit. This checker evaluates only the
spreadsheet design.

### Design review

See the [X-Sphere review](docs/design-review.md) for the budget discrepancy,
week 6 test criteria and measurements to include in each lab report.
