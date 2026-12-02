# How the run worked: Q58_08_58_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_08_58_015

Page: cote 58, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:03 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=28
2026-12-02 08:30:07 UTC  CROP  P01 P01_c01.jpg scan_box=729,70,946,147 size=700x248
2026-12-02 08:30:08 UTC  CROP  P04 P04_c01.jpg scan_box=1034,166,1299,234 size=700x180
2026-12-02 08:30:08 UTC  CROP  P05 P05_c01.jpg scan_box=1347,174,1611,244 size=700x186
2026-12-02 08:30:08 UTC  CROP  P06 P06_c01.jpg scan_box=561,225,867,314 size=700x204
2026-12-02 08:30:08 UTC  CROP  P07 P07_c01.jpg scan_box=922,255,1111,327 size=700x267
2026-12-02 08:30:08 UTC  CROP  P08 P08_c01.jpg scan_box=926,665,1593,835 size=700x178
2026-12-02 08:30:08 UTC  CROP  P08 P08_c02.jpg scan_box=412,879,1065,1010 size=700x140
2026-12-02 08:30:08 UTC  CROP  P09 P09_c01.jpg scan_box=1358,1024,1572,1083 size=700x193
2026-12-02 08:30:09 UTC  CROP  P10 P10_c01.jpg scan_box=470,1121,645,1194 size=700x292
2026-12-02 08:30:09 UTC  CROP  P13 P13_c01.jpg scan_box=671,1163,1263,1238 size=700x89
2026-12-02 08:30:09 UTC  CROP  P14 P14_c01.jpg scan_box=1066,1215,1410,1297 size=700x167
2026-12-02 08:30:09 UTC  CROP  P15 P15_c01.jpg scan_box=1359,1218,1603,1285 size=700x192
2026-12-02 08:30:09 UTC  CROP  P17 P17_c01.jpg scan_box=1117,1275,1460,1337 size=700x127
2026-12-02 08:30:09 UTC  CROP  P18 P18_c01.jpg scan_box=446,1330,1007,1397 size=700x84
2026-12-02 08:30:09 UTC  CROP  P19 P19_c01.jpg scan_box=500,1352,718,1402 size=700x161
2026-12-02 08:30:10 UTC  CROP  P20 P20_c01.jpg scan_box=1203,1404,1653,1500 size=700x149
2026-12-02 08:30:10 UTC  CROP  P20 P20_c02.jpg scan_box=493,1570,931,1732 size=700x259
2026-12-02 08:30:10 UTC  CROP  P21 P21_c01.jpg scan_box=1103,1742,1233,1811 size=700x372
2026-12-02 08:30:10 UTC  CROP  P22 P22_c01.jpg scan_box=1325,1742,1421,1817 size=700x547
2026-12-02 08:30:10 UTC  CROP  P23 P23_c01.jpg scan_box=980,1812,1068,1888 size=700x605
2026-12-02 08:30:10 UTC  CROP  P24 P24_c01.jpg scan_box=1233,1839,1530,1964 size=700x295
2026-12-02 08:30:11 UTC  CROP  P27 P27_c01.jpg scan_box=788,2032,1154,2096 size=700x122
2026-12-02 08:30:11 UTC  CROP  P28 P28_c01.jpg scan_box=565,2090,1118,2136 size=700x58
2026-12-02 08:30:11 UTC  CROP  P29 P29_c01.jpg scan_box=166,1265,634,1340 size=700x112 on=G03
2026-12-02 08:31:18 UTC  READINGS  places=22 letters=43 seen_sha256=12651b11aed6ecd4dc216a6abf56db95e2db3d93ba515d859c399218a05e610c
2026-12-02 08:34:18 UTC  APPLY  places=22 changed=6 page_sha256=ac763df5887c8245a72f730308de5479bd79027c4f44af9a55412a64ff595e78 answers_sha256=a9ca9c7362d63ed131ea060e409bf2de9e0dd365732b70ea02e7a933004620c5 unknown_commands=0
2026-12-02 08:34:18 UTC  DONE  all conditions hold
2026-12-02 09:01:24 UTC  DONE  all conditions hold
```
