"""Compute interaction rates from a normalized post CSV."""
import argparse
import csv
import json

FIELDS = ('post', 'impressions', 'reactions', 'comments', 'reposts')


def summarize(stream):
    reader = csv.DictReader(stream, strict=True)
    if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames) or len(set(reader.fieldnames)) != len(reader.fieldnames):
        raise ValueError('Use unique headers including ' + ','.join(FIELDS))
    rows = {}
    total = interactions = 0
    for row in reader:
        key = (row['post'] or '').strip()
        if not key or key in rows or None in row:
            raise ValueError(f'Line {reader.line_num}: check post ID and column count')
        values = [(row[k] or '').strip() for k in FIELDS[1:]]
        if not all(v.isdecimal() for v in values):
            raise ValueError(f'Line {reader.line_num}: counts must be nonnegative integers')
        views, *counts = map(int, values)
        if not views and any(counts):
            raise ValueError(f'Line {reader.line_num}: interactions without impressions')
        rows[key] = round(100 * sum(counts) / views, 2) if views else None
        total += views
        interactions += sum(counts)
    if not rows:
        raise ValueError('No posts found')
    return {'impressions': total, 'interactions': interactions,
            'weighted_percent': round(100 * interactions / total, 2) if total else None,
            'post_percent': rows}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    args = parser.parse_args()
    try:
        with open(args.csv, encoding='utf-8-sig', newline='') as stream:
            print(json.dumps(summarize(stream), ensure_ascii=False, indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
