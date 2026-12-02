# How the run worked: Q142s_10_142_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_10_142_077

Page: cote 142, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:27:46 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=23
2026-12-02 16:28:20 UTC  CROP  P01 P01_c01.jpg scan_box=294,89,370,142 size=700x488
2026-12-02 16:28:20 UTC  CROP  P05 P05_c01.jpg scan_box=304,337,531,419 size=700x253
2026-12-02 16:28:20 UTC  CROP  P06 P06_c01.jpg scan_box=1227,371,1495,458 size=700x227
2026-12-02 16:28:20 UTC  CROP  P07 P07_c01.jpg scan_box=1226,313,1673,385 size=700x113
2026-12-02 16:28:20 UTC  CROP  P08 P08_c01.jpg scan_box=547,720,843,786 size=700x156
2026-12-02 16:28:20 UTC  CROP  P15 P15_c01.jpg scan_box=1097,1238,1213,1315 size=700x465
2026-12-02 16:28:21 UTC  CROP  P19 P19_c01.jpg scan_box=1080,1526,1264,1651 size=700x476
2026-12-02 16:28:21 UTC  CROP  P22 P22_c01.jpg scan_box=464,1744,767,1860 size=700x268
2026-12-02 16:28:21 UTC  CROP  P25 P25_c01.jpg scan_box=15,1710,313,2053 size=608x700
2026-12-02 16:28:21 UTC  CROP  X01 X01_c01.jpg scan_box=874,282,1159,328 size=700x113 on=G01
2026-12-02 16:28:21 UTC  CROP  X01 X01_c02.jpg scan_box=1181,284,1406,330 size=700x143 on=G01
2026-12-02 16:29:08 UTC  CROP  P25 P25_c02.jpg scan_box=159,865,675,1504 size=565x700 on=page.jpg
2026-12-02 16:30:01 UTC  READINGS  places=10 letters=14 seen_sha256=a0f03b70fb6b8cbcbd2710f53c1711638ab9d6dbb70de3c4668a8c0b4fd5a5d8
2026-12-02 16:32:31 UTC  APPLY  places=10 changed=8 page_sha256=9a4e4798a5daf7d1268884d81805e73990e57621bbd518231c0de0e1a1613135 answers_sha256=e00f0d922d43c89d84e5f8147a53a46dc333ab02f971ba4dc8acf1a4412ee24f unknown_commands=0
2026-12-02 16:32:31 UTC  DONE  all conditions hold
2026-12-02 16:33:37 UTC  DONE  all conditions hold
```
