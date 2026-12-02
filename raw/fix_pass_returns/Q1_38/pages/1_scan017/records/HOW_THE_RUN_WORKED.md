# How the run worked: Q1_38_1_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_38_1_017

Page: cote 1, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:39 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=19
2026-12-02 09:28:29 UTC  CROP  P01 P01_c01.jpg scan_box=484,116,1114,198 size=700x91
2026-12-02 09:28:29 UTC  CROP  P04 P04_c01.jpg scan_box=881,347,1465,479 size=700x158
2026-12-02 09:28:29 UTC  CROP  P05 P05_c01.jpg scan_box=1264,484,1522,594 size=700x298
2026-12-02 09:28:29 UTC  CROP  P06 P06_c01.jpg scan_box=160,690,597,838 size=700x237
2026-12-02 09:28:29 UTC  CROP  P06 P06_c02.jpg scan_box=615,679,1024,752 size=700x125
2026-12-02 09:28:30 UTC  CROP  P07 P07_c01.jpg scan_box=321,817,608,925 size=700x263
2026-12-02 09:28:30 UTC  CROP  P09 P09_c01.jpg scan_box=173,955,284,1041 size=700x542
2026-12-02 09:28:30 UTC  CROP  P11 P11_c01.jpg scan_box=1304,1442,1607,1521 size=700x183 on=G04
2026-12-02 09:28:30 UTC  CROP  P13 P13_c01.jpg scan_box=717,1857,923,1952 size=700x323 on=G05
2026-12-02 09:28:30 UTC  CROP  P15 P15_c01.jpg scan_box=634,2141,780,2226 size=700x408
2026-12-02 09:28:30 UTC  CROP  P15 P15_c02.jpg scan_box=1513,2144,1756,2229 size=700x245
2026-12-02 09:28:30 UTC  CROP  P15 P15_c03.jpg scan_box=1008,1123,1303,1224 size=700x240 on=G03
2026-12-02 09:28:31 UTC  CROP  P15 P15_c04.jpg scan_box=313,1025,398,1125 size=595x700 on=G03
2026-12-02 09:28:31 UTC  CROP  P17 P17_c01.jpg scan_box=476,2441,633,2502 size=700x272
2026-12-02 09:28:31 UTC  CROP  P18 P18_c01.jpg scan_box=1358,2445,1598,2508 size=700x184
2026-12-02 09:28:31 UTC  CROP  P19 P19_c01.jpg scan_box=1383,2504,1512,2553 size=700x266
2026-12-02 09:29:07 UTC  READINGS  places=12 letters=24 seen_sha256=4c7c3ec544c8866220d6470f3b926cdad6e41a89a63077460265215eadda149d
2026-12-02 09:30:24 UTC  CROP  X01 X01_c01.jpg scan_box=665,636,1227,710 size=700x92 on=G03
2026-12-02 09:33:32 UTC  APPLY  places=12 changed=3 page_sha256=e43ec80940c9b897a530edce94e837d75df15a76770ab925e3886745d09c8b66 answers_sha256=5efd629ed374bd154de3995a404ac0ab689d921eaa2eb7ca0a592aacc4405d24 unknown_commands=0
2026-12-02 09:33:32 UTC  DONE  all conditions hold
2026-12-02 09:35:30 UTC  DONE  all conditions hold
```
