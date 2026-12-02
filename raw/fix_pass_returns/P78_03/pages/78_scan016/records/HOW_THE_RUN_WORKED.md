# How the run worked: P78_03_78_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_03_78_016

Page: cote 78, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:16 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=25
2026-12-02 08:09:27 UTC  CROP  P01 P01_c01.jpg scan_box=663,290,924,407 size=700x314
2026-12-02 08:09:27 UTC  CROP  P02 P02_c01.jpg scan_box=210,448,369,536 size=700x387
2026-12-02 08:09:27 UTC  CROP  P03 P03_c01.jpg scan_box=1463,367,1679,515 size=700x480
2026-12-02 08:09:27 UTC  CROP  P04 P04_c01.jpg scan_box=565,578,1150,675 size=700x116
2026-12-02 08:09:27 UTC  CROP  P04 P04_c02.jpg scan_box=1234,541,1627,699 size=700x281
2026-12-02 08:09:28 UTC  CROP  P05 P05_c01.jpg scan_box=309,691,597,760 size=700x168
2026-12-02 08:09:28 UTC  CROP  P06 P06_c01.jpg scan_box=582,745,1272,847 size=700x103
2026-12-02 08:09:28 UTC  CROP  P06 P06_c02.jpg scan_box=369,765,483,863 size=700x602
2026-12-02 08:09:28 UTC  CROP  P07 P07_c01.jpg scan_box=352,915,511,1005 size=700x396
2026-12-02 08:09:28 UTC  CROP  P08 P08_c01.jpg scan_box=877,907,1132,993 size=700x236 on=G03
2026-12-02 08:09:28 UTC  CROP  P09 P09_c01.jpg scan_box=217,1020,634,1114 size=700x158
2026-12-02 08:09:29 UTC  CROP  P10 P10_c01.jpg scan_box=490,1125,1242,1191 size=700x61
2026-12-02 08:09:29 UTC  CROP  P11 P11_c01.jpg scan_box=1265,1098,1404,1158 size=700x302
2026-12-02 08:09:29 UTC  CROP  P12 P12_c01.jpg scan_box=284,1219,664,1296 size=700x142
2026-12-02 08:09:29 UTC  CROP  P14 P14_c01.jpg scan_box=570,1416,1133,1546 size=700x162
2026-12-02 08:09:29 UTC  CROP  P14 P14_c02.jpg scan_box=1444,1412,1650,1519 size=700x364
2026-12-02 08:09:29 UTC  CROP  P15 P15_c01.jpg scan_box=1527,1532,1669,1623 size=700x449
2026-12-02 08:09:30 UTC  CROP  P19 P19_c01.jpg scan_box=1319,1968,1511,2056 size=700x321
2026-12-02 08:09:30 UTC  CROP  P22 P22_c01.jpg scan_box=575,2244,917,2316 size=700x147
2026-12-02 08:09:30 UTC  CROP  P23 P23_c01.jpg scan_box=1065,2257,1261,2320 size=700x225
2026-12-02 08:09:30 UTC  CROP  P24 P24_c01.jpg scan_box=1284,2262,1471,2319 size=700x213
2026-12-02 08:09:30 UTC  CROP  P26 P26_c01.jpg scan_box=1057,286,1520,481 size=700x295 on=G01
2026-12-02 08:09:31 UTC  CROP  P27 P27_c01.jpg scan_box=27,625,457,1040 size=700x676
2026-12-02 08:09:31 UTC  CROP  P27 P27_c02.jpg scan_box=29,924,435,1373 size=633x700
2026-12-02 08:11:01 UTC  READINGS  places=20 letters=39 seen_sha256=d603240afa719e46dc543215cb300370b5dc40342dcf51afa233ffbb5e9ef660
2026-12-02 08:12:54 UTC  CROP  P09 P09_c02.jpg scan_box=501,1031,626,1103 size=700x403
2026-12-02 08:15:28 UTC  APPLY  places=20 changed=6 page_sha256=90575aeddb0b474ba2ac597af74488603b1e0bd3395f620f142d55543417c717 answers_sha256=65371c916471c9014b9d4d4573f86bf49915b384acbfe6478ae8bbf6ae9420c1 unknown_commands=0
2026-12-02 08:15:28 UTC  DONE  all conditions hold
2026-12-02 08:19:52 UTC  APPLY  places=20 changed=6 page_sha256=90575aeddb0b474ba2ac597af74488603b1e0bd3395f620f142d55543417c717 answers_sha256=65371c916471c9014b9d4d4573f86bf49915b384acbfe6478ae8bbf6ae9420c1 unknown_commands=0
2026-12-02 08:19:52 UTC  DONE  all conditions hold
2026-12-02 08:30:13 UTC  DONE  all conditions hold
```
