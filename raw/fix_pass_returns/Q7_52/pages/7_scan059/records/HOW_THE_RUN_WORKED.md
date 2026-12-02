# How the run worked: Q7_52_7_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_52_7_059

Page: cote 7, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:52:01 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=24
2026-12-02 11:54:38 UTC  CROP  P01 P01_c01.jpg scan_box=235,85,353,161 size=700x451
2026-12-02 11:54:38 UTC  CROP  P02 P02_c01.jpg scan_box=243,360,357,427 size=700x411
2026-12-02 11:54:39 UTC  CROP  P03 P03_c01.jpg scan_box=725,295,841,353 size=700x350
2026-12-02 11:54:39 UTC  CROP  P05 P05_c01.jpg scan_box=857,381,1152,491 size=700x261
2026-12-02 11:54:39 UTC  CROP  P07 P07_c01.jpg scan_box=671,610,795,672 size=700x350
2026-12-02 11:54:40 UTC  CROP  P10 P10_c01.jpg scan_box=953,691,1593,800 size=700x119
2026-12-02 11:54:41 UTC  CROP  P12 P12_c01.jpg scan_box=1360,752,1635,843 size=700x232
2026-12-02 11:54:41 UTC  CROP  P14 P14_c01.jpg scan_box=608,990,680,1066 size=663x700
2026-12-02 11:54:41 UTC  CROP  P15 P15_c01.jpg scan_box=1154,1178,1336,1255 size=700x296
2026-12-02 11:54:42 UTC  CROP  P16 P16_c01.jpg scan_box=258,1381,315,1436 size=700x675
2026-12-02 11:54:43 UTC  CROP  P18 P18_c01.jpg scan_box=233,1438,795,1542 size=700x130
2026-12-02 11:54:43 UTC  CROP  P19 P19_c01.jpg scan_box=686,1651,903,1716 size=700x210
2026-12-02 11:54:43 UTC  CROP  P20 P20_c01.jpg scan_box=1005,1599,1288,1700 size=700x250
2026-12-02 11:54:44 UTC  CROP  P20 P20_c02.jpg scan_box=1273,1599,1564,1678 size=700x190
2026-12-02 11:54:44 UTC  CROP  P22 P22_c01.jpg scan_box=1337,1678,1590,1785 size=700x296
2026-12-02 11:54:44 UTC  CROP  P23 P23_c01.jpg scan_box=980,1795,1339,1890 size=700x185
2026-12-02 11:54:45 UTC  CROP  P25 P25_c01.jpg scan_box=11,541,260,1147 size=288x700
2026-12-02 11:54:45 UTC  CROP  P25 P25_c02.jpg scan_box=34,34,248,614 size=258x700
2026-12-02 11:54:46 UTC  CROP  P28 P28_c01.jpg scan_box=885,2008,1466,2131 size=700x148
2026-12-02 11:56:44 UTC  READINGS  places=17 letters=33 seen_sha256=ff06cb7fac66d2b992e1938f32c855e215b23887961cd1a77f91facae23fa751
2026-12-02 11:59:08 UTC  CROP  P28 P28_c02.jpg scan_box=156,522,263,1132 size=123x700
2026-12-02 11:59:08 UTC  CROP  P15 P15_c02.jpg scan_box=620,1093,954,1206 size=700x237
2026-12-02 12:01:54 UTC  APPLY  places=17 changed=7 page_sha256=300e87b3b18ede2009ece8dfe0dc242d5a55112c78ffb96c808604b05db7904e answers_sha256=29304f7a3a46c3025a0fd20b685861e347482c7c102a071a0e8a6b174d29e502 unknown_commands=0
2026-12-02 12:01:54 UTC  DONE  all conditions hold
2026-12-02 12:17:13 UTC  DONE  all conditions hold
```
