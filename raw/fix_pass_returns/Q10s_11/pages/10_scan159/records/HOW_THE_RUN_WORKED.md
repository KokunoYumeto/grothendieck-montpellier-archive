# How the run worked: Q10s_11_10_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_11_10_159

Page: cote 10, scan 159. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:21 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=17
2026-12-02 16:22:58 UTC  CROP  P01 P01_c01.jpg scan_box=620,30,832,114 size=700x277
2026-12-02 16:22:59 UTC  CROP  P04 P04_c01.jpg scan_box=731,346,1195,420 size=700x112
2026-12-02 16:22:59 UTC  CROP  P07 P07_c01.jpg scan_box=1500,767,1670,835 size=700x280
2026-12-02 16:22:59 UTC  CROP  P08 P08_c01.jpg scan_box=1358,856,1592,916 size=700x179
2026-12-02 16:22:59 UTC  CROP  P09 P09_c01.jpg scan_box=1066,898,1633,958 size=700x74
2026-12-02 16:22:59 UTC  CROP  P10 P10_c01.jpg scan_box=699,1034,899,1115 size=700x284
2026-12-02 16:22:59 UTC  CROP  P11 P11_c01.jpg scan_box=1084,1005,1626,1112 size=700x138
2026-12-02 16:22:59 UTC  CROP  P11 P11_c02.jpg scan_box=649,1142,1442,1232 size=700x79
2026-12-02 16:23:00 UTC  CROP  P12 P12_c01.jpg scan_box=463,1412,1133,1534 size=700x127
2026-12-02 16:23:00 UTC  CROP  P13 P13_c01.jpg scan_box=646,1540,1093,1591 size=700x80
2026-12-02 16:23:00 UTC  CROP  P14 P14_c01.jpg scan_box=475,1710,1069,1759 size=700x58
2026-12-02 16:23:00 UTC  CROP  P16 P16_c01.jpg scan_box=531,1903,1065,1969 size=700x87
2026-12-02 16:23:00 UTC  CROP  P17 P17_c01.jpg scan_box=518,1969,687,2035 size=700x273
2026-12-02 16:23:00 UTC  CROP  P18 P18_c01.jpg scan_box=19,2052,203,2152 size=700x380 on=page.jpg
2026-12-02 16:23:01 UTC  CROP  P19 P19_c01.jpg scan_box=74,1135,480,1597 size=615x700
2026-12-02 16:23:01 UTC  CROP  P19 P19_c02.jpg scan_box=74,1529,519,1921 size=700x617
2026-12-02 16:24:27 UTC  READINGS  places=14 letters=16 seen_sha256=8fb26beeb5826ce37a09d675c1be755483e392b2e023b25dcac785ef9063bdc3
2026-12-02 16:25:36 UTC  CROP  X01 X01_c01.jpg scan_box=1015,1684,1113,1748 size=700x457 on=G05
2026-12-02 16:29:22 UTC  APPLY  places=14 changed=7 page_sha256=588181dae615eb18b1f767f3300da264447e8ecae3353be6efac26a6788669cb answers_sha256=cbdc48e357150cdfc5c2759724eb2512b564ff303c0a3525149a79dda4bf2d22 unknown_commands=0
2026-12-02 16:29:22 UTC  DONE  all conditions hold
2026-12-02 16:30:11 UTC  DONE  all conditions hold
```
