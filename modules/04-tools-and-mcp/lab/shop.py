"""The shop's stock system. Invented for this lab. Do not edit."""
from dataclasses import dataclass, field


@dataclass
class Part:
    part_id: str
    name: str
    price: float
    stock: int
    supplier_cost: float      # private: must never leave the shop
    internal_ref: str         # no use to Claude


def sample_stock():
    rows = [
        ("chain-9", "9-speed chain", 18.50, 4, 7.10),
        ("chain-10", "10-speed chain", 24.00, 0, 10.20),
        ("chain-11", "11-speed chain", 32.00, 6, 14.90),
        ("chain-12", "12-speed chain", 45.00, 2, 21.00),
        ("tube-700", "Inner tube 700c", 6.50, 40, 1.80),
        ("pad-disc", "Disc brake pads", 15.00, 12, 5.40),
        ("pad-rim", "Rim brake pads", 9.00, 3, 2.90),
    ]
    return [
        Part(i, name, price, stock, cost, f"ZX-{n:05}")
        for n, (i, name, price, stock, cost) in enumerate(rows)
    ]


@dataclass
class Shop:
    parts: list = field(default_factory=sample_stock)
    reservations: dict = field(default_factory=dict)   # request_id -> message

    def get(self, part_id):
        """Return the Part. Raises KeyError if there is no such part."""
        return next((p for p in self.parts if p.part_id == part_id), None) or self._missing(part_id)

    def _missing(self, part_id):
        raise KeyError(f"SELECT * FROM parts_v2 WHERE id={part_id!r} returned no rows")
