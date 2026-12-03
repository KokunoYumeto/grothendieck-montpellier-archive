# How the run worked: Q156x8_26_156-8_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_26_156-8_007

Page: cote 156-8, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:56 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=52
2026-12-03 15:15:20 UTC  CROP  P01 P01_c01.jpg scan_box=665,2265,799,2346 size=700x423 on=G08
2026-12-03 15:15:20 UTC  CROP  P02 P02_c01.jpg scan_box=17,2119,569,2228 size=700x138 on=G08
2026-12-03 15:15:20 UTC  CROP  P03 P03_c01.jpg scan_box=1282,1940,1413,1997 size=700x305 on=G08
2026-12-03 15:15:21 UTC  CROP  P07 P07_c01.jpg scan_box=237,1887,376,1951 size=700x322 on=G07
2026-12-03 15:15:21 UTC  CROP  P11 P11_c01.jpg scan_box=94,1832,199,1879 size=700x313 on=G07
2026-12-03 15:15:21 UTC  CROP  P13 P13_c01.jpg scan_box=624,1671,903,1724 size=700x133 on=G07
2026-12-03 15:15:21 UTC  CROP  P20 P20_c01.jpg scan_box=598,1349,765,1431 size=700x344 on=G06
2026-12-03 15:15:22 UTC  CROP  P26 P26_c01.jpg scan_box=5,1071,204,1121 size=700x176 on=G04
2026-12-03 15:15:22 UTC  CROP  P30 P30_c01.jpg scan_box=84,859,648,923 size=700x79 on=G04
2026-12-03 15:15:22 UTC  CROP  P31 P31_c01.jpg scan_box=1316,814,1420,859 size=700x303 on=G04
2026-12-03 15:15:22 UTC  CROP  P32 P32_c01.jpg scan_box=852,803,1156,866 size=700x145 on=G04
2026-12-03 15:15:23 UTC  CROP  P42 P42_c01.jpg scan_box=49,364,347,413 size=700x115 on=G02
2026-12-03 15:15:23 UTC  CROP  P44 P44_c01.jpg scan_box=1055,262,1229,340 size=700x314 on=G01
2026-12-03 15:15:23 UTC  CROP  P53 P53_c01.jpg scan_box=1528,2050,1664,2181 size=700x674 on=G08
2026-12-03 15:18:25 UTC  READINGS  places=14 letters=14 seen_sha256=257b50f2c9a22da07d2caaa8fe0e463b9bc8d81c3e92c1bf1f11dcd8365b25d4
2026-12-03 15:23:55 UTC  CROP  X01 X01_c01.jpg scan_box=864,1664,1061,1733 size=700x245 on=G07
2026-12-03 15:23:56 UTC  CROP  X02 X02_c01.jpg scan_box=501,258,705,339 size=700x278 on=G01
2026-12-03 15:29:49 UTC  APPLY  places=14 changed=13 page_sha256=c88f909cf6d3a31db30dbf09910b431abc548188996f223629f893a2050ba5bd answers_sha256=5f2e6729160a0d55b0c51d1da7536614e060be7da775cb8bc06c5298e7faa9b0 unknown_commands=0
2026-12-03 15:29:49 UTC  DONE  all conditions hold
2026-12-03 15:30:27 UTC  DONE  all conditions hold
```
