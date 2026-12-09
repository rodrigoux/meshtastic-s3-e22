import sys

OUT = sys.argv[1]

P0, PITCH = 220, 30          # y of first header pin, pitch
DK_X0, DK_X1 = 660, 980      # devkit box
J1_X, J3_X = 680, 960        # header pin x
E_X0, E_X1 = 110, 330        # E22 box

C = {
    "pwr": "#d32f2f", "gnd": "#37474f", "spi": "#1565c0",
    "ctl": "#2e7d32", "rf": "#ef6c00", "jmp": "#8e24aa", "na": "#9e9e9e",
}

# Fileira A (J1) de cima (lado da antena do ESP) para baixo (lado USB)
J1 = ["3V3", "3V3", "RST", "4", "5", "6", "7", "15", "16", "17", "18", "8",
      "3", "46", "9", "10", "11", "12", "13", "14", "5V", "GND"]
J3 = ["GND", "TX/43", "RX/44", "1", "2", "42", "41", "40", "39", "38", "37",
      "36", "35", "0", "45", "48", "47", "21", "20", "19", "GND", "GND"]

# J1 index -> (E22 pin no, E22 name, color key, wire label)
CONN = {
    0: (9, "VCC", "pwr", "3,3 V"),
    5: (6, "RXEN", "rf", "RXEN"),
    6: (13, "DIO1", "ctl", "DIO1 (IRQ)"),
    11: (14, "BUSY", "ctl", "BUSY"),
    14: (15, "NRST", "ctl", "RESET"),
    15: (19, "NSS", "spi", "NSS / CS"),
    16: (17, "MOSI", "spi", "MOSI"),
    17: (18, "SCK", "spi", "SCK"),
    18: (16, "MISO", "spi", "MISO"),
    21: (None, "GND", "gnd", "GND"),
}
FORBID_J1 = {12: "strapping", 13: "strapping", 20: "NÃO no E22!"}
FORBID_J3 = {1: "console", 2: "console", 10: "PSRAM", 11: "PSRAM", 12: "PSRAM",
             13: "BOOT", 14: "strapping", 18: "USB", 19: "USB"}
OPT_J1 = {9: "OLED SDA (opc.)", 10: "OLED SCL (opc.)", 7: "GPS (opc.)", 8: "GPS (opc.)"}
OPT_J3 = {15: "LED RGB"}

y = lambda i: P0 + i * PITCH
s = []
a = s.append

W, H = 1140, 1012
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, Arial, sans-serif">')
a('<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
  '<line x1="0" y1="0" x2="0" y2="6" stroke="#cfd8dc" stroke-width="2"/></pattern></defs>')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')

# ---------- DevKit ----------
a(f'<rect x="{DK_X0}" y="{P0-80}" width="{DK_X1-DK_X0}" height="{y(21)-P0+150}" rx="10" fill="#263238"/>')
a(f'<rect x="{DK_X0+95}" y="{P0-70}" width="130" height="38" rx="3" fill="#455a64"/>')
a(f'<text x="{(DK_X0+DK_X1)/2}" y="{P0-46}" fill="#cfd8dc" font-size="11" text-anchor="middle">antena PCB</text>')
a(f'<rect x="{DK_X0+80}" y="{P0-25}" width="160" height="150" rx="4" fill="#b0bec5"/>')
a(f'<text x="{(DK_X0+DK_X1)/2}" y="{P0+45}" fill="#263238" font-size="14" font-weight="700" text-anchor="middle">ESP32-S3</text>')
a(f'<text x="{(DK_X0+DK_X1)/2}" y="{P0+64}" fill="#263238" font-size="12" text-anchor="middle">WROOM-1 N16R8</text>')
a(f'<text x="{(DK_X0+DK_X1)/2}" y="{P0-92}" fill="#263238" font-size="15" font-weight="700" text-anchor="middle">ESP32-S3-DevKitC-1 (vista de cima)</text>')
a(f'<text x="{J1_X}" y="{P0-20}" fill="#ffd54f" font-size="10" text-anchor="start">fileira A</text>')
a(f'<text x="{J3_X}" y="{P0-20}" fill="#b0bec5" font-size="10" text-anchor="end">fileira B</text>')
for k, lbl in ((0, "BOOT"), (1, "RST")):
    bx = DK_X0 + 110 + k * 70
    a(f'<rect x="{bx}" y="{y(16)}" width="28" height="22" rx="3" fill="#90a4ae"/>'
      f'<text x="{bx+14}" y="{y(16)+36}" fill="#cfd8dc" font-size="10" text-anchor="middle">{lbl}</text>')
