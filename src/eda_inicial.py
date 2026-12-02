"""Exploración inicial reproducible; no modifica los archivos originales."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DENUE = ROOT / 'data/raw/denue_29_csv/conjunto_de_datos/denue_inegi_29_.csv'
ITER = ROOT / 'data/raw/iter_29_cpv2020_csv/iter_29_cpv2020/conjunto_de_datos/conjunto_de_datos_iter_29CSV20.csv'

def read(path, encoding):
    with path.open(encoding=encoding, newline='') as file:
        return list(csv.DictReader(file))

def main():
    denue = read(DENUE, 'cp1252')
    census = read(ITER, 'utf-8-sig')
    pharmacies = [row for row in denue if row['CODIGO_ACT'] in {'464111', '464112'}]
    localities = [row for row in census if row['MUN'] != '000' and row['LOC'] not in {'0000', '9998', '9999'}]
    keys = Counter((r['ENTIDAD'], r['MUN'], r['LOC']) for r in localities)
    ids = Counter(r['ID'] for r in pharmacies)
    missing = Counter(field for row in pharmacies for field in ('ID', 'CVE_ENT', 'CVE_MUN', 'CVE_LOC', 'LATITUD', 'LONGITUD') if not row[field].strip())
    unmatched = Counter((r['CVE_MUN'], r['CVE_LOC'], r['LOCALIDAD'].strip()) for r in pharmacies if (r['CVE_ENT'], r['CVE_MUN'], r['CVE_LOC']) not in keys)
    print(f'DENUE: {len(denue):,} registros; farmacias: {len(pharmacies):,}')
    print('Farmacias por código:', dict(Counter(r['CODIGO_ACT'] for r in pharmacies)))
    print('IDs de farmacias duplicados:', sum(n - 1 for n in ids.values() if n > 1))
    print('Campos esenciales vacíos:', dict(missing) or 'ninguno')
    print(f'ITER: {len(census):,} filas; localidades individuales: {len(localities):,}')
    print('Claves de localidad duplicadas:', sum(n - 1 for n in keys.values() if n > 1))
    print('Población no numérica en localidades:', sum(not r['POBTOT'].strip().isdigit() for r in localities))
    print('Farmacias sin correspondencia con localidad ITER:', sum(unmatched.values()))
    for key, count in unmatched.items():
        print('  ', key, count)

if __name__ == '__main__':
    main()
