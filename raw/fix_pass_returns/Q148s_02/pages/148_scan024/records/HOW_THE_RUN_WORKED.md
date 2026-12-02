# How the run worked: Q148s_02_148_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_02_148_024

Page: cote 148, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 16:40:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 16 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: P15 (none (G02 x0.87)), P21 (none (G03 x1.00)).

## The log

```
2026-12-02 15:47:02 UTC  PLACES  places=24 pictures=3 his=0 placed_by_map=15
2026-12-02 15:50:35 UTC  CROP  P01 P01_c01.jpg scan_box=697,147,818,226 size=700x457 on=page.jpg
2026-12-02 15:50:36 UTC  CROP  P02 P02_c01.jpg scan_box=196,849,260,922 size=614x700
2026-12-02 15:50:36 UTC  CROP  P03 P03_c01.jpg scan_box=207,781,279,859 size=646x700
2026-12-02 15:50:37 UTC  CROP  P04 P04_c01.jpg scan_box=159,748,220,808 size=700x689
2026-12-02 15:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=253,863,325,933 size=700x681
2026-12-02 15:50:38 UTC  CROP  P07 P07_c01.jpg scan_box=354,923,428,984 size=700x577
2026-12-02 15:50:38 UTC  CROP  P08 P08_c01.jpg scan_box=836,950,951,1077 size=634x700
2026-12-02 15:50:39 UTC  CROP  P09 P09_c01.jpg scan_box=463,1146,697,1247 size=700x302
2026-12-02 15:50:39 UTC  CROP  P10 P10_c01.jpg scan_box=426,1192,734,1304 size=700x255
2026-12-02 15:50:39 UTC  CROP  P11 P11_c01.jpg scan_box=847,1842,1074,1927 size=700x262 on=G02
2026-12-02 15:50:40 UTC  CROP  P12 P12_c01.jpg scan_box=1098,1806,1183,1917 size=536x700 on=G02
2026-12-02 15:50:40 UTC  CROP  P13 P13_c01.jpg scan_box=1216,1806,1379,1908 size=700x438 on=G02
2026-12-02 15:50:41 UTC  CROP  P16 P16_c01.jpg scan_box=646,1989,860,2067 size=700x255
2026-12-02 15:50:41 UTC  CROP  P18 P18_c01.jpg scan_box=656,2047,993,2118 size=700x147
2026-12-02 15:50:42 UTC  CROP  P19 P19_c01.jpg scan_box=1104,2048,1180,2106 size=700x534
2026-12-02 15:50:42 UTC  CROP  P20 P20_c01.jpg scan_box=1189,2043,1292,2111 size=700x462
2026-12-02 15:50:43 UTC  CROP  P22 P22_c01.jpg scan_box=835,2107,980,2163 size=700x270
2026-12-02 15:50:43 UTC  CROP  P24 P24_c01.jpg scan_box=1226,2089,1299,2139 size=700x479
2026-12-02 15:50:43 UTC  CROP  P25 P25_c01.jpg scan_box=1291,2111,1386,2168 size=700x420
2026-12-02 15:52:46 UTC  READINGS  places=24 letters=26 seen_sha256=4864e7265de6ea3fd907db6cea41a69437167e97601133780a5d06ab3acc9afc
2026-12-02 15:54:40 UTC  CROP  P07 P07_c02.jpg scan_box=333,672,407,746 size=700x700 on=G01
2026-12-02 15:54:41 UTC  CROP  X01 X01_c01.jpg scan_box=364,919,432,982 size=700x649 on=G01
2026-12-02 15:54:41 UTC  CROP  P22 P22_c02.jpg scan_box=764,2110,865,2168 size=700x402 on=G03
2026-12-02 15:54:42 UTC  CROP  P28 P28_c01.jpg scan_box=1039,911,1499,1172 size=700x397 on=G01
2026-12-02 15:54:42 UTC  CROP  P13 P13_c02.jpg scan_box=1212,1794,1481,1898 size=700x271 on=G02
2026-12-02 15:56:46 UTC  CROP  P09 P09_c02.jpg scan_box=564,1161,635,1227 size=700x651 on=G01
2026-12-02 15:56:46 UTC  CROP  P10 P10_c02.jpg scan_box=577,1188,652,1250 size=700x579 on=G01
2026-12-02 15:58:28 UTC  APPLY  places=24 changed=21 page_sha256=85e6fad42b8ffe730b09d2c4b62c18dc857c9d082ab57fb4e9b8d934325021a2 answers_sha256=025347a29024be3842906232cda9dc0d6f7faff7f55fc1c10924901050463a31 unknown_commands=0
2026-12-02 15:58:28 UTC  DONE  all conditions hold
2026-12-02 16:36:16 UTC  APPLY  places=24 changed=21 page_sha256=146e0d5bf2fb130d1c0a36d7d3d3c231e7027992582bc3fb41622ceeb1c1e225 answers_sha256=d029126f17d1b0eb93d15aae2753ae8ffff44e4815d0c99ea0b9b117048cf6b7 unknown_commands=0
2026-12-02 16:36:16 UTC  DONE  all conditions hold
2026-12-02 16:40:13 UTC  DONE  all conditions hold
```
