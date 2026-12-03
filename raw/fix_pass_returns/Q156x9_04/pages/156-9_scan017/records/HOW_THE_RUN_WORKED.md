# How the run worked: Q156x9_04_156-9_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_04_156-9_017

Page: cote 156-9, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:54:29 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=24
2026-12-03 11:55:36 UTC  CROP  P01 P01_c01.jpg scan_box=319,190,622,266 size=700x176
2026-12-03 11:55:36 UTC  CROP  P05 P05_c01.jpg scan_box=1318,331,1662,401 size=700x142
2026-12-03 11:55:36 UTC  CROP  P06 P06_c01.jpg scan_box=759,385,1057,467 size=700x193
2026-12-03 11:55:36 UTC  CROP  P08 P08_c01.jpg scan_box=560,811,922,910 size=700x191
2026-12-03 11:55:36 UTC  CROP  P08 P08_c02.jpg scan_box=1327,792,1585,877 size=700x231
2026-12-03 11:55:36 UTC  CROP  P09 P09_c01.jpg scan_box=982,861,1658,944 size=700x86
2026-12-03 11:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=1007,1213,1147,1300 size=700x435
2026-12-03 11:55:37 UTC  CROP  P14 P14_c01.jpg scan_box=222,1323,342,1419 size=700x560
2026-12-03 11:55:37 UTC  CROP  P15 P15_c01.jpg scan_box=601,1345,737,1454 size=700x561
2026-12-03 11:55:37 UTC  CROP  P17 P17_c01.jpg scan_box=221,1618,624,1733 size=700x200
2026-12-03 11:55:37 UTC  CROP  P18 P18_c01.jpg scan_box=998,1593,1171,1688 size=700x384
2026-12-03 11:55:37 UTC  CROP  P21 P21_c01.jpg scan_box=544,1910,1070,2017 size=700x142
2026-12-03 11:55:37 UTC  CROP  P22 P22_c01.jpg scan_box=1085,1921,1198,1998 size=700x477
2026-12-03 11:55:38 UTC  CROP  P25 P25_c01.jpg scan_box=19,1367,363,1774 size=592x700 on=page.jpg
2026-12-03 11:57:31 UTC  READINGS  places=15 letters=27 seen_sha256=e75160e73605bdedb2f57f0675b4fb10f53a0c8507b8a1e7604c2da558596c36
2026-12-03 11:59:06 UTC  CROP  P03 P03_c01.jpg scan_box=600,266,704,324 size=700x390
2026-12-03 11:59:06 UTC  CROP  P07 P07_c01.jpg scan_box=803,715,1049,816 size=700x287
2026-12-03 11:59:06 UTC  CROP  P17 P17_c02.jpg scan_box=883,1543,1464,1621 size=700x94
2026-12-03 11:59:07 UTC  CROP  P21 P21_c02.jpg scan_box=242,1941,537,2036 size=700x225
2026-12-03 12:00:44 UTC  CROP  X01 X01_c01.jpg scan_box=240,2012,540,2110 size=700x229 on=G05
2026-12-03 12:00:44 UTC  CROP  X02 X02_c01.jpg scan_box=649,562,942,655 size=700x222 on=G02
2026-12-03 12:02:31 UTC  APPLY  places=15 changed=13 page_sha256=46e7f97c9d6fb425ef36b918f6d64597188f6021f1b1765e508f2cf340101365 answers_sha256=2906756af1b110782c1aeedac69aa4a3f8c95e097e02e6b656253a93791eb4a7 unknown_commands=0
2026-12-03 12:02:31 UTC  DONE  all conditions hold
```
