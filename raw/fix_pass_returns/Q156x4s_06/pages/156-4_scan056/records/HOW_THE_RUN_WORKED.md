# How the run worked: Q156x4s_06_156-4_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_06_156-4_056

Page: cote 156-4, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:38 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=28
2026-12-02 16:05:23 UTC  CROP  P01 P01_c01.jpg scan_box=480,27,786,92 size=700x149
2026-12-02 16:05:23 UTC  CROP  P02 P02_c01.jpg scan_box=692,75,1149,143 size=700x104
2026-12-02 16:05:23 UTC  CROP  P05 P05_c01.jpg scan_box=1159,476,1264,552 size=700x507
2026-12-02 16:05:23 UTC  CROP  P09 P09_c01.jpg scan_box=1214,728,1471,850 size=700x332
2026-12-02 16:05:24 UTC  CROP  P10 P10_c01.jpg scan_box=1003,819,1657,911 size=700x98
2026-12-02 16:05:24 UTC  CROP  P11 P11_c01.jpg scan_box=1541,890,1657,1002 size=700x676
2026-12-02 16:05:24 UTC  CROP  P12 P12_c01.jpg scan_box=499,1023,762,1122 size=700x263
2026-12-02 16:05:24 UTC  CROP  P13 P13_c01.jpg scan_box=267,1157,403,1224 size=700x345
2026-12-02 16:05:24 UTC  CROP  P14 P14_c01.jpg scan_box=1039,1085,1240,1163 size=700x272
2026-12-02 16:05:24 UTC  CROP  P15 P15_c01.jpg scan_box=1404,1050,1529,1149 size=700x554
2026-12-02 16:05:25 UTC  CROP  P19 P19_c01.jpg scan_box=585,1427,786,1521 size=700x327
2026-12-02 16:05:25 UTC  CROP  P20 P20_c01.jpg scan_box=1272,1349,1652,1468 size=700x219
2026-12-02 16:05:25 UTC  CROP  P23 P23_c01.jpg scan_box=488,1753,821,1860 size=700x225
2026-12-02 16:05:25 UTC  CROP  P27 P27_c01.jpg scan_box=1007,2097,1259,2207 size=700x306
2026-12-02 16:05:25 UTC  CROP  P28 P28_c01.jpg scan_box=1455,2102,1503,2161 size=569x700
2026-12-02 16:05:26 UTC  CROP  P29 P29_c01.jpg scan_box=11,283,463,909 size=505x700 on=page.jpg
2026-12-02 16:23:45 UTC  READINGS  places=16 letters=21 seen_sha256=0bf7c1c24effdb9cd39f55122423afe80486e3bb4a3cc220912dc7cf12bf0442
2026-12-02 16:24:24 UTC  CROP  X01 X01_c01.jpg scan_box=1461,1570,1646,1634 size=700x242 on=G04
2026-12-02 16:24:24 UTC  CROP  P29 P29_c02.jpg scan_box=0,658,371,945 size=700x542 on=page.jpg
2026-12-02 16:27:07 UTC  APPLY  places=16 changed=7 page_sha256=305d8891f6a79972b24d22db16bc7d2f5343c4330e50d27a75ac951d53d9c986 answers_sha256=ee9e0b2ed509b4cb22934a5e0e0791d2dc9232a7d2012fef6450421c039fee64 unknown_commands=0
2026-12-02 16:27:07 UTC  DONE  all conditions hold
2026-12-02 16:27:56 UTC  DONE  all conditions hold
```
