# How the run worked: Q161x4_02_161-4_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_02_161-4_009

Page: cote 161-4, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:22 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=25
2026-12-02 08:24:59 UTC  CROP  P01 P01_c01.jpg scan_box=528,114,1099,183 size=700x85
2026-12-02 08:24:59 UTC  CROP  P01 P01_c02.jpg scan_box=1064,113,1509,181 size=700x107
2026-12-02 08:24:59 UTC  CROP  P02 P02_c01.jpg scan_box=1154,270,1324,336 size=700x272
2026-12-02 08:24:59 UTC  CROP  P03 P03_c01.jpg scan_box=381,341,572,420 size=700x290
2026-12-02 08:24:59 UTC  CROP  P04 P04_c01.jpg scan_box=268,486,522,561 size=700x207
2026-12-02 08:24:59 UTC  CROP  P05 P05_c01.jpg scan_box=282,566,381,636 size=700x495
2026-12-02 08:25:00 UTC  CROP  P06 P06_c01.jpg scan_box=736,544,1020,653 size=700x269
2026-12-02 08:25:00 UTC  CROP  P06 P06_c02.jpg scan_box=739,643,1037,779 size=700x319
2026-12-02 08:25:00 UTC  CROP  P06 P06_c03.jpg scan_box=1242,714,1385,776 size=700x303
2026-12-02 08:25:00 UTC  CROP  P07 P07_c01.jpg scan_box=521,793,653,881 size=700x467
2026-12-02 08:25:00 UTC  CROP  P11 P11_c01.jpg scan_box=762,1087,875,1192 size=700x650
2026-12-02 08:25:00 UTC  CROP  P12 P12_c01.jpg scan_box=1005,1085,1092,1182 size=628x700
2026-12-02 08:25:01 UTC  CROP  P13 P13_c01.jpg scan_box=1291,1178,1399,1240 size=700x402
2026-12-02 08:25:01 UTC  CROP  P15 P15_c01.jpg scan_box=550,1225,713,1283 size=700x249
2026-12-02 08:25:01 UTC  CROP  P16 P16_c01.jpg scan_box=1376,1238,1475,1294 size=700x396
2026-12-02 08:25:01 UTC  CROP  P17 P17_c01.jpg scan_box=641,1279,765,1328 size=700x277
2026-12-02 08:25:01 UTC  CROP  P18 P18_c01.jpg scan_box=354,1351,487,1397 size=700x242
2026-12-02 08:25:01 UTC  CROP  P19 P19_c01.jpg scan_box=198,1417,326,1466 size=700x268
2026-12-02 08:25:02 UTC  CROP  P20 P20_c01.jpg scan_box=1204,1392,1314,1443 size=700x325
2026-12-02 08:25:02 UTC  CROP  P21 P21_c01.jpg scan_box=22,1659,160,1741 size=700x416
2026-12-02 08:25:02 UTC  CROP  P22 P22_c01.jpg scan_box=968,1670,1175,1764 size=700x318
2026-12-02 08:25:02 UTC  CROP  P23 P23_c01.jpg scan_box=180,1812,342,1887 size=700x324
2026-12-02 08:25:02 UTC  CROP  P24 P24_c01.jpg scan_box=928,1813,1216,1869 size=700x136
2026-12-02 08:25:02 UTC  CROP  P25 P25_c01.jpg scan_box=493,1931,800,2012 size=700x185
2026-12-02 08:26:38 UTC  READINGS  places=22 letters=44 seen_sha256=0250d86eab526f61174bfb9f150eeded8bc74fa55251b4143adcf371aa4ee322
2026-12-02 08:28:18 UTC  CROP  X01 X01_c01.jpg scan_box=266,419,387,478 size=700x341 on=G01
2026-12-02 08:30:35 UTC  APPLY  places=22 changed=10 page_sha256=b74050273f66ff23a8211c344ea2f3f609cd4043c9d1c20ec572a599fc31a760 answers_sha256=9c2ab1432fc9e99a33e5621acf8b128fa6820610736df48bf2ac0329c8f3a52c unknown_commands=0
2026-12-02 08:30:36 UTC  DONE  all conditions hold
2026-12-02 09:15:51 UTC  DONE  all conditions hold
```
