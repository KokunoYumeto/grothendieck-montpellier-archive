# How the run worked: Q14_15_14_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_15_14_107

Page: cote 14, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:14 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=15
2026-12-02 12:32:28 UTC  CROP  P01 P01_c01.jpg scan_box=297,285,616,368 size=700x182
2026-12-02 12:32:28 UTC  CROP  P01 P01_c02.jpg scan_box=961,283,1131,436 size=700x630
2026-12-02 12:32:28 UTC  CROP  P02 P02_c01.jpg scan_box=241,672,317,764 size=578x700 on=G02
2026-12-02 12:32:28 UTC  CROP  P03 P03_c01.jpg scan_box=396,659,850,761 size=700x157
2026-12-02 12:32:28 UTC  CROP  P03 P03_c02.jpg scan_box=942,661,1649,759 size=700x97
2026-12-02 12:32:29 UTC  CROP  P04 P04_c01.jpg scan_box=391,1008,886,1095 size=700x123
2026-12-02 12:32:29 UTC  CROP  P04 P04_c02.jpg scan_box=1109,1005,1262,1111 size=700x485
2026-12-02 12:32:29 UTC  CROP  P05 P05_c01.jpg scan_box=855,1260,1115,1322 size=700x167
2026-12-02 12:32:29 UTC  CROP  P06 P06_c01.jpg scan_box=1142,1261,1584,1328 size=700x106
2026-12-02 12:32:29 UTC  CROP  P07 P07_c01.jpg scan_box=531,1356,623,1401 size=700x342
2026-12-02 12:32:30 UTC  CROP  P08 P08_c01.jpg scan_box=722,1318,991,1384 size=700x172
2026-12-02 12:32:30 UTC  CROP  P09 P09_c01.jpg scan_box=1137,1314,1446,1365 size=700x116
2026-12-02 12:32:30 UTC  CROP  P10 P10_c01.jpg scan_box=1497,1319,1611,1363 size=700x270
2026-12-02 12:32:30 UTC  CROP  P11 P11_c01.jpg scan_box=842,1362,1165,1419 size=700x124
2026-12-02 12:32:30 UTC  CROP  P12 P12_c01.jpg scan_box=414,1610,736,1713 size=700x224
2026-12-02 12:32:31 UTC  CROP  P13 P13_c01.jpg scan_box=1016,1615,1580,1701 size=700x107
2026-12-02 12:32:31 UTC  CROP  P14 P14_c01.jpg scan_box=447,1818,634,1879 size=700x228
2026-12-02 12:32:31 UTC  CROP  P15 P15_c01.jpg scan_box=929,1948,993,2000 size=700x569
2026-12-02 12:32:31 UTC  CROP  P19 P19_c01.jpg scan_box=15,665,251,841 size=700x522
2026-12-02 12:32:31 UTC  CROP  P20 P20_c01.jpg scan_box=1176,833,1664,1027 size=700x278
2026-12-02 12:34:06 UTC  CROP  P09 P09_c02.jpg scan_box=1320,1320,1454,1363 size=700x225
2026-12-02 12:34:52 UTC  READINGS  places=17 letters=30 seen_sha256=c44b4327534067207bdf7c229f77653e12ae01a9049429d58ca545cc9bc1330f
2026-12-02 12:37:51 UTC  APPLY  places=17 changed=8 page_sha256=9cd5a0e82d28ee2614949c8f91d002006d79084078b4c299c95132ab03b39008 answers_sha256=696dbcd025a4adadc06fb70f79addfeface45b440a64770eeafa72f4d6872d58 unknown_commands=0
2026-12-02 12:37:51 UTC  DONE  all conditions hold
2026-12-02 12:56:34 UTC  APPLY  places=17 changed=8 page_sha256=9cd5a0e82d28ee2614949c8f91d002006d79084078b4c299c95132ab03b39008 answers_sha256=c543cbf44413b51349ae3d6aa9e167f077862e48120236b10266b192e8b008c1 unknown_commands=0
2026-12-02 12:56:35 UTC  DONE  all conditions hold
2026-12-02 12:58:55 UTC  DONE  all conditions hold
```
