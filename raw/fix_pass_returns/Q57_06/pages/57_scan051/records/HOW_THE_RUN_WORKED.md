# How the run worked: Q57_06_57_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_06_57_051

Page: cote 57, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 14:26:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:18:19 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=21
2026-12-03 14:20:14 UTC  CROP  P02 P02_c01.jpg scan_box=977,208,1087,274 size=700x420
2026-12-03 14:20:14 UTC  CROP  P03 P03_c01.jpg scan_box=1472,163,1591,272 size=700x641
2026-12-03 14:20:14 UTC  CROP  P04 P04_c01.jpg scan_box=1236,275,1440,356 size=700x278
2026-12-03 14:20:14 UTC  CROP  P05 P05_c01.jpg scan_box=1457,277,1559,355 size=700x535
2026-12-03 14:20:14 UTC  CROP  P06 P06_c01.jpg scan_box=1118,442,1213,521 size=700x582
2026-12-03 14:20:15 UTC  CROP  P07 P07_c01.jpg scan_box=559,512,705,608 size=700x460
2026-12-03 14:20:15 UTC  CROP  P09 P09_c01.jpg scan_box=1276,519,1662,628 size=700x198
2026-12-03 14:20:15 UTC  CROP  P10 P10_c01.jpg scan_box=1142,615,1534,696 size=700x145
2026-12-03 14:20:15 UTC  CROP  P11 P11_c01.jpg scan_box=819,792,1473,886 size=700x101
2026-12-03 14:20:15 UTC  CROP  P12 P12_c01.jpg scan_box=1191,990,1575,1278 size=700x525
2026-12-03 14:20:15 UTC  CROP  P13 P13_c01.jpg scan_box=1113,1502,1671,1623 size=700x152
2026-12-03 14:20:16 UTC  CROP  P15 P15_c01.jpg scan_box=1441,1819,1673,1918 size=700x299
2026-12-03 14:20:16 UTC  CROP  P18 P18_c01.jpg scan_box=980,1874,1310,1959 size=700x180 on=G05
2026-12-03 14:20:16 UTC  CROP  P19 P19_c01.jpg scan_box=1415,1902,1593,2001 size=700x389
2026-12-03 14:20:16 UTC  CROP  P20 P20_c01.jpg scan_box=427,2056,800,2132 size=700x143
2026-12-03 14:22:13 UTC  READINGS  places=15 letters=30 seen_sha256=ee236e7c42d2b4a29f83973b1331867314c753bb6300c09c42d48b98489bd168
2026-12-03 14:24:22 UTC  CROP  P02 P02_c02.jpg scan_box=862,196,1372,280 size=700x115
2026-12-03 14:24:22 UTC  CROP  P11 P11_c02.jpg scan_box=988,782,1271,874 size=700x228
2026-12-03 14:24:22 UTC  CROP  P20 P20_c02.jpg scan_box=559,2057,661,2131 size=700x508
2026-12-03 14:24:22 UTC  CROP  X01 X01_c01.jpg scan_box=761,276,875,345 size=700x424 on=G01
2026-12-03 14:24:23 UTC  CROP  X02 X02_c01.jpg scan_box=1230,1997,1326,2058 size=700x445 on=G05
2026-12-03 14:26:16 UTC  APPLY  places=15 changed=10 page_sha256=007962a9af0df65705f7c8107806623fa55270cb9bef6a67e37e15ad0613a0bf answers_sha256=967d412cdd00beaf011f696ad64667fe409d48d721adb0c4292d9145606c8a3b unknown_commands=0
2026-12-03 14:26:17 UTC  DONE  all conditions hold
```
