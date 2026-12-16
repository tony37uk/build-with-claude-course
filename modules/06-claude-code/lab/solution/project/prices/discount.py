"""Works out sale prices. All money is in pence, to avoid rounding errors."""


def sale_price(pence, percent_off):
    if not 0 <= percent_off <= 100:
        raise ValueError("percent_off must be from 0 to 100")
    return pence - round(pence * percent_off / 100)
