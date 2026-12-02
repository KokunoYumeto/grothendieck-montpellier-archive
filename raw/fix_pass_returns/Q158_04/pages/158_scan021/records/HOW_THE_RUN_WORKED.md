# How the run worked: Q158_04_158_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_04_158_021

Page: cote 158, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:35 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=16
2026-12-02 12:41:30 UTC  CROP  P01 P01_c01.jpg scan_box=238,62,498,134 size=700x194
2026-12-02 12:41:30 UTC  CROP  P03 P03_c01.jpg scan_box=670,17,825,107 size=700x406
2026-12-02 12:41:31 UTC  CROP  P05 P05_c01.jpg scan_box=1151,18,1540,126 size=700x194
2026-12-02 12:41:32 UTC  CROP  P07 P07_c01.jpg scan_box=437,202,563,303 size=700x561
2026-12-02 12:41:32 UTC  CROP  P08 P08_c01.jpg scan_box=392,505,846,784 size=700x430
2026-12-02 12:41:33 UTC  CROP  P09 P09_c01.jpg scan_box=253,818,958,962 size=700x143 on=G03
2026-12-02 12:41:33 UTC  CROP  P10 P10_c01.jpg scan_box=645,971,1066,1130 size=700x264 on=G04
2026-12-02 12:41:34 UTC  CROP  P11 P11_c01.jpg scan_box=1063,984,1344,1158 size=700x433 on=G04
2026-12-02 12:41:35 UTC  CROP  P12 P12_c01.jpg scan_box=871,1139,1088,1244 size=700x339 on=G04
2026-12-02 12:41:35 UTC  CROP  P13 P13_c01.jpg scan_box=837,1261,1542,1386 size=700x124 on=G04
2026-12-02 12:41:36 UTC  CROP  P14 P14_c01.jpg scan_box=584,1560,738,1675 size=700x523
2026-12-02 12:41:37 UTC  CROP  P15 P15_c01.jpg scan_box=251,1761,401,1865 size=700x485 on=G05
2026-12-02 12:41:38 UTC  CROP  P16 P16_c01.jpg scan_box=766,1714,1266,1824 size=700x154
2026-12-02 12:41:39 UTC  CROP  P17 P17_c01.jpg scan_box=1119,512,1664,734 size=700x285 on=G03
2026-12-02 12:41:39 UTC  CROP  P17 P17_c02.jpg scan_box=1142,742,1663,925 size=700x246 on=G03
2026-12-02 12:41:40 UTC  CROP  P18 P18_c01.jpg scan_box=26,992,336,1271 size=700x630 on=G04
2026-12-02 12:42:35 UTC  READINGS  places=15 letters=28 seen_sha256=48aa1417321cf7da1d2e29d37d60fe848736e8bb874aa016c5c52075b51d869e
2026-12-02 12:43:49 UTC  CROP  P14 P14_c02.jpg scan_box=778,1554,971,1664 size=700x399
2026-12-02 12:43:49 UTC  CROP  P17 P17_c03.jpg scan_box=1313,791,1476,855 size=700x275 on=G03
2026-12-02 12:43:50 UTC  CROP  P18 P18_c02.jpg scan_box=20,1135,259,1374 size=700x700 on=G04
2026-12-02 12:43:50 UTC  CROP  P16 P16_c02.jpg scan_box=668,1697,1188,1839 size=700x191
2026-12-02 12:45:31 UTC  APPLY  places=15 changed=4 page_sha256=cf1e9b40f456b752594a6127eb9ce09dcae15ff577ff0d9126a82b0ad71f6901 answers_sha256=1f489383311fbb53ad40b9e1e1bf97e707a6b3c7f41947a4f541b2d557fbb9e7 unknown_commands=0
2026-12-02 12:45:32 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
