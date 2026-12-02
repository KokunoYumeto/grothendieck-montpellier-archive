# How the run worked: Q91_01_91_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_01_91_005

Page: cote 91, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:44 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=29
2026-12-02 12:50:43 UTC  CROP  P03 P03_c01.jpg scan_box=991,39,1120,139 size=700x543
2026-12-02 12:50:43 UTC  CROP  P04 P04_c01.jpg scan_box=808,150,1423,239 size=700x101
2026-12-02 12:50:43 UTC  CROP  P06 P06_c01.jpg scan_box=1128,409,1669,502 size=700x120
2026-12-02 12:50:44 UTC  CROP  P07 P07_c01.jpg scan_box=945,575,1180,634 size=700x176
2026-12-02 12:50:44 UTC  CROP  P09 P09_c01.jpg scan_box=110,628,269,728 size=700x440
2026-12-02 12:50:45 UTC  CROP  P11 P11_c01.jpg scan_box=570,808,654,868 size=700x500
2026-12-02 12:50:45 UTC  CROP  P12 P12_c01.jpg scan_box=1100,794,1297,866 size=700x256
2026-12-02 12:50:45 UTC  CROP  P13 P13_c01.jpg scan_box=906,910,1128,991 size=700x255
2026-12-02 12:50:45 UTC  CROP  P15 P15_c01.jpg scan_box=1263,1346,1635,1488 size=700x267
2026-12-02 12:50:46 UTC  CROP  P23 P23_c01.jpg scan_box=1066,1668,1181,1732 size=700x390
2026-12-02 12:50:46 UTC  CROP  P24 P24_c01.jpg scan_box=335,1755,707,1864 size=700x205
2026-12-02 12:50:46 UTC  CROP  P25 P25_c01.jpg scan_box=768,1896,878,1969 size=700x465
2026-12-02 12:50:47 UTC  CROP  P28 P28_c01.jpg scan_box=364,2072,527,2137 size=700x279
2026-12-02 12:50:47 UTC  CROP  P29 P29_c01.jpg scan_box=622,2060,945,2159 size=700x215
2026-12-02 12:52:12 UTC  CROP  P30 P30_c01.jpg scan_box=15,252,229,619 size=408x700 on=page.jpg
2026-12-02 12:52:13 UTC  CROP  P31 P31_c01.jpg scan_box=45,15,130,184 size=352x700 on=page.jpg
2026-12-02 12:52:13 UTC  CROP  P33 P33_c01.jpg scan_box=22,1043,145,1132 size=700x507 on=page.jpg
2026-12-02 12:52:13 UTC  CROP  P34 P34_c01.jpg scan_box=19,1594,130,1739 size=536x700 on=page.jpg
2026-12-02 12:52:13 UTC  CROP  P35 P35_c01.jpg scan_box=15,1995,164,2156 size=648x700 on=page.jpg
2026-12-02 12:52:13 UTC  CROP  P17 P17_c01.jpg scan_box=1108,1503,1343,1575 size=700x214
2026-12-02 12:52:14 UTC  CROP  P20 P20_c01.jpg scan_box=1509,1583,1615,1640 size=700x376
2026-12-02 12:52:14 UTC  CROP  P02 P02_c01.jpg scan_box=390,57,450,168 size=378x700
2026-12-02 12:53:46 UTC  READINGS  places=23 letters=45 seen_sha256=60a8356636217330c58e2f0399081d88cc82152c6444a7837b1ec80b266cfbf0
2026-12-02 12:57:42 UTC  CROP  P31 P31_c02.jpg scan_box=22,1043,145,1132 size=700x507 on=page.jpg
2026-12-02 12:57:42 UTC  CROP  P34 P34_c02.jpg scan_box=15,1995,164,2156 size=648x700 on=page.jpg
2026-12-02 12:57:43 UTC  CROP  P29 P29_c02.jpg scan_box=724,2067,854,2117 size=700x269
2026-12-02 12:57:43 UTC  CROP  X01 X01_c01.jpg scan_box=1260,1340,1640,1493 size=700x282 on=G04
2026-12-02 13:00:20 UTC  APPLY  places=23 changed=12 page_sha256=aa8c83876f6b9261c0269b2c3d8df12abcfca91557022310ff66e734f0f8021a answers_sha256=32f3c5379126bdfd5079eff7dcad81902a83c17844daefe235be8a98ae3eacdf unknown_commands=0
2026-12-02 13:00:20 UTC  DONE  all conditions hold
2026-12-02 13:27:14 UTC  DONE  all conditions hold
```