for k, lbl in ((0, "COM"), (1, "USB")):
    ux = DK_X0 + 100 + k * 90
    a(f'<rect x="{ux}" y="{y(21)+40}" width="40" height="30" rx="6" fill="#9e9e9e" stroke="#eceff1"/>'
      f'<text x="{ux+20}" y="{y(21)+60}" fill="#212121" font-size="10" font-weight="700" text-anchor="middle">{lbl}</text>')
a(f'<text x="{DK_X0+120}" y="{y(21)+28}" fill="#ffd54f" font-size="10" text-anchor="middle">gravar/log ▼</text>')

def header(pins, x, forbid, opt, inner_dir):
    for i, name in enumerate(pins):
        yy = y(i)
        used = (x == J1_X and i in CONN)
        fill = "#ffd54f" if used else ("#78909c" if i in forbid else "#cfd8dc")
        a(f'<circle cx="{x}" cy="{yy}" r="7" fill="{fill}" stroke="#eceff1" stroke-width="1.5"/>')
        tx = x + inner_dir * 16
        anchor = "start" if inner_dir > 0 else "end"
        weight = "700" if used else "400"
        col = "#ffffff" if used else ("#90a4ae" if i in forbid else "#eceff1")
        deco = ' text-decoration="line-through"' if i in forbid else ""
        a(f'<text x="{tx}" y="{yy+4}" fill="{col}" font-size="12" font-weight="{weight}" text-anchor="{anchor}"{deco}>{name}</text>')
        note = forbid.get(i) or opt.get(i)
        if note:
            nx = x - inner_dir * 14
            nanchor = "end" if inner_dir > 0 else "start"
            ncol = "#c62828" if i in forbid else "#607d8b"
            if x == J3_X:
                nx = DK_X1 + 8
                nanchor = "start"
            if x == J1_X and i in forbid:  # left side faces wiring area: put note inside instead
                nx = tx + 44
                nanchor = "start"
                ncol = "#ef9a9a"
            if x == J1_X and i in opt:
                nx = tx + 30
                nanchor = "start"
                ncol = "#b0bec5"
            a(f'<text x="{nx}" y="{yy+4}" fill="{ncol}" font-size="10" text-anchor="{nanchor}">{note}</text>')

header(J1, J1_X, FORBID_J1, OPT_J1, +1)
header(J3, J3_X, FORBID_J3, OPT_J3, -1)

# ---------- E22 ----------
ey0, ey1 = y(0) - 60, y(21) + 60
a(f'<rect x="{E_X0}" y="{ey0}" width="{E_X1-E_X0}" height="{ey1-ey0}" rx="6" fill="url(#hatch)" stroke="#546e7a" stroke-width="2"/>')
a(f'<rect x="{E_X0+50}" y="{y(8)-10}" width="120" height="120" rx="4" fill="#eceff1" stroke="#90a4ae"/>')
a(f'<text x="{(E_X0+E_X1)/2}" y="{y(8)+40}" font-size="15" font-weight="700" text-anchor="middle" fill="#263238">E22-900M22S</text>')
a(f'<text x="{(E_X0+E_X1)/2}" y="{y(8)+60}" font-size="12" text-anchor="middle" fill="#455a64">SX1262 · 22 dBm</text>')
a(f'<text x="{(E_X0+E_X1)/2}" y="{y(8)+78}" font-size="12" text-anchor="middle" fill="#455a64">TCXO 1,8 V</text>')
a(f'<text x="{(E_X0+E_X1)/2}" y="{y(8)+96}" font-size="11" text-anchor="middle" fill="#c62828">VCC máx. 3,7 V</text>')

