# How the run worked: Q80_04_80_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_04_80_027

Page: cote 80, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:06 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=25
2026-12-02 08:43:40 UTC  CROP  P03 P03_c01.jpg scan_box=1231,352,1539,424 size=700x164
2026-12-02 08:43:40 UTC  CROP  P04 P04_c01.jpg scan_box=896,457,986,528 size=700x552
2026-12-02 08:43:41 UTC  CROP  P06 P06_c01.jpg scan_box=708,565,802,669 size=633x700
2026-12-02 08:43:41 UTC  CROP  P07 P07_c01.jpg scan_box=1136,530,1241,660 size=565x700
2026-12-02 08:43:42 UTC  CROP  P08 P08_c01.jpg scan_box=544,670,721,756 size=700x340
2026-12-02 08:43:42 UTC  CROP  P09 P09_c01.jpg scan_box=1151,645,1336,728 size=700x314
2026-12-02 08:43:43 UTC  CROP  P10 P10_c01.jpg scan_box=975,730,1205,823 size=700x283
2026-12-02 08:43:43 UTC  CROP  P11 P11_c01.jpg scan_box=793,830,986,914 size=700x305
2026-12-02 08:43:43 UTC  CROP  P13 P13_c01.jpg scan_box=545,1067,860,1157 size=700x200
2026-12-02 08:43:44 UTC  CROP  P14 P14_c01.jpg scan_box=218,1210,509,1300 size=700x216
2026-12-02 08:43:44 UTC  CROP  P17 P17_c01.jpg scan_box=1372,1438,1543,1537 size=700x405
2026-12-02 08:43:45 UTC  CROP  P18 P18_c01.jpg scan_box=1156,1544,1405,1632 size=700x247
2026-12-02 08:43:45 UTC  CROP  P19 P19_c01.jpg scan_box=221,1787,737,1889 size=700x138
2026-12-02 08:43:45 UTC  CROP  P20 P20_c01.jpg scan_box=800,1761,991,1841 size=700x293
2026-12-02 08:43:46 UTC  CROP  P22 P22_c01.jpg scan_box=1296,1680,1648,1801 size=700x241
2026-12-02 08:43:46 UTC  CROP  P23 P23_c01.jpg scan_box=588,1815,821,1929 size=700x342
2026-12-02 08:43:47 UTC  CROP  P25 P25_c01.jpg scan_box=1563,1812,1637,1900 size=589x700
2026-12-02 08:43:47 UTC  CROP  P26 P26_c01.jpg scan_box=140,1611,213,1695 size=608x700
2026-12-02 08:43:47 UTC  CROP  P27 P27_c01.jpg scan_box=461,1719,543,1794 size=700x640
2026-12-02 08:43:48 UTC  CROP  P28 P28_c01.jpg scan_box=494,1578,546,1630 size=700x700
2026-12-02 08:43:48 UTC  CROP  P29 P29_c01.jpg scan_box=851,2082,1407,2241 size=700x200
2026-12-02 08:43:49 UTC  CROP  P30 P30_c01.jpg scan_box=308,1965,876,2142 size=700x218 on=G05
2026-12-02 08:45:49 UTC  CROP  P07 P07_c02.jpg scan_box=877,594,1123,695 size=700x287
2026-12-02 08:46:36 UTC  READINGS  places=22 letters=43 seen_sha256=4f4e766afb1684e6c2e5ae6491fd4562c71f6944114e7193477b9f17a1c72b3d
2026-12-02 08:49:01 UTC  CROP  P22 P22_c02.jpg scan_box=1388,1662,1467,1795 size=416x700
2026-12-02 08:50:52 UTC  APPLY  places=22 changed=13 page_sha256=fbfa5a760474418108f263e674970668ea203436e96c1d16f66419974aea7d61 answers_sha256=888f842d7b73ee22e619ed35a3d85df130ebcf3dea097c4559acfa64538a3005 unknown_commands=0
2026-12-02 08:50:52 UTC  DONE  all conditions hold
2026-12-02 09:03:58 UTC  APPLY  places=22 changed=13 page_sha256=fbfa5a760474418108f263e674970668ea203436e96c1d16f66419974aea7d61 answers_sha256=94cbb034520f20f8c75f10290adf0283cec2f7775b6976158f910c3a7ad646a5 unknown_commands=0
2026-12-02 09:03:58 UTC  DONE  all conditions hold
2026-12-02 09:05:48 UTC  DONE  all conditions hold
```
