# How the run worked: Q58_06_58_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_06_58_027

Page: cote 58, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 11:22:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:11 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=24
2026-12-02 09:40:20 UTC  CROP  P02 P02_c01.jpg scan_box=420,136,513,209 size=700x549
2026-12-02 09:40:20 UTC  CROP  P03 P03_c01.jpg scan_box=522,149,692,206 size=700x235
2026-12-02 09:40:20 UTC  CROP  P04 P04_c01.jpg scan_box=911,142,1231,215 size=700x160
2026-12-02 09:40:20 UTC  CROP  P05 P05_c01.jpg scan_box=925,253,1050,321 size=700x381
2026-12-02 09:40:21 UTC  CROP  P06 P06_c01.jpg scan_box=1114,249,1382,339 size=700x235
2026-12-02 09:40:21 UTC  CROP  P08 P08_c01.jpg scan_box=853,347,1448,426 size=700x93
2026-12-02 09:40:21 UTC  CROP  P09 P09_c01.jpg scan_box=849,463,1063,547 size=700x275
2026-12-02 09:40:21 UTC  CROP  P10 P10_c01.jpg scan_box=1232,477,1653,545 size=700x113
2026-12-02 09:40:21 UTC  CROP  P11 P11_c01.jpg scan_box=1373,531,1612,657 size=700x369
2026-12-02 09:40:22 UTC  CROP  P12 P12_c01.jpg scan_box=372,699,508,776 size=700x396
2026-12-02 09:40:22 UTC  CROP  P13 P13_c01.jpg scan_box=601,1006,904,1107 size=700x233
2026-12-02 09:40:22 UTC  CROP  P14 P14_c01.jpg scan_box=1391,1005,1533,1097 size=700x454
2026-12-02 09:40:22 UTC  CROP  P15 P15_c01.jpg scan_box=844,1112,1038,1206 size=700x339
2026-12-02 09:40:22 UTC  CROP  P16 P16_c01.jpg scan_box=434,1462,640,1529 size=700x228
2026-12-02 09:40:23 UTC  CROP  P18 P18_c01.jpg scan_box=1058,1588,1631,1711 size=700x150
2026-12-02 09:40:23 UTC  CROP  P19 P19_c01.jpg scan_box=1013,1733,1158,1801 size=700x328
2026-12-02 09:40:23 UTC  CROP  P20 P20_c01.jpg scan_box=770,1835,889,1912 size=700x453
2026-12-02 09:40:23 UTC  CROP  P21 P21_c01.jpg scan_box=345,1898,737,2028 size=700x232 on=page.jpg
2026-12-02 09:40:23 UTC  CROP  P22 P22_c01.jpg scan_box=997,1886,1413,2019 size=700x224
2026-12-02 09:40:23 UTC  CROP  P24 P24_c01.jpg scan_box=319,1978,829,2104 size=700x173 on=page.jpg
2026-12-02 09:40:24 UTC  CROP  P25 P25_c01.jpg scan_box=30,1813,420,1963 size=700x269
2026-12-02 09:40:24 UTC  CROP  P25 P25_c02.jpg scan_box=159,1993,547,2123 size=700x235
2026-12-02 09:44:26 UTC  CROP  P25 P25_c03.jpg scan_box=30,1993,597,2123 size=700x160 on=page.jpg
2026-12-02 09:44:27 UTC  READINGS  places=21 letters=41 seen_sha256=fc8db1f2cf2534efe9c167781df79f4622312f2d9181a04bdca4d8e2a7e3dd3c
2026-12-02 09:50:23 UTC  APPLY  places=21 changed=12 page_sha256=97dad1960d9aced233108a72ccb13b324e38c0244d9ae599e0f9f70010b79b13 answers_sha256=d019c40c83333a46b3d6de808de557b3677581f5020852289de10e0782c97aba unknown_commands=0
2026-12-02 09:50:23 UTC  DONE  all conditions hold
2026-12-02 11:22:43 UTC  DONE  all conditions hold
```