def e22_pin(yy, num, name, color, side="right"):
    if side == "right":
        a(f'<rect x="{E_X1-8}" y="{yy-6}" width="16" height="12" fill="#b0bec5" stroke="#546e7a"/>')
        a(f'<text x="{E_X1-14}" y="{yy+4}" font-size="12" font-weight="700" text-anchor="end" fill="{color}">{name}</text>')
        if num is not None:
            a(f'<text x="{E_X1+12}" y="{yy-8}" font-size="10" fill="#546e7a">pino {num}</text>')
    else:
        a(f'<rect x="{E_X0-8}" y="{yy-6}" width="16" height="12" fill="#b0bec5" stroke="#546e7a"/>')
        a(f'<text x="{E_X0+14}" y="{yy+4}" font-size="12" font-weight="700" fill="{color}">{name}</text>')
        a(f'<text x="{E_X0-12}" y="{yy-8}" font-size="10" text-anchor="end" fill="#546e7a">pino {num}</text>')

# ---------- Wires ----------
for i, (num, name, ck, lbl) in CONN.items():
    yy = y(i)
    col = C[ck]
    e22_pin(yy, num, name if num else "GND", col)
    a(f'<line x1="{E_X1+8}" y1="{yy}" x2="{J1_X-7}" y2="{yy}" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>')
    a(f'<text x="{(E_X1+J1_X)/2+40}" y="{yy-6}" font-size="11" fill="{col}" text-anchor="middle">{lbl}</text>')
    a(f'<text x="{DK_X0-6}" y="{yy-6}" font-size="10" fill="#546e7a" text-anchor="end">'
      f'{"GPIO " + J1[i] if J1[i].isdigit() else J1[i]}</text>')
# GND pins note on E22 GND
a(f'<text x="{E_X1-14}" y="{y(21)+18}" font-size="10" text-anchor="end" fill="#546e7a">pinos 1–5, 10–12, 20, 22</text>')

# ---------- Capacitors on VCC ----------
def gnd_sym(x, yy):
    a(f'<line x1="{x-12}" y1="{yy}" x2="{x+12}" y2="{yy}" stroke="{C["gnd"]}" stroke-width="2.5"/>'
      f'<line x1="{x-7}" y1="{yy+5}" x2="{x+7}" y2="{yy+5}" stroke="{C["gnd"]}" stroke-width="2"/>'
      f'<line x1="{x-3}" y1="{yy+10}" x2="{x+3}" y2="{yy+10}" stroke="{C["gnd"]}" stroke-width="1.5"/>')

for cx, val, polar in ((375, "100 µF", True), (430, "100 nF", False)):
    y0 = y(0)
    a(f'<circle cx="{cx}" cy="{y0}" r="4" fill="{C["pwr"]}"/>')
    a(f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y0+38}" stroke="{C["pwr"]}" stroke-width="2.5"/>')
    a(f'<line x1="{cx-13}" y1="{y0+38}" x2="{cx+13}" y2="{y0+38}" stroke="#263238" stroke-width="3"/>')
    if polar:
        a(f'<path d="M{cx-13},{y0+50} Q{cx},{y0+42} {cx+13},{y0+50}" fill="none" stroke="#263238" stroke-width="3"/>')
        a(f'<text x="{cx-20}" y="{y0+36}" font-size="12" fill="#263238">+</text>')
    else:
        a(f'<line x1="{cx-13}" y1="{y0+46}" x2="{cx+13}" y2="{y0+46}" stroke="#263238" stroke-width="3"/>')
    a(f'<line x1="{cx}" y1="{y0+48}" x2="{cx}" y2="{y0+78}" stroke="{C["gnd"]}" stroke-width="2.5"/>')
    gnd_sym(cx, y0 + 78)
    a(f'<text x="{cx+16}" y="{y0+66}" font-size="10" fill="#263238">{val}</text>')
