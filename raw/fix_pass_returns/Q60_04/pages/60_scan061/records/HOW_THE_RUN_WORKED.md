# How the run worked: Q60_04_60_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_04_60_061

Page: cote 60, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 5 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:43 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=20
2026-12-02 12:54:54 UTC  CROP  P01 P01_c01.jpg scan_box=202,213,363,340 size=700x552 on=page.jpg
2026-12-02 12:54:54 UTC  CROP  P02 P02_c01.jpg scan_box=862,226,1232,331 size=700x199
2026-12-02 12:54:54 UTC  CROP  P04 P04_c01.jpg scan_box=355,408,565,495 size=700x290
2026-12-02 12:54:55 UTC  CROP  P05 P05_c01.jpg scan_box=281,522,784,647 size=700x174
2026-12-02 12:54:55 UTC  CROP  P05 P05_c02.jpg scan_box=1018,536,1281,632 size=700x256
2026-12-02 12:54:55 UTC  CROP  P06 P06_c01.jpg scan_box=848,674,996,807 size=700x629
2026-12-02 12:54:55 UTC  CROP  P07 P07_c01.jpg scan_box=428,864,861,1001 size=700x221
2026-12-02 12:54:55 UTC  CROP  P07 P07_c02.jpg scan_box=1049,850,1535,995 size=700x209
2026-12-02 12:54:56 UTC  CROP  P08 P08_c01.jpg scan_box=563,1187,753,1327 size=700x516
2026-12-02 12:54:56 UTC  CROP  P08 P08_c02.jpg scan_box=921,1162,1266,1310 size=700x300
2026-12-02 12:56:00 UTC  CROP  P07 P07_c03.jpg scan_box=755,872,958,997 size=700x431
2026-12-02 12:56:00 UTC  CROP  P07 P07_c04.jpg scan_box=1372,868,1458,937 size=700x562
2026-12-02 12:56:01 UTC  CROP  P09 P09_c01.jpg scan_box=257,1442,559,1516 size=700x172
2026-12-02 12:56:01 UTC  CROP  P10 P10_c01.jpg scan_box=562,1457,902,1595 size=700x284
2026-12-02 12:56:01 UTC  CROP  P12 P12_c01.jpg scan_box=299,1606,362,1703 size=455x700
2026-12-02 12:56:02 UTC  CROP  P14 P14_c01.jpg scan_box=855,1551,1429,1636 size=700x104
2026-12-02 12:56:02 UTC  CROP  P15 P15_c01.jpg scan_box=449,1682,651,1784 size=700x353
2026-12-02 12:56:02 UTC  CROP  P15 P15_c02.jpg scan_box=697,1668,1129,1763 size=700x154
2026-12-02 12:56:03 UTC  CROP  P16 P16_c01.jpg scan_box=352,1726,1420,1845 size=700x78
2026-12-02 12:56:03 UTC  CROP  P17 P17_c01.jpg scan_box=413,1827,1427,1926 size=700x68
2026-12-02 12:56:03 UTC  CROP  P18 P18_c01.jpg scan_box=344,1932,586,2015 size=700x240
2026-12-02 12:56:04 UTC  CROP  P19 P19_c01.jpg scan_box=754,1928,932,2015 size=700x342
2026-12-02 12:56:04 UTC  CROP  P20 P20_c01.jpg scan_box=1146,1887,1444,1984 size=700x228
2026-12-02 12:58:00 UTC  READINGS  places=17 letters=29 seen_sha256=cf9b80aa1a772c505115b95b492222a7f8136af636f8e88f71168181a29ca39f
2026-12-02 13:01:13 UTC  APPLY  places=17 changed=16 page_sha256=fcb0e4f8027d1552a10dbcb7da158b8adeccac267caea2f2e2d5459248579b0a answers_sha256=eabb4d19e7fc2fee64c509e5e9aa1ba6bfc291a3511335b2ef281453f6c54ccd unknown_commands=0
2026-12-02 13:01:13 UTC  DONE  all conditions hold
2026-12-02 13:34:39 UTC  DONE  all conditions hold
```
