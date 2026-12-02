# How the run worked: Q59_03_59_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_03_59_024

Page: cote 59, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:44 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=23
2026-12-02 13:01:00 UTC  CROP  P01 P01_c01.jpg scan_box=210,26,540,160 size=700x284
2026-12-02 13:01:00 UTC  CROP  P02 P02_c01.jpg scan_box=710,66,901,128 size=700x227
2026-12-02 13:01:01 UTC  CROP  P03 P03_c01.jpg scan_box=910,33,1157,125 size=700x261
2026-12-02 13:01:01 UTC  CROP  P04 P04_c01.jpg scan_box=894,139,1036,224 size=700x419
2026-12-02 13:01:01 UTC  CROP  P05 P05_c01.jpg scan_box=1330,111,1546,183 size=700x233
2026-12-02 13:01:02 UTC  CROP  P06 P06_c01.jpg scan_box=1339,227,1409,294 size=700x670
2026-12-02 13:01:02 UTC  CROP  P10 P10_c01.jpg scan_box=208,597,465,775 size=700x485
2026-12-02 13:01:02 UTC  CROP  P12 P12_c01.jpg scan_box=1205,850,1367,918 size=700x294
2026-12-02 13:01:03 UTC  CROP  P15 P15_c01.jpg scan_box=835,1373,1245,1445 size=700x123
2026-12-02 13:01:04 UTC  CROP  P15 P15_c02.jpg scan_box=1277,1347,1454,1441 size=700x372
2026-12-02 13:01:04 UTC  CROP  P17 P17_c01.jpg scan_box=1505,1531,1621,1601 size=700x422
2026-12-02 13:01:04 UTC  CROP  P18 P18_c01.jpg scan_box=248,1676,621,1766 size=700x169 on=G05
2026-12-02 13:01:05 UTC  CROP  P19 P19_c01.jpg scan_box=889,1616,1547,1743 size=700x135
2026-12-02 13:01:05 UTC  CROP  P20 P20_c01.jpg scan_box=1118,1820,1245,1884 size=700x353
2026-12-02 13:01:05 UTC  CROP  P21 P21_c01.jpg scan_box=520,1991,739,2057 size=700x211
2026-12-02 13:01:06 UTC  CROP  P22 P22_c01.jpg scan_box=1247,1887,1422,2016 size=700x516
2026-12-02 13:01:06 UTC  CROP  P23 P23_c01.jpg scan_box=753,2060,845,2114 size=700x411
2026-12-02 13:02:41 UTC  READINGS  places=16 letters=31 seen_sha256=1377ee97a3903e0344440cf368b070e6dc47066bf2614a73f152627a41769a84
2026-12-02 13:04:39 UTC  APPLY  places=16 changed=2 page_sha256=3cb1913e995468be8146679954e60c4f4d3855ca7dd02a58433dc7af925aa0e5 answers_sha256=694e25c161e5372f232851e1f7921f584b3a6a4364c493d2f5ebffba95753f56 unknown_commands=0
2026-12-02 13:04:39 UTC  DONE  all conditions hold
2026-12-02 13:13:43 UTC  DONE  all conditions hold
```
