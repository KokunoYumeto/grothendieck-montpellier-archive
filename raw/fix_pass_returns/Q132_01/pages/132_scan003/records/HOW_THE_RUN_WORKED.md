# How the run worked: Q132_01_132_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_01_132_003

Page: cote 132, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:52 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=27
2026-12-02 11:40:06 UTC  CROP  P03 P03_c01.jpg scan_box=580,249,846,321 size=700x189
2026-12-02 11:40:06 UTC  CROP  P04 P04_c01.jpg scan_box=1241,273,1673,414 size=700x228
2026-12-02 11:40:06 UTC  CROP  P07 P07_c01.jpg scan_box=580,458,1066,546 size=700x127
2026-12-02 11:40:07 UTC  CROP  P09 P09_c01.jpg scan_box=622,642,902,709 size=700x168
2026-12-02 11:40:07 UTC  CROP  P10 P10_c01.jpg scan_box=587,745,884,820 size=700x177
2026-12-02 11:40:07 UTC  CROP  P12 P12_c01.jpg scan_box=318,823,634,903 size=700x177
2026-12-02 11:40:07 UTC  CROP  P12 P12_c02.jpg scan_box=692,832,1097,940 size=700x187
2026-12-02 11:40:07 UTC  CROP  P15 P15_c01.jpg scan_box=237,1206,448,1305 size=700x328
2026-12-02 11:40:07 UTC  CROP  P22 P22_c01.jpg scan_box=1236,1647,1367,1737 size=700x481
2026-12-02 11:40:08 UTC  CROP  P23 P23_c01.jpg scan_box=1270,1690,1649,1776 size=700x159
2026-12-02 11:40:08 UTC  CROP  P24 P24_c01.jpg scan_box=1004,1788,1179,1866 size=700x312
2026-12-02 11:40:08 UTC  CROP  P28 P28_c01.jpg scan_box=23,1452,268,1713 size=657x700 on=page.jpg
2026-12-02 11:41:12 UTC  READINGS  places=11 letters=22 seen_sha256=eedd0fe82cf0af12ad04d7ab67b845dede1f7e9567bd70d12a802f333a6f23b5
2026-12-02 11:42:42 UTC  CROP  X01 X01_c01.jpg scan_box=499,930,870,1006 size=700x143 on=G03
2026-12-02 11:43:47 UTC  APPLY  places=11 changed=3 page_sha256=99ee1822634e839fee23e4c0da7b3acad7a7c4f545c6abb7f73df1af95f52b8c answers_sha256=f603278198fd1f4b6eb8fe945921cb6cef7e4e21e7318a71658e4a61be63e52e unknown_commands=0
2026-12-02 11:43:47 UTC  DONE  all conditions hold
2026-12-02 12:13:13 UTC  DONE  all conditions hold
```