a(f'<text x="{402}" y="{y(0)+108}" font-size="10" fill="#546e7a" text-anchor="middle">o mais perto possível do pino 9</text>')

# ---------- TXEN <-> DIO2 jumper (left side) ----------
yt, yd = y(9), y(10)
e22_pin(yt, 7, "TXEN", C["jmp"], side="left")
e22_pin(yd, 8, "DIO2", C["jmp"], side="left")
a(f'<path d="M{E_X0-8},{yt} H{E_X0-45} V{yd} H{E_X0-8}" fill="none" stroke="{C["jmp"]}" stroke-width="3.5" stroke-linejoin="round"/>')
a(f'<text x="{E_X0-50}" y="{(yt+yd)/2-30}" font-size="11" font-weight="700" fill="{C["jmp"]}" text-anchor="end">PONTE</text>')
a(f'<text x="{E_X0-50}" y="{(yt+yd)/2-16}" font-size="10" fill="{C["jmp"]}" text-anchor="end">de solda</text>')
a(f'<text x="{E_X0-50}" y="{(yt+yd)/2+40}" font-size="10" fill="{C["jmp"]}" text-anchor="end">não vai</text>')
a(f'<text x="{E_X0-50}" y="{(yt+yd)/2+53}" font-size="10" fill="{C["jmp"]}" text-anchor="end">ao ESP32</text>')

# ---------- Antenna ----------
ax = (E_X0 + E_X1) / 2
a(f'<circle cx="{ax}" cy="{ey0+22}" r="9" fill="#ffd54f" stroke="#795548" stroke-width="2"/>')
a(f'<text x="{ax+16}" y="{ey0+27}" font-size="11" fill="#263238">IPEX</text>')
a(f'<line x1="{ax}" y1="{ey0+13}" x2="{ax}" y2="{ey0-30}" stroke="#212121" stroke-width="2.5"/>')
a(f'<rect x="{ax-60}" y="{ey0-52}" width="120" height="22" rx="3" fill="#212121"/>')
a(f'<text x="{ax}" y="{ey0-37}" font-size="11" fill="#fff" text-anchor="middle">antena 915 MHz FPC</text>')
a(f'<text x="{ax+68}" y="{ey0-37}" font-size="10" fill="#c62828">conectar ANTES de ligar</text>')

# ---------- Title ----------
a(f'<text x="20" y="34" font-size="20" font-weight="700" fill="#263238">Esquemático de ligação · Meshtastic DIY</text>')
a(f'<text x="20" y="54" font-size="12" fill="#546e7a">ESP32-S3-DevKitC-1 N16R8 + EBYTE E22-900M22S · variante s3-devkitc-e22</text>')

# ---------- Legend ----------
ly = y(21) + 110
items = [("pwr", "Alimentação 3,3 V"), ("gnd", "GND"), ("spi", "SPI"), ("ctl", "Controle (RESET/BUSY/IRQ)"),
         ("rf", "Chave de RF (RXEN)"), ("jmp", "Ponte TXEN↔DIO2")]
lx = 20
for k, t in items:
    a(f'<line x1="{lx}" y1="{ly}" x2="{lx+28}" y2="{ly}" stroke="{C[k]}" stroke-width="4"/>'
      f'<text x="{lx+34}" y="{ly+4}" font-size="12" fill="#263238">{t}</text>')
    lx += 50 + len(t) * 7
ly += 26
a(f'<circle cx="34" cy="{ly}" r="7" fill="#ffd54f"/><text x="48" y="{ly+4}" font-size="12" fill="#263238">pino usado</text>')
a(f'<circle cx="150" cy="{ly}" r="7" fill="#78909c"/><text x="164" y="{ly+4}" font-size="12" fill="#263238" text-decoration="line-through">pino</text>'
  f'<text x="196" y="{ly+4}" font-size="12" fill="#263238">não usar (strapping / USB / PSRAM / 5V)</text>')
