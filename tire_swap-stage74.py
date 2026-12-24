# === Stage 74: Тесты импорта и экспорта ===
# Project: TireSwap
import csv
import json
from io import StringIO


def export_json(record):
    buffer = StringIO()
    json.dump(record, buffer)
    return buffer.getvalue()


def export_csv(exporter, record):
    buffer = StringIO()
    writer = csv.writer(buffer)
    writer.writerow(exporter(record))
    return buffer.getvalue()


def import_json(importer):
    return importer()


def import_csv(importer, buffer):
    reader = csv.reader(StringIO(buffer))
    return importer(list(reader))
