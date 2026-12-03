# How the run worked: Q156x7_04_156-7_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_04_156-7_029

Page: cote 156-7, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 09:49:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:41:31 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=25
2026-12-03 09:42:35 UTC  CROP  P01 P01_c01.jpg scan_box=299,131,737,232 size=700x161
2026-12-03 09:42:36 UTC  CROP  P02 P02_c01.jpg scan_box=899,88,1332,207 size=700x192
2026-12-03 09:42:36 UTC  CROP  P03 P03_c01.jpg scan_box=327,230,959,317 size=700x96
2026-12-03 09:42:36 UTC  CROP  P04 P04_c01.jpg scan_box=384,294,1019,378 size=700x93
2026-12-03 09:42:36 UTC  CROP  P06 P06_c01.jpg scan_box=1334,321,1626,397 size=700x182
2026-12-03 09:42:36 UTC  CROP  P07 P07_c01.jpg scan_box=840,451,1114,598 size=700x376 on=G02
2026-12-03 09:42:36 UTC  CROP  P08 P08_c01.jpg scan_box=1478,447,1645,520 size=700x306 on=G02
2026-12-03 09:42:36 UTC  CROP  P09 P09_c01.jpg scan_box=342,588,946,719 size=700x152
2026-12-03 09:42:37 UTC  CROP  P09 P09_c02.jpg scan_box=428,773,706,852 size=700x199
2026-12-03 09:42:37 UTC  CROP  P10 P10_c01.jpg scan_box=682,1023,820,1081 size=700x294
2026-12-03 09:42:37 UTC  CROP  P11 P11_c01.jpg scan_box=314,1107,515,1196 size=700x310
2026-12-03 09:42:37 UTC  CROP  P12 P12_c01.jpg scan_box=662,1185,820,1264 size=700x350
2026-12-03 09:42:37 UTC  CROP  P13 P13_c01.jpg scan_box=1009,1446,1588,1581 size=700x163
2026-12-03 09:42:37 UTC  CROP  P13 P13_c02.jpg scan_box=321,1583,729,1681 size=700x168
2026-12-03 09:42:37 UTC  CROP  P14 P14_c01.jpg scan_box=1156,1711,1406,1818 size=700x300
2026-12-03 09:42:37 UTC  CROP  P15 P15_c01.jpg scan_box=1058,1939,1332,2015 size=700x194
2026-12-03 09:42:38 UTC  CROP  P16 P16_c01.jpg scan_box=1340,1926,1497,1990 size=700x285
2026-12-03 09:42:38 UTC  CROP  P17 P17_c01.jpg scan_box=330,2080,415,2149 size=700x568
2026-12-03 09:42:38 UTC  CROP  P19 P19_c01.jpg scan_box=992,2027,1233,2093 size=700x192
2026-12-03 09:42:38 UTC  CROP  P20 P20_c01.jpg scan_box=340,2139,428,2215 size=700x605
2026-12-03 09:42:38 UTC  CROP  P21 P21_c01.jpg scan_box=478,2114,690,2194 size=700x264
2026-12-03 09:44:02 UTC  READINGS  places=19 letters=37 seen_sha256=026c4bd2c6419275f302dc51dc9b057ef332380a7e698334e53eb18a40b24a0c
2026-12-03 09:49:43 UTC  APPLY  places=19 changed=8 page_sha256=0b327fd5d49aa4af4f40b141c5376d6d9ea641b5c1df575d448a88834675d69f answers_sha256=9d69fa3d506eeab9fcda8997b66e30de3264c4f9bee382740b4c0c941ebc7b56 unknown_commands=0
2026-12-03 09:49:44 UTC  DONE  all conditions hold
```