a('</svg>')

svg = "\n".join(s)

html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Esquemático · ESP32-S3 + E22-900M22S</title>
<style>
 body{{font-family:Segoe UI,Arial,sans-serif;margin:0;padding:24px;background:#f5f7f8;color:#263238}}
 .sheet{{max-width:1140px;margin:0 auto;background:#fff;padding:16px;border-radius:8px;box-shadow:0 1px 4px #0002}}
 svg{{width:100%;height:auto;display:block}}
 table{{border-collapse:collapse;width:100%;margin-top:12px;font-size:14px}}
 th,td{{border:1px solid #cfd8dc;padding:6px 10px;text-align:left}}
 th{{background:#eceff1}}
 h2{{font-size:17px;margin:24px 0 6px}}
 ul{{margin:6px 0;padding-left:20px;font-size:14px;line-height:1.6}}
 .warn{{color:#c62828;font-weight:600}}
 @media print{{body{{background:#fff;padding:0}}.sheet{{box-shadow:none}} h2{{page-break-after:avoid}} table{{page-break-inside:avoid}}}}
</style></head><body><div class="sheet">
{svg}
<h2>Tabela de ligação</h2>
<table>
<tr><th>E22-900M22S</th><th>ESP32-S3 (fileira A)</th><th>Função</th></tr>
<tr><td>9 · VCC</td><td>3V3</td><td>Alimentação, com 100 µF + 100 nF ao GND <span class="warn">(nunca 5V)</span></td></tr>
<tr><td>GND (1–5, 10–12, 20, 22)</td><td>GND</td><td>Terra: ligue o máximo de pinos possível</td></tr>
<tr><td>18 · SCK</td><td>GPIO 12</td><td>SPI clock</td></tr>
<tr><td>16 · MISO</td><td>GPIO 13</td><td>SPI dados (rádio → ESP)</td></tr>
<tr><td>17 · MOSI</td><td>GPIO 11</td><td>SPI dados (ESP → rádio)</td></tr>
<tr><td>19 · NSS</td><td>GPIO 10</td><td>SPI chip select</td></tr>
<tr><td>15 · NRST</td><td>GPIO 9</td><td>Reset do rádio</td></tr>
<tr><td>14 · BUSY</td><td>GPIO 8</td><td>Rádio ocupado</td></tr>
<tr><td>13 · DIO1</td><td>GPIO 7</td><td>Interrupção (IRQ)</td></tr>
<tr><td>6 · RXEN</td><td>GPIO 6</td><td>Chave de RF: recepção</td></tr>
<tr><td>7 · TXEN</td><td>Ponte com o pino 8 (DIO2)</td><td>Chave de RF: transmissão, acionada pelo próprio SX1262</td></tr>
<tr><td>IPEX</td><td>Antena 915 MHz</td><td>Conectar antes de energizar</td></tr>
</table>
<h2>Checklist antes de energizar</h2>
<ul>
<li>Sem curto entre 3V3 e GND (multímetro)</li>
<li>Nenhum fio no pino 5V</li>
<li>Pinos GND do E22 têm continuidade com a blindagem; pinos 6–9 e 13–19 <b>não</b></li>
<li>Ponte entre os pinos 7 e 8 do E22 soldada</li>
<li>Capacitores junto ao pino 9 do E22</li>
<li>Antena IPEX conectada</li>
<li>Gravar e ver o log pela porta USB-C <b>COM</b></li>
</ul>
<p style="font-size:12px;color:#78909c">A ordem dos pinos segue o ESP32-S3-DevKitC-1 padrão. Confira com a serigrafia da sua placa.
A pinagem do E22 segue o manual da EBYTE. Confirme os GNDs com o multímetro.</p>
</div></body></html>"""

open(OUT, "w", encoding="utf-8").write(html)
print("ok", len(html))
