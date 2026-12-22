import asyncio, os
from playwright.async_api import async_playwright
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sym')
F = 'font-family="Liberation Sans, Arial, sans-serif"'
AH = '<defs><marker id="f" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#000"/></marker><marker id="o" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#000" stroke-width="1.3"/></marker><marker id="d" viewBox="0 0 20 10" refX="0" refY="5" markerWidth="18" markerHeight="9" orient="auto"><path d="M0,5 L10,0 L20,5 L10,10 z" fill="#000"/></marker></defs>'
W, H = 160, 70
S = {
 # activity
 'a_initial': '<circle cx="80" cy="35" r="13" fill="#000"/>',
 'a_final': '<circle cx="80" cy="35" r="15" fill="#fff" stroke="#000" stroke-width="1.5"/><circle cx="80" cy="35" r="10" fill="#000"/>',
 'a_action': f'<rect x="25" y="15" width="110" height="40" rx="10" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="40" {F} font-size="14" text-anchor="middle">Aksi</text>',
 'a_flow': '<line x1="25" y1="35" x2="135" y2="35" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/>',
 'a_decision': f'<line x1="10" y1="35" x2="62" y2="35" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><path d="M80,17 L98,35 L80,53 L62,35 z" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="98" y1="35" x2="150" y2="35" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><text x="106" y="28" {F} font-size="12">[ya]</text>',
 'a_fork': '<line x1="80" y1="5" x2="80" y2="28" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><rect x="30" y="30" width="100" height="6" fill="#000"/><line x1="45" y1="36" x2="45" y2="64" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><line x1="115" y1="36" x2="115" y2="64" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/>',
 'a_lane': f'<rect x="20" y="5" width="120" height="60" fill="#fff" stroke="none"/><line x1="20" y1="5" x2="20" y2="65" stroke="#000" stroke-width="1.5"/><line x1="80" y1="5" x2="80" y2="65" stroke="#000" stroke-width="1.5"/><line x1="140" y1="5" x2="140" y2="65" stroke="#000" stroke-width="1.5"/><text x="50" y="22" {F} font-size="12" font-weight="bold" text-anchor="middle">Aktor</text><text x="110" y="22" {F} font-size="12" font-weight="bold" text-anchor="middle">Sistem</text>',
 'a_connector': f'<line x1="20" y1="35" x2="60" y2="35" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><circle cx="76" cy="35" r="14" fill="#f1f1f1" stroke="#000" stroke-width="1.2"/><text x="76" y="40" {F} font-size="14" text-anchor="middle">A</text>',
 # class
 'c_class': f'<rect x="30" y="3" width="100" height="64" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="18" {F} font-size="12" font-weight="bold" text-anchor="middle">NamaKelas</text><line x1="30" y1="23" x2="130" y2="23" stroke="#000" stroke-width="1.2"/><text x="36" y="38" {F} font-size="11">+ atribut : tipe</text><line x1="30" y1="44" x2="130" y2="44" stroke="#000" stroke-width="1.2"/><text x="36" y="59" {F} font-size="11">+ operasi() : tipe</text>',
 'c_enum': f'<rect x="30" y="3" width="100" height="64" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="16" {F} font-size="10" text-anchor="middle">«enumeration»</text><text x="80" y="29" {F} font-size="12" font-weight="bold" text-anchor="middle">NamaEnum</text><line x1="30" y1="34" x2="130" y2="34" stroke="#000" stroke-width="1.2"/><text x="36" y="49" {F} font-size="11">NILAI_A</text><text x="36" y="62" {F} font-size="11">NILAI_B</text>',
 'c_assoc': f'<line x1="15" y1="38" x2="145" y2="38" stroke="#000" stroke-width="1.5"/><text x="18" y="30" {F} font-size="12">1</text><text x="80" y="56" {F} font-size="11" text-anchor="middle">nama relasi ▸</text><text x="142" y="30" {F} font-size="12" text-anchor="end">0..*</text>',
 'c_directed': '<line x1="15" y1="35" x2="145" y2="35" stroke="#000" stroke-width="1.5" marker-end="url(#o)"/>',
 'c_comp': f'<line x1="33" y1="38" x2="145" y2="38" stroke="#000" stroke-width="1.5"/><path d="M15,38 L24,32 L33,38 L24,44 z" fill="#000"/><text x="142" y="30" {F} font-size="12" text-anchor="end">1..*</text><text x="18" y="58" {F} font-size="10">utuh</text><text x="142" y="58" {F} font-size="10" text-anchor="end">bagian</text>',
 'c_dep': f'<line x1="15" y1="38" x2="145" y2="38" stroke="#000" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#o)"/><text x="80" y="28" {F} font-size="11" text-anchor="middle">«use»</text>',
 # sequence
 's_actor': f'<circle cx="80" cy="12" r="7" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="80" y1="19" x2="80" y2="38" stroke="#000" stroke-width="1.5"/><line x1="68" y1="25" x2="92" y2="25" stroke="#000" stroke-width="1.5"/><line x1="80" y1="38" x2="70" y2="52" stroke="#000" stroke-width="1.5"/><line x1="80" y1="38" x2="90" y2="52" stroke="#000" stroke-width="1.5"/><text x="80" y="66" {F} font-size="11" text-anchor="middle">Aktor</text>',
 's_boundary': f'<line x1="62" y1="12" x2="62" y2="40" stroke="#000" stroke-width="1.5"/><line x1="62" y1="26" x2="70" y2="26" stroke="#000" stroke-width="1.5"/><circle cx="84" cy="26" r="14" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="62" {F} font-size="11" text-anchor="middle">:View</text>',
 's_control': f'<circle cx="80" cy="28" r="14" fill="#fff" stroke="#000" stroke-width="1.5"/><path d="M84,9 L77,14 L84,19" fill="none" stroke="#000" stroke-width="1.5"/><text x="80" y="62" {F} font-size="11" text-anchor="middle">:Controller</text>',
 's_entity': f'<circle cx="80" cy="24" r="14" fill="#fff" stroke="#000" stroke-width="1.5"/><line x1="66" y1="41" x2="94" y2="41" stroke="#000" stroke-width="1.5"/><text x="80" y="62" {F} font-size="11" text-anchor="middle">:Model</text>',
 's_db': f'<path d="M66,12 L66,40 A14,5 0 0 0 94,40 L94,12" fill="#fff" stroke="#000" stroke-width="1.5"/><ellipse cx="80" cy="12" rx="14" ry="5" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="62" {F} font-size="11" text-anchor="middle">Basis Data</text>',
 's_lifeline': f'<rect x="50" y="3" width="60" height="20" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="80" y="17" {F} font-size="11" text-anchor="middle">:Objek</text><line x1="80" y1="23" x2="80" y2="68" stroke="#000" stroke-width="1.3" stroke-dasharray="5,4"/>',
 's_activation': '<line x1="80" y1="3" x2="80" y2="67" stroke="#000" stroke-width="1.3" stroke-dasharray="5,4"/><rect x="74" y="14" width="12" height="42" fill="#fff" stroke="#000" stroke-width="1.5"/>',
 's_sync': f'<line x1="15" y1="40" x2="145" y2="40" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><text x="20" y="32" {F} font-size="11">operasi(arg)</text>',
 's_return': f'<line x1="145" y1="40" x2="15" y2="40" stroke="#000" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#o)"/><text x="140" y="32" {F} font-size="11" text-anchor="end">hasil</text>',
 's_self': f'<line x1="50" y1="5" x2="50" y2="67" stroke="#000" stroke-width="1.3" stroke-dasharray="5,4"/><path d="M50,22 L85,22 L85,46 L52,46" fill="none" stroke="#000" stroke-width="1.5" marker-end="url(#f)"/><text x="90" y="38" {F} font-size="11">proses</text>',
 's_create': f'<line x1="10" y1="38" x2="92" y2="38" stroke="#000" stroke-width="1.5" stroke-dasharray="6,4" marker-end="url(#o)"/><text x="14" y="30" {F} font-size="10">«create»</text><rect x="94" y="27" width="56" height="22" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="122" y="42" {F} font-size="11" text-anchor="middle">:Objek</text>',
 's_fragment': f'<rect x="10" y="5" width="140" height="60" fill="#fff" stroke="#000" stroke-width="1.5"/><path d="M10,5 L52,5 L52,15 L44,22 L10,22 z" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="16" y="18" {F} font-size="11" font-weight="bold">alt</text><text x="58" y="18" {F} font-size="10">[kondisi]</text><line x1="10" y1="40" x2="150" y2="40" stroke="#000" stroke-width="1.2" stroke-dasharray="5,4"/><text x="16" y="55" {F} font-size="10">[else]</text>',
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/home/prasetyo/.cache/ms-playwright/chromium-1248/chrome-linux64/chrome")
        pg = await b.new_page(device_scale_factor=4, viewport={'width': W, 'height': H})
        for k, body in S.items():
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{AH}<rect width="{W}" height="{H}" fill="#fff"/>{body}</svg>'
            await pg.set_content(f'<html><body style="margin:0">{svg}</body></html>')
            await pg.locator('svg').screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
