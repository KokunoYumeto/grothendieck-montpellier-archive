# How the run worked: Q58_06_58_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_06_58_030

Page: cote 58, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 11:22:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: X02 (none (G04 x1.00)), P22 (none (G05 x1.00)).

## The log

```
2026-12-02 09:50:24 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=32
2026-12-02 09:53:55 UTC  CROP  P01 P01_c01.jpg scan_box=197,45,347,155 size=700x513
2026-12-02 09:53:55 UTC  CROP  P02 P02_c01.jpg scan_box=692,183,743,248 size=549x700
2026-12-02 09:53:55 UTC  CROP  P03 P03_c01.jpg scan_box=1215,224,1361,285 size=700x292
2026-12-02 09:53:55 UTC  CROP  P04 P04_c01.jpg scan_box=861,256,1241,347 size=700x168
2026-12-02 09:53:55 UTC  CROP  P04 P04_c02.jpg scan_box=1223,236,1599,362 size=700x235
2026-12-02 09:53:55 UTC  CROP  P07 P07_c01.jpg scan_box=936,421,1289,519 size=700x194
2026-12-02 09:53:55 UTC  CROP  P09 P09_c01.jpg scan_box=1127,616,1385,681 size=700x176
2026-12-02 09:53:56 UTC  CROP  P12 P12_c01.jpg scan_box=1153,712,1306,778 size=700x302
2026-12-02 09:53:56 UTC  CROP  P13 P13_c01.jpg scan_box=557,805,966,867 size=700x106
2026-12-02 09:53:56 UTC  CROP  P14 P14_c01.jpg scan_box=340,878,630,950 size=700x174
2026-12-02 09:53:56 UTC  CROP  P15 P15_c01.jpg scan_box=358,958,665,1024 size=700x150
2026-12-02 09:53:56 UTC  CROP  P16 P16_c01.jpg scan_box=1401,927,1626,1014 size=700x271
2026-12-02 09:53:56 UTC  CROP  P16 P16_c02.jpg scan_box=437,1005,736,1087 size=700x192
2026-12-02 09:53:56 UTC  CROP  P17 P17_c01.jpg scan_box=1471,1004,1668,1120 size=700x412
2026-12-02 09:53:57 UTC  CROP  P18 P18_c01.jpg scan_box=700,1125,776,1188 size=700x580
2026-12-02 09:53:57 UTC  CROP  P19 P19_c01.jpg scan_box=349,1224,604,1295 size=700x195
2026-12-02 09:53:57 UTC  CROP  P20 P20_c01.jpg scan_box=950,1187,1082,1298 size=700x589
2026-12-02 09:53:57 UTC  CROP  P21 P21_c01.jpg scan_box=1086,1360,1440,1458 size=700x194
2026-12-02 09:53:57 UTC  CROP  P24 P24_c01.jpg scan_box=295,1637,859,1739 size=700x127
2026-12-02 09:53:57 UTC  CROP  P25 P25_c01.jpg scan_box=406,1708,933,1856 size=700x197
2026-12-02 09:53:57 UTC  CROP  P25 P25_c02.jpg scan_box=874,1725,1440,1867 size=700x176
2026-12-02 09:53:58 UTC  CROP  P26 P26_c01.jpg scan_box=1076,1789,1533,1904 size=700x176
2026-12-02 09:53:58 UTC  CROP  P27 P27_c01.jpg scan_box=1033,1861,1159,1943 size=700x456
2026-12-02 09:53:58 UTC  CROP  P29 P29_c01.jpg scan_box=688,1931,919,2008 size=700x233
2026-12-02 09:53:58 UTC  CROP  P29 P29_c02.jpg scan_box=843,1917,1611,2015 size=700x89
2026-12-02 09:53:58 UTC  CROP  P30 P30_c01.jpg scan_box=442,2015,1174,2090 size=700x72
2026-12-02 09:53:58 UTC  CROP  P34 P34_c01.jpg scan_box=22,1639,435,1880 size=700x408 on=page.jpg
2026-12-02 09:58:28 UTC  CROP  P34 P34_c02.jpg scan_box=25,1756,456,1937 size=700x294 on=G06
2026-12-02 09:58:29 UTC  READINGS  places=27 letters=51 seen_sha256=c4198ea16659a50cf5d0aa4577d8f35eca360caa4b118317a35be16b4df0a991
2026-12-02 10:09:28 UTC  CROP  X01 X01_c01.jpg scan_box=370,1277,758,1382 size=700x189 on=G05
2026-12-02 10:32:22 UTC  APPLY  places=27 changed=21 page_sha256=9e55660aa60ef5f89ef9f05893a8b3a6066ddf90af55dd63e14f858b4e0d9ca4 answers_sha256=7801e7fbe711b3d67cb54f0e874f724aebd90b9d72882a5d0bec59edfa19ddf5 unknown_commands=0
2026-12-02 10:32:22 UTC  DONE  all conditions hold
2026-12-02 11:22:42 UTC  DONE  all conditions hold
2026-12-02 11:22:43 UTC  DONE  all conditions hold
```
