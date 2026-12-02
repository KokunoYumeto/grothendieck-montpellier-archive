# How the run worked: Q161x2_11_161-2_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_11_161-2_094

Page: cote 161-2, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:35 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=28
2026-12-02 08:28:45 UTC  CROP  P01 P01_c01.jpg scan_box=753,174,1257,264 size=700x125
2026-12-02 08:28:45 UTC  CROP  P02 P02_c01.jpg scan_box=753,270,1104,337 size=700x134
2026-12-02 08:28:45 UTC  CROP  P04 P04_c01.jpg scan_box=573,399,948,474 size=700x140
2026-12-02 08:28:46 UTC  CROP  P07 P07_c01.jpg scan_box=686,539,1010,612 size=700x158
2026-12-02 08:28:46 UTC  CROP  P08 P08_c01.jpg scan_box=1074,541,1284,604 size=700x210
2026-12-02 08:28:46 UTC  CROP  P09 P09_c01.jpg scan_box=878,593,1153,676 size=700x211
2026-12-02 08:28:46 UTC  CROP  P10 P10_c01.jpg scan_box=1282,598,1664,693 size=700x174
2026-12-02 08:28:46 UTC  CROP  P11 P11_c01.jpg scan_box=206,878,493,946 size=700x166
2026-12-02 08:28:46 UTC  CROP  P12 P12_c01.jpg scan_box=971,866,1255,947 size=700x200
2026-12-02 08:28:46 UTC  CROP  P13 P13_c01.jpg scan_box=417,946,593,1031 size=700x338
2026-12-02 08:28:47 UTC  CROP  P14 P14_c01.jpg scan_box=880,946,1097,1027 size=700x261
2026-12-02 08:28:47 UTC  CROP  P16 P16_c01.jpg scan_box=815,1024,1060,1102 size=700x223
2026-12-02 08:28:47 UTC  CROP  P17 P17_c01.jpg scan_box=224,1152,518,1231 size=700x188
2026-12-02 08:28:47 UTC  CROP  P17 P17_c02.jpg scan_box=620,1147,990,1220 size=700x138
2026-12-02 08:28:47 UTC  CROP  P18 P18_c01.jpg scan_box=1053,1147,1359,1215 size=700x156
2026-12-02 08:28:47 UTC  CROP  P19 P19_c01.jpg scan_box=517,1211,975,1274 size=700x96
2026-12-02 08:28:47 UTC  CROP  P20 P20_c01.jpg scan_box=1157,1209,1664,1273 size=700x88
2026-12-02 08:29:34 UTC  CROP  P21 P21_c01.jpg scan_box=461,1365,1010,1444 size=700x101
2026-12-02 08:29:34 UTC  CROP  P22 P22_c01.jpg scan_box=767,1616,981,1672 size=700x183
2026-12-02 08:29:34 UTC  CROP  P24 P24_c01.jpg scan_box=301,1712,667,1819 size=700x205
2026-12-02 08:29:35 UTC  CROP  P27 P27_c01.jpg scan_box=571,1829,899,1923 size=700x201
2026-12-02 08:29:35 UTC  CROP  P27 P27_c02.jpg scan_box=723,1911,898,2028 size=700x468
2026-12-02 08:29:35 UTC  CROP  P28 P28_c01.jpg scan_box=277,1994,698,2131 size=700x228
2026-12-02 08:29:35 UTC  CROP  P15 P15_c01.jpg scan_box=203,1035,585,1083 size=700x88
2026-12-02 08:29:35 UTC  CROP  P19 P19_c02.jpg scan_box=1176,1130,1663,1219 size=700x128
2026-12-02 08:29:35 UTC  CROP  P16 P16_c02.jpg scan_box=1046,1015,1311,1084 size=700x182
2026-12-02 08:30:30 UTC  READINGS  places=24 letters=48 seen_sha256=1947f1f60c9d225c0f4f1343c7317423412cb52194ba477417f60e34fa209394
2026-12-02 08:31:49 UTC  CROP  P10 P10_c02.jpg scan_box=1452,604,1658,659 size=700x187
2026-12-02 08:31:49 UTC  CROP  P18 P18_c02.jpg scan_box=1179,1172,1550,1233 size=700x115
2026-12-02 08:31:49 UTC  CROP  X01 X01_c01.jpg scan_box=1385,1140,1659,1221 size=700x207 on=G04
2026-12-02 08:33:34 UTC  APPLY  places=24 changed=10 page_sha256=2a07c2cfd9b132e9ebe46152a0ae788ce15948aea17cf7bb9fc30021bac53e5d answers_sha256=7e1e92cd2a0cfca1b330db3f48a90507309f016b3da40fc2da1d4d498301b250 unknown_commands=0
2026-12-02 08:33:34 UTC  DONE  all conditions hold
2026-12-02 08:54:17 UTC  APPLY  places=24 changed=10 page_sha256=2a07c2cfd9b132e9ebe46152a0ae788ce15948aea17cf7bb9fc30021bac53e5d answers_sha256=8ce47333c7ff0c06ff4a86e6d772759aa8f1e6ccc06d5b8dce55760abb44bac9 unknown_commands=0
2026-12-02 08:54:17 UTC  DONE  all conditions hold
2026-12-02 08:55:46 UTC  DONE  all conditions hold
```
