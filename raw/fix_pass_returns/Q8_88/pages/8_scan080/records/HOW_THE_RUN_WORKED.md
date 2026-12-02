# How the run worked: Q8_88_8_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_88_8_080

Page: cote 8, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:28 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=15
2026-12-02 11:48:53 UTC  CROP  P01 P01_c01.jpg scan_box=560,43,1181,135 size=700x104
2026-12-02 11:48:53 UTC  CROP  P02 P02_c01.jpg scan_box=549,158,864,259 size=700x224
2026-12-02 11:48:53 UTC  CROP  P02 P02_c02.jpg scan_box=546,249,988,347 size=700x155
2026-12-02 11:48:54 UTC  CROP  P03 P03_c01.jpg scan_box=741,459,1048,565 size=700x242
2026-12-02 11:48:54 UTC  CROP  P03 P03_c02.jpg scan_box=1158,457,1409,548 size=700x254
2026-12-02 11:48:54 UTC  CROP  P03 P03_c03.jpg scan_box=606,556,1018,669 size=700x192
2026-12-02 11:48:54 UTC  CROP  P05 P05_c01.jpg scan_box=564,1142,788,1275 size=700x416
2026-12-02 11:48:54 UTC  CROP  P05 P05_c02.jpg scan_box=1006,1119,1324,1228 size=700x240
2026-12-02 11:48:54 UTC  CROP  P06 P06_c01.jpg scan_box=592,1446,859,1569 size=700x322
2026-12-02 11:48:54 UTC  CROP  P06 P06_c02.jpg scan_box=1022,1418,1319,1516 size=700x231
2026-12-02 11:48:55 UTC  CROP  P07 P07_c01.jpg scan_box=1274,1566,1408,1633 size=700x350
2026-12-02 11:48:55 UTC  CROP  P10 P10_c01.jpg scan_box=538,1774,788,1890 size=700x325
2026-12-02 11:48:55 UTC  CROP  P11 P11_c01.jpg scan_box=436,1854,951,1980 size=700x171
2026-12-02 11:48:55 UTC  CROP  P12 P12_c01.jpg scan_box=567,1973,848,2061 size=700x219
2026-12-02 11:48:55 UTC  CROP  P12 P12_c02.jpg scan_box=842,1944,1088,2028 size=700x239
2026-12-02 11:48:55 UTC  CROP  P12 P12_c03.jpg scan_box=1248,1914,1560,2000 size=700x193
2026-12-02 11:48:55 UTC  CROP  P13 P13_c01.jpg scan_box=400,2065,463,2124 size=700x656
2026-12-02 11:48:56 UTC  CROP  P15 P15_c01.jpg scan_box=863,2037,965,2125 size=700x604
2026-12-02 11:50:29 UTC  READINGS  places=12 letters=19 seen_sha256=129608f20e05ddedf529fed76c4bd5e2c6e632d299d2356104df37ba64ea6649
2026-12-02 11:50:52 UTC  CROP  P03 P03_c04.jpg scan_box=266,549,379,623 size=700x458
2026-12-02 11:50:52 UTC  CROP  X01 X01_c01.jpg scan_box=421,1754,502,1797 size=700x372 on=G03
2026-12-02 11:50:52 UTC  CROP  X02 X02_c01.jpg scan_box=804,359,902,446 size=700x621 on=G01
2026-12-02 11:54:37 UTC  APPLY  places=12 changed=12 page_sha256=9653dd2bdeb80a961c8e2ef8e5a7658b51aaab32fb6a6f85cc99b1f8104a46fe answers_sha256=573b2de563ce9eeb63f3952f487e03034ea419a012d7dd9ad4331d0dd913cb8d unknown_commands=0
2026-12-02 11:54:37 UTC  DONE  all conditions hold
2026-12-02 11:55:59 UTC  APPLY  places=12 changed=12 page_sha256=9653dd2bdeb80a961c8e2ef8e5a7658b51aaab32fb6a6f85cc99b1f8104a46fe answers_sha256=084b854797dd65da18e85e62b3265c0b243d5fb3efd78da96778ec937e3b3c9f unknown_commands=0
2026-12-02 11:55:59 UTC  DONE  all conditions hold
2026-12-02 11:57:36 UTC  DONE  all conditions hold
```
