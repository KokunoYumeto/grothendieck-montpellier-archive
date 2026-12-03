# How the run worked: Q157x5_90_157-5_452

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_90_157-5_452

Page: cote 157-5, scan 452. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:33 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=20
2026-12-03 15:26:49 UTC  CROP  P01 P01_c01.jpg scan_box=207,78,705,198 size=700x169
2026-12-03 15:26:49 UTC  CROP  P02 P02_c01.jpg scan_box=571,238,910,355 size=700x242
2026-12-03 15:26:49 UTC  CROP  P07 P07_c01.jpg scan_box=637,808,1137,991 size=700x256
2026-12-03 15:26:50 UTC  CROP  P08 P08_c01.jpg scan_box=609,995,752,1138 size=700x700
2026-12-03 15:26:50 UTC  CROP  P10 P10_c01.jpg scan_box=244,1126,843,1267 size=700x165
2026-12-03 15:26:50 UTC  CROP  P11 P11_c01.jpg scan_box=950,1185,1453,1311 size=700x175
2026-12-03 15:26:50 UTC  CROP  P11 P11_c02.jpg scan_box=173,1184,945,1331 size=700x133
2026-12-03 15:26:51 UTC  CROP  P12 P12_c01.jpg scan_box=551,1277,1271,1420 size=700x139
2026-12-03 15:26:51 UTC  CROP  P13 P13_c01.jpg scan_box=257,1660,725,1798 size=700x206
2026-12-03 15:26:51 UTC  CROP  P14 P14_c01.jpg scan_box=1152,1527,1291,1621 size=700x473
2026-12-03 15:26:51 UTC  CROP  P15 P15_c01.jpg scan_box=1034,1549,1672,1694 size=700x159
2026-12-03 15:26:52 UTC  CROP  P16 P16_c01.jpg scan_box=282,1819,863,2013 size=700x234
2026-12-03 15:26:52 UTC  CROP  P16 P16_c02.jpg scan_box=821,1746,1475,1986 size=700x257
2026-12-03 15:26:52 UTC  CROP  P19 P19_c01.jpg scan_box=979,2037,1663,2199 size=700x166
2026-12-03 15:26:53 UTC  CROP  P21 P21_c01.jpg scan_box=131,1208,538,1752 size=524x700 on=page.jpg
2026-12-03 15:26:53 UTC  CROP  P21 P21_c02.jpg scan_box=3,1488,415,1947 size=628x700 on=page.jpg
2026-12-03 15:28:49 UTC  READINGS  places=13 letters=13 seen_sha256=8e64533d29949016127a1eb243239c28717ac08b7bd66d019e05fca44402c7e2
2026-12-03 15:33:11 UTC  APPLY  places=13 changed=11 page_sha256=5da72ea01b2b773db2cb59b3e72fde255ad197fb3aed665d057bdbef0533bf35 answers_sha256=aa3b46b3b1a383618bb3e00183e09cc445d76e73fa5e8ee34a74c5e90a6a5588 unknown_commands=0
2026-12-03 15:33:12 UTC  DONE  all conditions hold
```
