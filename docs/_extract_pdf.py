import pymupdf, os, sys

p = r'docs\Laporan Project Akhir Perancangan Sistem Informasi.pdf'
d = pymupdf.open(p)
out = r'docs\_contoh_laporan.txt'
with open(out, 'w', encoding='utf-8') as f:
    for i, page in enumerate(d):
        f.write(f'\n\n===== PAGE {i+1} =====\n\n')
        f.write(page.get_text())
print('written', out, os.path.getsize(out))
print('metadata', d.metadata)
print('pages', d.page_count)

p2 = r'docs\tugas 4.pdf'
d2 = pymupdf.open(p2)
print('\n\n#### TUGAS 4 #### pages', d2.page_count)
for i in range(min(10, d2.page_count)):
    print(f'\n== PAGE {i+1} ==\n', d2[i].get_text())
