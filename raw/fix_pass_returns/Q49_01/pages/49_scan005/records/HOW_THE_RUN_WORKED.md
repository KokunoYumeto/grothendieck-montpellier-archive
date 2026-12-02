# How the run worked: Q49_01_49_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_01_49_005

Page: cote 49, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:49 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=22
2026-12-02 09:10:28 UTC  CROP  P01 P01_c01.jpg scan_box=548,78,1058,158 size=700x110
2026-12-02 09:10:28 UTC  CROP  P02 P02_c01.jpg scan_box=1487,93,1599,178 size=700x531
2026-12-02 09:10:28 UTC  CROP  P03 P03_c01.jpg scan_box=327,179,430,242 size=700x428
2026-12-02 09:10:28 UTC  CROP  P04 P04_c01.jpg scan_box=454,173,553,240 size=700x474
2026-12-02 09:10:28 UTC  CROP  P05 P05_c01.jpg scan_box=838,170,902,249 size=567x700
2026-12-02 09:10:29 UTC  CROP  P06 P06_c01.jpg scan_box=453,242,676,325 size=700x261
2026-12-02 09:10:29 UTC  CROP  P07 P07_c01.jpg scan_box=461,316,750,413 size=700x235
2026-12-02 09:10:29 UTC  CROP  P07 P07_c02.jpg scan_box=845,298,1152,412 size=700x260
2026-12-02 09:10:29 UTC  CROP  P08 P08_c01.jpg scan_box=370,426,577,527 size=700x342
2026-12-02 09:10:29 UTC  CROP  P11 P11_c01.jpg scan_box=259,888,444,965 size=700x291
2026-12-02 09:10:30 UTC  CROP  P12 P12_c01.jpg scan_box=450,963,665,1082 size=700x387 on=page.jpg
2026-12-02 09:10:30 UTC  CROP  P13 P13_c01.jpg scan_box=1114,1154,1447,1246 size=700x193
2026-12-02 09:10:30 UTC  CROP  P14 P14_c01.jpg scan_box=310,1253,653,1326 size=700x149
2026-12-02 09:10:30 UTC  CROP  P16 P16_c01.jpg scan_box=600,1413,906,1530 size=700x268
2026-12-02 09:10:31 UTC  CROP  P17 P17_c01.jpg scan_box=633,1550,915,1652 size=700x253
2026-12-02 09:10:31 UTC  CROP  P17 P17_c02.jpg scan_box=898,1549,1254,1664 size=700x226
2026-12-02 09:10:31 UTC  CROP  P18 P18_c01.jpg scan_box=333,1694,674,1785 size=700x187
2026-12-02 09:10:31 UTC  CROP  P19 P19_c01.jpg scan_box=707,1763,1084,1853 size=700x167
2026-12-02 09:11:54 UTC  CROP  P17 P17_c03.jpg scan_box=931,1675,1030,1745 size=700x495
2026-12-02 09:12:40 UTC  READINGS  places=17 letters=33 seen_sha256=765f76d3886d1866b46e8e9733d51c92d9ff58a2798c208ddde902b1635e5183
2026-12-02 09:13:02 UTC  CROP  X01 X01_c01.jpg scan_box=1038,1839,1162,1923 size=700x474 on=G05
2026-12-02 09:21:51 UTC  APPLY  places=17 changed=5 page_sha256=76fb212c3b649a1bf9546d31008b870e5f7d8b7ab2f08fda0cb5cf741f0bf8f0 answers_sha256=ffbaddd7571dcf1081171544ebe7279f6cd6a70c4c9f2d0abc6beac4b64e0478 unknown_commands=0
2026-12-02 09:21:51 UTC  DONE  all conditions hold
2026-12-02 09:43:11 UTC  DONE  all conditions hold
2026-12-02 09:45:20 UTC  DONE  all conditions hold
```
