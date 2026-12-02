# How the run worked: Q76_10_76_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_10_76_056

Page: cote 76, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:03 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=26
2026-12-02 09:15:18 UTC  CROP  P05 P05_c01.jpg scan_box=449,487,861,619 size=700x224
2026-12-02 09:15:18 UTC  CROP  P05 P05_c02.jpg scan_box=1119,488,1573,598 size=700x170
2026-12-02 09:15:18 UTC  CROP  P06 P06_c01.jpg scan_box=318,597,711,675 size=700x139
2026-12-02 09:15:18 UTC  CROP  P07 P07_c01.jpg scan_box=1147,594,1266,659 size=700x382
2026-12-02 09:15:18 UTC  CROP  P09 P09_c01.jpg scan_box=1233,641,1328,706 size=700x479
2026-12-02 09:15:19 UTC  CROP  P10 P10_c01.jpg scan_box=1320,646,1520,698 size=700x182
2026-12-02 09:15:19 UTC  CROP  P11 P11_c01.jpg scan_box=567,1064,949,1135 size=700x130
2026-12-02 09:15:19 UTC  CROP  P12 P12_c01.jpg scan_box=417,1152,777,1237 size=700x165
2026-12-02 09:15:19 UTC  CROP  P13 P13_c01.jpg scan_box=304,1249,449,1334 size=700x410
2026-12-02 09:15:19 UTC  CROP  P15 P15_c01.jpg scan_box=822,1318,1014,1410 size=700x335
2026-12-02 09:15:19 UTC  CROP  P16 P16_c01.jpg scan_box=339,1525,557,1585 size=700x193
2026-12-02 09:15:20 UTC  CROP  P17 P17_c01.jpg scan_box=327,1606,417,1696 size=700x700
2026-12-02 09:15:20 UTC  CROP  P18 P18_c01.jpg scan_box=1294,1589,1402,1664 size=700x486
2026-12-02 09:15:20 UTC  CROP  P19 P19_c01.jpg scan_box=328,1697,819,1799 size=700x145
2026-12-02 09:15:20 UTC  CROP  P20 P20_c01.jpg scan_box=1166,1636,1526,1748 size=700x218
2026-12-02 09:15:20 UTC  CROP  P21 P21_c01.jpg scan_box=1137,1847,1513,1943 size=700x179
2026-12-02 09:15:21 UTC  CROP  P22 P22_c01.jpg scan_box=544,2054,676,2123 size=700x366
2026-12-02 09:15:21 UTC  CROP  P24 P24_c01.jpg scan_box=1229,2198,1481,2268 size=700x194
2026-12-02 09:15:21 UTC  CROP  P26 P26_c01.jpg scan_box=818,2260,1186,2331 size=700x135
2026-12-02 09:15:21 UTC  CROP  P04 P04_c01.jpg scan_box=1084,405,1363,476 size=700x178
2026-12-02 09:15:21 UTC  CROP  P14 P14_c01.jpg scan_box=580,1317,816,1412 size=700x282
2026-12-02 09:16:15 UTC  CROP  P09 P09_c02.jpg scan_box=1243,649,1375,698 size=700x260
2026-12-02 09:17:01 UTC  READINGS  places=21 letters=42 seen_sha256=fe27ff6e72c98f7923e9bc08b830cb34914d20dabd69afb72e25ff7534c81cd8
2026-12-02 09:18:39 UTC  APPLY  places=21 changed=7 page_sha256=b0f4915a60a2161b1c34e22c0c4b138e570ea1468c4bb450298d239111956489 answers_sha256=2d0209b03b4b9cad5b0c4bd31e608c6af518aedc08c3cba97e945880495e6152 unknown_commands=0
2026-12-02 09:18:39 UTC  DONE  all conditions hold
2026-12-02 09:53:43 UTC  DONE  all conditions hold
```
