# How the run worked: Q93_28_93_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_28_93_099

Page: cote 93, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:42 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=25
2026-12-02 11:35:54 UTC  CROP  P01 P01_c01.jpg scan_box=997,39,1083,94 size=700x448
2026-12-02 11:35:54 UTC  CROP  P02 P02_c01.jpg scan_box=757,187,993,246 size=700x175
2026-12-02 11:35:54 UTC  CROP  P05 P05_c01.jpg scan_box=1190,345,1413,449 size=700x326
2026-12-02 11:35:55 UTC  CROP  P06 P06_c01.jpg scan_box=480,461,709,536 size=700x229
2026-12-02 11:35:55 UTC  CROP  P08 P08_c01.jpg scan_box=992,475,1105,526 size=700x316
2026-12-02 11:35:55 UTC  CROP  P10 P10_c01.jpg scan_box=249,733,752,831 size=700x136
2026-12-02 11:35:55 UTC  CROP  P11 P11_c01.jpg scan_box=767,827,992,901 size=700x230
2026-12-02 11:35:55 UTC  CROP  P12 P12_c01.jpg scan_box=1108,805,1274,890 size=700x358
2026-12-02 11:35:56 UTC  CROP  P13 P13_c01.jpg scan_box=272,909,359,970 size=700x491
2026-12-02 11:35:56 UTC  CROP  P14 P14_c01.jpg scan_box=1199,961,1429,1030 size=700x210
2026-12-02 11:35:56 UTC  CROP  P16 P16_c01.jpg scan_box=1010,1211,1405,1295 size=700x149
2026-12-02 11:35:56 UTC  CROP  P17 P17_c01.jpg scan_box=256,1404,504,1491 size=700x246
2026-12-02 11:35:56 UTC  CROP  P19 P19_c01.jpg scan_box=1003,1525,1204,1611 size=700x300
2026-12-02 11:35:56 UTC  CROP  P21 P21_c01.jpg scan_box=967,1869,1291,1955 size=700x186
2026-12-02 11:35:57 UTC  CROP  P22 P22_c01.jpg scan_box=589,2048,726,2101 size=700x271
2026-12-02 11:35:57 UTC  CROP  P23 P23_c01.jpg scan_box=1268,2028,1436,2126 size=700x408
2026-12-02 11:35:57 UTC  CROP  P24 P24_c01.jpg scan_box=1200,2098,1286,2152 size=700x440
2026-12-02 11:36:47 UTC  READINGS  places=19 letters=37 seen_sha256=1c2d0fdac24a75220152d7dd7ad0eadbfb17dcadf6497dd76db1dda1cfba8bf1
2026-12-02 11:38:01 UTC  CROP  P11 P11_c02.jpg scan_box=362,828,758,901 size=700x129
2026-12-02 11:38:01 UTC  CROP  X01 X01_c01.jpg scan_box=1015,100,1323,189 size=700x202 on=G01
2026-12-02 11:38:47 UTC  CROP  X02 X02_c01.jpg scan_box=265,824,681,902 size=700x131 on=G03
2026-12-02 11:40:30 UTC  APPLY  places=19 changed=8 page_sha256=61b63b0014899bf41927a12ddd27d7bca8626fad043dcd29b44e3c50dd47a61e answers_sha256=b4c50ef21717b760f758509c1e0649d06eec4e9f158b9f5a7a6f020d2e830bac unknown_commands=0
2026-12-02 11:40:30 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:19:22 UTC  DONE  all conditions hold
```
