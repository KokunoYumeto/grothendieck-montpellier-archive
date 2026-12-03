# How the run worked: Q29_21_29_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_21_29_149

Page: cote 29, scan 149. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:03 UTC  PLACES  places=23 pictures=5 his=1 placed_by_map=28
2026-12-03 12:11:19 UTC  CROP  P03 P03_c01.jpg scan_box=1195,240,1280,302 size=700x511
2026-12-03 12:11:19 UTC  CROP  P04 P04_c01.jpg scan_box=332,314,587,389 size=700x206
2026-12-03 12:11:19 UTC  CROP  P05 P05_c01.jpg scan_box=490,307,683,435 size=700x464
2026-12-03 12:11:19 UTC  CROP  P06 P06_c01.jpg scan_box=865,369,1009,443 size=700x360
2026-12-03 12:11:20 UTC  CROP  P07 P07_c01.jpg scan_box=1373,381,1588,461 size=700x260
2026-12-03 12:11:20 UTC  CROP  P08 P08_c01.jpg scan_box=228,428,865,486 size=700x64
2026-12-03 12:11:20 UTC  CROP  P11 P11_c01.jpg scan_box=967,706,1141,765 size=700x237
2026-12-03 12:11:20 UTC  CROP  P12 P12_c01.jpg scan_box=183,729,575,809 size=700x143
2026-12-03 12:11:20 UTC  CROP  P12 P12_c02.jpg scan_box=568,728,1044,798 size=700x103
2026-12-03 12:11:20 UTC  CROP  P14 P14_c01.jpg scan_box=483,832,859,923 size=700x169
2026-12-03 12:11:21 UTC  CROP  P15 P15_c01.jpg scan_box=908,853,1152,924 size=700x204
2026-12-03 12:11:21 UTC  CROP  P18 P18_c01.jpg scan_box=1322,941,1447,1022 size=700x454
2026-12-03 12:11:21 UTC  CROP  P19 P19_c01.jpg scan_box=1457,936,1656,1016 size=700x281
2026-12-03 12:11:21 UTC  CROP  P21 P21_c01.jpg scan_box=1091,1029,1544,1104 size=700x116
2026-12-03 12:11:21 UTC  CROP  P22 P22_c01.jpg scan_box=287,1185,670,1268 size=700x152
2026-12-03 12:11:21 UTC  CROP  P23 P23_c01.jpg scan_box=1168,1179,1651,1269 size=700x130
2026-12-03 12:11:21 UTC  CROP  P25 P25_c01.jpg scan_box=658,1263,925,1371 size=700x283
2026-12-03 12:11:22 UTC  CROP  P26 P26_c01.jpg scan_box=437,1542,795,1641 size=700x194
2026-12-03 12:11:22 UTC  CROP  P26 P26_c02.jpg scan_box=819,1535,1219,1639 size=700x182
2026-12-03 12:11:22 UTC  CROP  P27 P27_c01.jpg scan_box=658,1659,876,1739 size=700x257
2026-12-03 12:11:22 UTC  CROP  P28 P28_c01.jpg scan_box=1421,1647,1585,1723 size=700x324
2026-12-03 12:11:22 UTC  CROP  P29 P29_c01.jpg scan_box=11,942,233,1339 size=391x700 on=page.jpg
2026-12-03 12:12:51 UTC  READINGS  places=23 letters=42 seen_sha256=305a3f75afa077dd4373edfccf362405a5130eba81fad410ab1e1d27e43fc512
2026-12-03 12:14:41 UTC  CROP  P23 P23_c02.jpg scan_box=1554,1175,1664,1275 size=700x636 on=G04
2026-12-03 12:14:41 UTC  CROP  P30 P30_c01.jpg scan_box=22,1006,229,1331 size=446x700 on=page.jpg
2026-12-03 12:14:41 UTC  CROP  X01 X01_c01.jpg scan_box=202,157,360,226 size=700x306 on=G01
2026-12-03 12:18:51 UTC  APPLY  places=23 changed=7 page_sha256=8b61d5a24b0ab31792611c8f342fe7051b817f6bb5a309701ed0b0d0a1f0d920 answers_sha256=094b8b6b13e29dfd7308def631eb0c4c3378eec683f1a65c26ce7fb0bd87d88c unknown_commands=0
2026-12-03 12:18:51 UTC  DONE  all conditions hold
2026-12-03 12:20:37 UTC  DONE  all conditions hold
```
