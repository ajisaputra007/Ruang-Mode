import pymupdf

d = pymupdf.open(r'docs\Laporan Project Akhir Perancangan Sistem Informasi.pdf')
for pn in [9, 10, 14, 44, 58, 74, 106, 118]:
    p = d[pn]
    print('--- page', pn + 1, p.rect)
    for b in p.get_text('dict')['blocks'][:10]:
        if b['type'] == 0:
            for l in b['lines'][:2]:
                print([(round(s['origin'][0], 1), round(s['origin'][1], 1), round(s['size'], 1), s['font'], s['text'][:45]) for s in l['spans']])

# Paragraph line spacing on page 10
p = d[9]
ys = []
for b in p.get_text('dict')['blocks']:
    if b['type'] == 0:
        for l in b['lines']:
            ys.append(round(l['bbox'][1], 1))
print('line tops page 10:', ys)
