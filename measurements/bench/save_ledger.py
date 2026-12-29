"""Print closed minutes from local Open1602 autosaves, one CSV row per city and ware.

python -I measurements/bench/save_ledger.py DIRECTORY
Use copies from one uninterrupted timeline, at most 60 game minutes apart.
Times are the ends of minutes. Match island and city index to state --summary.
"""

import csv
import pathlib
import struct
import sys
import zlib


def minutes(path):
    raw = path.read_bytes()
    magic, version, flags, size, crc, stored = struct.unpack_from("<8sHH4xQII", raw)
    if (magic, version, flags) != (b"OPEN1602", 1, 1) or stored != len(raw) - 32:
        raise ValueError(f"{path}: expected a compressed v1 save")
    data = zlib.decompress(raw[32:])
    if len(data) != size or zlib.crc32(data) != crc:
        raise ValueError(f"{path}: damaged save")
    pos = 0
    while pos < len(data):
        tag, version, length = struct.unpack_from("<4sH2xI", data, pos)
        pos += 12
        if tag == b"META":
            end = struct.unpack_from("<Q", data, pos + 8)[0] // 60000
        if tag == b"GLDG":
            break
        pos += length
    else:
        raise ValueError(f"{path}: no ledger")
    if version not in (1, 2):
        raise ValueError(f"{path}: unknown ledger version")
    # save/cities.cpp stores two running totals, 60 minutes and 48 quarters per ware.
    stop = pos + length
    flows = 16 if version == 1 else 17
    sample = struct.Struct(f"<{flows}HI")
    cities, = struct.unpack_from("<I", data, pos)
    pos += 4
    for _ in range(cities):
        island, city, closed, count = struct.unpack_from("<HBII", data, pos)
        pos += 11
        for _ in range(count):
            ware = data[pos]
            pos += 2 + 8 * flows
            for age in range(1, min(60, closed) + 1):
                row = sample.unpack_from(data, pos + (closed - age) % 60 * sample.size)
                yield (end - age + 1, island, city, ware), (
                    row[-1] / 32, row[0] / 32, row[16] / 32 if flows == 17 else 0,
                    row[4] / 32, row[1] / 32, row[8] / 32, row[2] / 32, row[9] / 32,
                    row[13], row[12], row[15], row[14])
            pos += 108 * sample.size
        history = data[pos]
        pos += 1
        if history:
            pos += 4 + 108 * 13 * 4 + 13 * 8
    assert pos == stop, path


if __name__ == "__main__":
    rows = {}
    for path in sorted(pathlib.Path(sys.argv[1]).glob("*.o1602")):
        for key, values in minutes(path):
            if rows.setdefault(key, values) != values:
                raise ValueError(f"{path}: conflicting histories at {key}")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("end island city ware stock made withheld residents bought sold in out paid earned trader_paid trader_earned".split())
    for key in sorted(rows):
        writer.writerow((*key, *rows[key]))
