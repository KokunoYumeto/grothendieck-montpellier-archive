# How the run worked: Q62_05_62_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_05_62_080

Page: cote 62, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:54:00 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=27
2026-12-02 09:56:03 UTC  CROP  P01 P01_c01.jpg scan_box=377,56,568,148 size=700x337
2026-12-02 09:56:03 UTC  CROP  P02 P02_c01.jpg scan_box=973,85,1064,155 size=700x538
2026-12-02 09:56:03 UTC  CROP  P03 P03_c01.jpg scan_box=1118,172,1184,264 size=502x700
2026-12-02 09:56:03 UTC  CROP  P05 P05_c01.jpg scan_box=377,301,670,379 size=700x186
2026-12-02 09:56:04 UTC  CROP  P06 P06_c01.jpg scan_box=828,317,986,378 size=700x270
2026-12-02 09:56:04 UTC  CROP  P07 P07_c01.jpg scan_box=1372,400,1639,469 size=700x181
2026-12-02 09:56:04 UTC  CROP  P11 P11_c01.jpg scan_box=1450,615,1564,699 size=700x516
2026-12-02 09:56:04 UTC  CROP  P12 P12_c01.jpg scan_box=772,832,1165,932 size=700x178
2026-12-02 09:56:04 UTC  CROP  P13 P13_c01.jpg scan_box=433,935,730,1000 size=700x153
2026-12-02 09:56:04 UTC  CROP  P14 P14_c01.jpg scan_box=746,932,849,1012 size=700x544
2026-12-02 09:56:05 UTC  CROP  P14 P14_c02.jpg scan_box=894,935,1142,1014 size=700x223
2026-12-02 09:56:05 UTC  CROP  P15 P15_c01.jpg scan_box=454,1072,541,1138 size=700x531
2026-12-02 09:56:05 UTC  CROP  P15 P15_c02.jpg scan_box=1114,1058,1225,1137 size=700x498
2026-12-02 09:56:59 UTC  CROP  P16 P16_c01.jpg scan_box=629,1142,1257,1226 size=700x94
2026-12-02 09:56:59 UTC  CROP  P17 P17_c01.jpg scan_box=1189,1215,1646,1298 size=700x127
2026-12-02 09:57:00 UTC  CROP  P18 P18_c01.jpg scan_box=560,1333,941,1465 size=700x243
2026-12-02 09:57:00 UTC  CROP  P20 P20_c01.jpg scan_box=832,1526,1045,1608 size=700x269
2026-12-02 09:57:00 UTC  CROP  P21 P21_c01.jpg scan_box=1473,1546,1581,1614 size=700x441
2026-12-02 09:57:00 UTC  CROP  P22 P22_c01.jpg scan_box=1025,1615,1164,1683 size=700x342
2026-12-02 09:57:00 UTC  CROP  P24 P24_c01.jpg scan_box=691,1829,845,1916 size=700x395
2026-12-02 09:57:00 UTC  CROP  P25 P25_c01.jpg scan_box=1460,1927,1657,2006 size=700x281
2026-12-02 09:57:01 UTC  CROP  P26 P26_c01.jpg scan_box=824,1983,1073,2068 size=700x239
2026-12-02 09:57:01 UTC  CROP  P27 P27_c01.jpg scan_box=1073,2035,1621,2119 size=700x107
2026-12-02 09:58:04 UTC  READINGS  places=22 letters=44 seen_sha256=eb214c4fe474c6cf95bd9a5c6ee2cd42d55a75dd5dcc62498cfc95a84efa29c3
2026-12-02 09:59:51 UTC  CROP  P01 P01_c02.jpg scan_box=728,72,883,147 size=700x339
2026-12-02 09:59:51 UTC  CROP  P20 P20_c02.jpg scan_box=535,1539,831,1622 size=700x196
2026-12-02 10:02:56 UTC  APPLY  places=22 changed=10 page_sha256=73870253f1ba680fa569858db1b91293f4339631e9d8c0df0935122614c332b0 answers_sha256=ec1e380d0830a3222d0b2c7f154216b8940f45bfd5c6eed69ef53a6165c0254b unknown_commands=0
2026-12-02 10:02:56 UTC  DONE  all conditions hold
2026-12-02 10:05:31 UTC  DONE  all conditions hold
2026-12-02 10:07:10 UTC  DONE  all conditions hold
```
