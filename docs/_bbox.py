import pymupdf
d = pymupdf.open(r'docs\Laporan Project Akhir Perancangan Sistem Informasi.pdf')
for pn in [10, 45, 75]:
    p = d[pn]
    xs0=[]; xs1=[]
    for b in p.get_text('dict')['blocks']:
        if b['type']==0:
            for l in b['lines']:
                xs0.append(l['bbox'][0]); xs1.append(l['bbox'][2])
    print(pn+1, 'min x0', round(min(xs0),1), 'max x1', round(max(xs1),1))
