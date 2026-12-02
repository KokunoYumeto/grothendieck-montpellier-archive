# How the run worked: Q156x4s_08_156-4_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_08_156-4_068

Page: cote 156-4, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:15 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-02 15:37:47 UTC  CROP  P01 P01_c01.jpg scan_box=279,59,1242,144 size=700x62 on=page.jpg
2026-12-02 15:37:47 UTC  CROP  P02 P02_c01.jpg scan_box=334,293,658,368 size=700x162
2026-12-02 15:37:48 UTC  CROP  P03 P03_c01.jpg scan_box=941,277,1127,352 size=700x282
2026-12-02 15:37:48 UTC  CROP  P04 P04_c01.jpg scan_box=506,383,907,467 size=700x147
2026-12-02 15:37:48 UTC  CROP  P05 P05_c01.jpg scan_box=1073,790,1312,903 size=700x331
2026-12-02 15:37:48 UTC  CROP  P06 P06_c01.jpg scan_box=339,930,638,1065 size=700x316
2026-12-02 15:37:48 UTC  CROP  P07 P07_c01.jpg scan_box=1449,891,1659,975 size=700x280
2026-12-02 15:37:48 UTC  CROP  P09 P09_c01.jpg scan_box=755,1427,856,1488 size=700x423
2026-12-02 15:37:48 UTC  CROP  P10 P10_c01.jpg scan_box=905,1399,1019,1487 size=700x540
2026-12-02 15:37:49 UTC  CROP  P11 P11_c01.jpg scan_box=964,1517,1349,1592 size=700x136
2026-12-02 15:37:49 UTC  CROP  P12 P12_c01.jpg scan_box=512,1572,851,1669 size=700x200
2026-12-02 15:37:49 UTC  CROP  P13 P13_c01.jpg scan_box=1169,1562,1254,1637 size=700x618
2026-12-02 15:37:49 UTC  CROP  P15 P15_c01.jpg scan_box=998,1648,1183,1735 size=700x329
2026-12-02 15:37:49 UTC  CROP  P16 P16_c01.jpg scan_box=1276,1628,1395,1719 size=700x535
2026-12-02 15:37:49 UTC  CROP  P17 P17_c01.jpg scan_box=433,1741,549,1820 size=700x477
2026-12-02 15:37:50 UTC  CROP  P18 P18_c01.jpg scan_box=532,1813,1106,1890 size=700x94
2026-12-02 15:37:50 UTC  CROP  P20 P20_c01.jpg scan_box=1103,1967,1342,2044 size=700x226
2026-12-02 15:39:33 UTC  READINGS  places=18 letters=23 seen_sha256=8782a8ba64ce3d7979a5684aafd9e5413eeaceba1d0c7b2f61149255558b4920
2026-12-02 15:40:42 UTC  CROP  P10 P10_c02.jpg scan_box=907,1392,1250,1487 size=700x194
2026-12-02 15:40:42 UTC  CROP  P14 P14_c01.jpg scan_box=316,1654,630,1746 size=700x205 on=G04
2026-12-02 15:40:42 UTC  CROP  X01 X01_c01.jpg scan_box=520,1024,835,1121 size=700x216 on=G03
2026-12-02 15:43:02 UTC  APPLY  places=18 changed=15 page_sha256=1ecb2905fb07dabee40b91a181e73747cb503006f82e8bfdf921bf122a0a743e answers_sha256=14bf6b1f694392f442f5a1624964370af707dcf89d6e01727b8bf23c1c1108cb unknown_commands=0
2026-12-02 15:43:02 UTC  DONE  all conditions hold
```
