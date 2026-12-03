# How the run worked: Q64_13_64_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_13_64_015

Page: cote 64, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:30:38 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=28
2026-12-03 14:31:59 UTC  CROP  P05 P05_c01.jpg scan_box=1145,277,1231,329 size=700x423
2026-12-03 14:31:59 UTC  CROP  P06 P06_c01.jpg scan_box=1224,298,1638,391 size=700x157
2026-12-03 14:31:59 UTC  CROP  P10 P10_c01.jpg scan_box=428,752,684,844 size=700x252
2026-12-03 14:32:00 UTC  CROP  P10 P10_c02.jpg scan_box=483,834,828,1027 size=700x392
2026-12-03 14:32:00 UTC  CROP  P10 P10_c03.jpg scan_box=891,758,1169,1026 size=700x675
2026-12-03 14:32:00 UTC  CROP  P12 P12_c01.jpg scan_box=813,1048,994,1142 size=700x364
2026-12-03 14:32:00 UTC  CROP  P13 P13_c01.jpg scan_box=1264,1040,1433,1121 size=700x336
2026-12-03 14:32:00 UTC  CROP  P16 P16_c01.jpg scan_box=1045,1289,1193,1355 size=700x312
2026-12-03 14:32:00 UTC  CROP  P20 P20_c01.jpg scan_box=510,1658,696,1745 size=700x327 on=G05
2026-12-03 14:32:00 UTC  CROP  P22 P22_c01.jpg scan_box=241,2000,473,2074 size=700x223
2026-12-03 14:32:01 UTC  CROP  P23 P23_c01.jpg scan_box=249,2080,477,2204 size=700x381
2026-12-03 14:32:01 UTC  CROP  P24 P24_c01.jpg scan_box=1183,2001,1383,2080 size=700x276
2026-12-03 14:32:01 UTC  CROP  P25 P25_c01.jpg scan_box=257,2190,510,2268 size=700x216
2026-12-03 14:32:01 UTC  CROP  P28 P28_c01.jpg scan_box=647,2225,1074,2355 size=700x213
2026-12-03 14:32:01 UTC  CROP  P29 P29_c01.jpg scan_box=19,915,431,1184 size=700x457
2026-12-03 14:33:43 UTC  READINGS  places=16 letters=32 seen_sha256=674a70910a6dc69bb4f67d93015ecb3241eec6a2f3bf155c9c98361c456b27e6
2026-12-03 14:35:41 UTC  CROP  X01 X01_c01.jpg scan_box=1272,1251,1649,1343 size=700x171 on=G04
2026-12-03 14:35:41 UTC  CROP  X02 X02_c01.jpg scan_box=1379,1356,1672,1443 size=700x208 on=G04
2026-12-03 14:35:41 UTC  CROP  P29 P29_c02.jpg scan_box=238,1012,300,1077 size=668x700
2026-12-03 14:35:42 UTC  CROP  P29 P29_c03.jpg scan_box=131,1046,354,1156 size=700x345
2026-12-03 14:35:42 UTC  CROP  P10 P10_c04.jpg scan_box=899,881,1160,932 size=700x137 on=G03
2026-12-03 14:38:43 UTC  APPLY  places=16 changed=8 page_sha256=e6d90ffc7f3ee39fbbd5f31ad4965a6173513ce7a11bc6c9d311ef86a666bb43 answers_sha256=2f6153bdaff6b44c120428dd7f16119a3ce7ef8ea1aea0a14b24dc3a9c387a04 unknown_commands=0
2026-12-03 14:38:43 UTC  DONE  all conditions hold
2026-12-03 14:50:17 UTC  DONE  all conditions hold
```
