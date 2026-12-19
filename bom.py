"""Estimate mass and runtime from the spherical robot workbook's raw inputs."""

import argparse
import math
from dataclasses import dataclass
from pathlib import Path
from zipfile import BadZipFile

from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException

WORKBOOK = Path(__file__).parent / "docs/Multi-Terrain Spherical Robot - Master BOM & Component Catalog.xlsx"
SHEET = "Spherical Robot BOM (<100g)"
MASS_LIMIT = 100
TARGET_MINUTES = 120
USABLE = 0.85


@dataclass(frozen=True)
class Budget:
    grams: float
    milliamps: float
    capacity_mah: float

    @property
    def minutes(self):
        return self.capacity_mah * USABLE * 60 / self.milliamps

    @property
    def passed(self):
        return self.grams < MASS_LIMIT and self.minutes >= TARGET_MINUTES

    def report(self):
        return (
            f"Mass       {self.grams:.2f} g   (limit < {MASS_LIMIT} g, margin {MASS_LIMIT - self.grams:+.2f} g)\n"
            f"Draw       {self.milliamps:g} mA average\n"
            f"Battery    {self.capacity_mah:g} mAh at {USABLE:.0%} usable capacity\n"
            f"Runtime    {self.minutes:.2f} min   (target >= {TARGET_MINUTES} min, "
            f"margin {self.minutes - TARGET_MINUTES:+.2f} min)\n"
            f"Overall    {'PASS' if self.passed else 'FAIL'}"
        )


def number(value, label, *, allow_zero=False):
    if type(value) not in (float, int) or not math.isfinite(value) or value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{label} must be a finite {'nonnegative' if allow_zero else 'positive'} number")
    return value


def estimate(path=WORKBOOK, *, battery=None):
    """Recalculate from quantities and unit values, ignoring formatted formula caches."""
    book = load_workbook(path)
    try:
        sheet = book[SHEET]
        parts = list(sheet.iter_rows(min_row=5, max_row=15, max_col=9, values_only=True))
        if sheet["A16"].value != "TOTAL" or sheet["B23"].value != "Selected Battery Capacity":
            raise ValueError("Expected TOTAL in A16 and Selected Battery Capacity in B23")
        capacity = number(sheet["C23"].value, "C23")
    finally:
        book.close()

    if sum(row[0] == "BAT-01" for row in parts) != 1:
        raise ValueError("Expected one BAT-01 row")

    masses, currents = [], []
    for index, row in enumerate(parts, start=5):
        qty = number(row[4], f"E{index}")
        if not float(qty).is_integer():
            raise ValueError(f"E{index} must be a whole quantity")
        mass = number(row[5], f"F{index}")
        current = number(row[8], f"I{index}", allow_zero=True)
        if row[0] == "BAT-01" and qty != 1:
            raise ValueError("The runtime model requires one battery")
        if row[0] == "BAT-01" and battery is not None:
            capacity = number(battery[0], "Replacement capacity")
            mass = number(battery[1], "Replacement mass")
        masses.append(qty * mass)
        currents.append(qty * current)
    return Budget(math.fsum(masses), number(math.fsum(currents), "Total current"), capacity)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, default=WORKBOOK, help="copy with the same sheet layout")
    parser.add_argument("--battery", nargs=2, type=float, metavar=("MAH", "GRAMS"),
                        help="model a replacement battery, holding average draw constant")
    parser.add_argument("--check", action="store_true", help="exit 1 if either target is missed")
    args = parser.parse_args()
    try:
        budget = estimate(args.workbook, battery=args.battery)
    except (OSError, ValueError, KeyError, BadZipFile, InvalidFileException) as error:
        parser.error(str(error))
    print(budget.report())
    return 1 if args.check and not budget.passed else 0


if __name__ == "__main__":
    raise SystemExit(main())
