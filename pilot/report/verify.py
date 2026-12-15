from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import io, csv
root = Path(__file__).resolve().parent
m = [int(row[1]) for row in list(csv.reader((root/'input/monthly-orders.csv').open()))[1:]]
assert len(m) == 12 and m[-3:] == [100,120,140]
quarterly = [sum(m[i:i+3]) for i in range(0,12,3)]
checks = list(csv.reader((root/'acceptance/expected.csv').open()))[1:]
assert quarterly == [int(n) for n in checks[0][1:5]]
for step, row in zip(('before','after'), checks):
    expected = [int(n) for n in row[1:5]]
    with ZipFile(root/f'exports/2026-orders-{step}.pptx') as ppt:
        assert len([p for p in ppt.namelist() if p.startswith('ppt/slides/slide') and p.endswith('.xml')]) == 5
        first = ET.fromstring(ppt.read('ppt/slides/slide1.xml'))
        assert f'{sum(expected):,} 单' in ''.join(first.itertext())
        chart = ET.fromstring(ppt.read(next(p for p in ppt.namelist() if p.startswith('ppt/charts/chart') and p.endswith('.xml'))))
        cached = [int(v.text) for v in chart.findall('.//{*}val/{*}numRef/{*}numCache/{*}pt/{*}v')]
        assert cached == expected and sum(cached) == int(row[5])
        xlsx = next(p for p in ppt.namelist() if p.startswith('ppt/embeddings/') and p.endswith('.xlsx'))
        with ZipFile(io.BytesIO(ppt.read(xlsx))) as wb:
            sheet = ET.fromstring(wb.read('xl/worksheets/sheet1.xml'))
            data = [int(c.find('{*}v').text) for c in sheet.findall('.//{*}c') if c.get('r') in ('B2','B3','B4','B5')]
            assert data == expected
    print(step, cached, 'sum', sum(expected), 'OK')
