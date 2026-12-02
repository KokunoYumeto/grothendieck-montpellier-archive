# How the run worked: Q118_06_118_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_06_118_024

Page: cote 118, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 10:08:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:28 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=26
2026-12-02 09:37:22 UTC  CROP  P01 P01_c01.jpg scan_box=245,74,346,279 size=345x700
2026-12-02 09:37:22 UTC  CROP  P03 P03_c01.jpg scan_box=1211,159,1332,253 size=700x544
2026-12-02 09:37:22 UTC  CROP  P05 P05_c01.jpg scan_box=758,290,866,369 size=700x512
2026-12-02 09:37:23 UTC  CROP  P06 P06_c01.jpg scan_box=628,414,683,483 size=558x700
2026-12-02 09:37:23 UTC  CROP  P09 P09_c01.jpg scan_box=268,696,552,858 size=700x399
2026-12-02 09:37:23 UTC  CROP  P10 P10_c01.jpg scan_box=866,734,1187,894 size=700x349
2026-12-02 09:37:23 UTC  CROP  P11 P11_c01.jpg scan_box=836,895,1000,1041 size=700x623
2026-12-02 09:37:23 UTC  CROP  P12 P12_c01.jpg scan_box=253,1273,380,1363 size=700x496
2026-12-02 09:37:23 UTC  CROP  P13 P13_c01.jpg scan_box=661,1236,817,1375 size=700x624
2026-12-02 09:37:24 UTC  CROP  P14 P14_c01.jpg scan_box=827,1210,1185,1507 size=700x581
2026-12-02 09:37:24 UTC  CROP  P15 P15_c01.jpg scan_box=1298,1133,1542,1238 size=700x301
2026-12-02 09:37:24 UTC  CROP  P16 P16_c01.jpg scan_box=769,1501,1021,1734 size=700x647
2026-12-02 09:37:24 UTC  CROP  P18 P18_c01.jpg scan_box=1639,1533,1763,1653 size=700x677
2026-12-02 09:37:24 UTC  CROP  P19 P19_c01.jpg scan_box=860,1771,1008,1845 size=700x350
2026-12-02 09:37:24 UTC  CROP  P20 P20_c01.jpg scan_box=1236,1759,1389,1819 size=700x275
2026-12-02 09:37:25 UTC  CROP  P21 P21_c01.jpg scan_box=1291,1709,1608,1801 size=700x203
2026-12-02 09:37:25 UTC  CROP  P22 P22_c01.jpg scan_box=681,1869,1098,1970 size=700x170
2026-12-02 09:37:25 UTC  CROP  P24 P24_c01.jpg scan_box=1215,1999,1426,2062 size=700x209
2026-12-02 09:37:25 UTC  CROP  P27 P27_c01.jpg scan_box=13,341,346,730 size=599x700 on=G02
2026-12-02 09:37:25 UTC  CROP  P29 P29_c01.jpg scan_box=43,705,230,1109 size=324x700 on=G02
2026-12-02 09:38:40 UTC  READINGS  places=23 letters=44 seen_sha256=5aa1e8aad841453915682f951f24fd07f39e07f57e8abdd324176e13a2087f89
2026-12-02 09:40:39 UTC  CROP  P01 P01_c02.jpg scan_box=700,8,850,96 size=700x411 on=page.jpg
2026-12-02 09:40:39 UTC  CROP  P27 P27_c02.jpg scan_box=247,78,305,150 size=564x700 on=G01
2026-12-02 09:41:23 UTC  CROP  P06 P06_c02.jpg scan_box=1203,1020,1288,1115 size=626x700 on=G03
2026-12-02 09:42:47 UTC  APPLY  places=23 changed=13 page_sha256=ed3ad307a53edb9f2e5c3ae2235032684b33d0cfda9de5c8fbeb6ec6e003fef8 answers_sha256=83e9a268775ea751e2ba8ea7a516feea270eae800812f893c7798adf4446c40e unknown_commands=0
2026-12-02 09:42:47 UTC  DONE  all conditions hold
2026-12-02 10:07:32 UTC  APPLY  places=23 changed=13 page_sha256=ed3ad307a53edb9f2e5c3ae2235032684b33d0cfda9de5c8fbeb6ec6e003fef8 answers_sha256=013c13068f81e18799523f0602f2ac038a821624514ba92d143982476e01d1e2 unknown_commands=0
2026-12-02 10:07:32 UTC  DONE  all conditions hold
2026-12-02 10:08:41 UTC  DONE  all conditions hold
```
