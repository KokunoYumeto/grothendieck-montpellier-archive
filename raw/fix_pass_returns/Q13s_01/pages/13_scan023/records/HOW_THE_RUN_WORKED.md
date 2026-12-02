# How the run worked: Q13s_01_13_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13s_01_13_023

Page: cote 13, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:43 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=27
2026-12-02 15:51:01 UTC  CROP  P01 P01_c01.jpg scan_box=1386,123,1643,229 size=700x289
2026-12-02 15:51:02 UTC  CROP  P01 P01_c02.jpg scan_box=367,202,867,315 size=700x158
2026-12-02 15:51:02 UTC  CROP  P05 P05_c01.jpg scan_box=1337,658,1651,749 size=700x203
2026-12-02 15:51:03 UTC  CROP  P07 P07_c01.jpg scan_box=832,828,1003,901 size=700x299
2026-12-02 15:51:03 UTC  CROP  P11 P11_c01.jpg scan_box=979,1086,1090,1182 size=700x605
2026-12-02 15:51:04 UTC  CROP  P12 P12_c01.jpg scan_box=1149,1100,1347,1169 size=700x244
2026-12-02 15:51:04 UTC  CROP  P13 P13_c01.jpg scan_box=830,1194,1024,1259 size=700x235
2026-12-02 15:51:04 UTC  CROP  P15 P15_c01.jpg scan_box=1281,1250,1478,1348 size=700x348
2026-12-02 15:51:05 UTC  CROP  P16 P16_c01.jpg scan_box=617,1429,1070,1510 size=700x125
2026-12-02 15:51:05 UTC  CROP  P17 P17_c01.jpg scan_box=307,1554,384,1611 size=700x518
2026-12-02 15:51:06 UTC  CROP  P18 P18_c01.jpg scan_box=506,1532,917,1635 size=700x175
2026-12-02 15:51:06 UTC  CROP  P18 P18_c02.jpg scan_box=999,1529,1208,1625 size=700x322
2026-12-02 15:51:06 UTC  CROP  P19 P19_c01.jpg scan_box=494,1642,848,1724 size=700x162
2026-12-02 15:51:07 UTC  CROP  P19 P19_c02.jpg scan_box=894,1621,1116,1701 size=700x252
2026-12-02 15:51:07 UTC  CROP  P21 P21_c01.jpg scan_box=263,1896,529,1991 size=700x250
2026-12-02 15:51:08 UTC  CROP  P23 P23_c01.jpg scan_box=543,1957,847,2046 size=700x205
2026-12-02 15:51:08 UTC  CROP  P27 P27_c01.jpg scan_box=1374,1988,1630,2085 size=700x265
2026-12-02 15:51:09 UTC  CROP  P28 P28_c01.jpg scan_box=51,185,230,330 size=700x567 on=G01
2026-12-02 15:51:09 UTC  CROP  P29 P29_c01.jpg scan_box=1122,410,1665,505 size=700x122 on=G01
2026-12-02 15:52:18 UTC  READINGS  places=16 letters=17 seen_sha256=7d4981346448c01e5817b189ac4099bc770e71b6b520fb9ba7687025ea19f019
2026-12-02 15:53:06 UTC  CROP  P29 P29_c02.jpg scan_box=1135,450,1427,499 size=700x117 on=G01
2026-12-02 15:56:15 UTC  APPLY  places=16 changed=11 page_sha256=95caf8dc0f56e713b11fa81e0d40cf12f0c1af9aeaaeaf9f87be4224140e8609 answers_sha256=5ed15ac1062ac2f904ea163a59bd801c1a35c3e1fd40159defec54e4a05c9b15 unknown_commands=0
2026-12-02 15:56:15 UTC  DONE  all conditions hold
```
