# How the run worked: Q111_04_111_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_04_111_017

Page: cote 111, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:30:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:27 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=25
2026-12-02 09:06:42 UTC  CROP  P02 P02_c01.jpg scan_box=182,242,323,310 size=700x338
2026-12-02 09:06:42 UTC  CROP  P03 P03_c01.jpg scan_box=757,240,872,295 size=700x335
2026-12-02 09:06:42 UTC  CROP  P04 P04_c01.jpg scan_box=638,316,715,377 size=700x555
2026-12-02 09:06:42 UTC  CROP  P06 P06_c01.jpg scan_box=522,466,741,517 size=700x163
2026-12-02 09:06:42 UTC  CROP  P08 P08_c01.jpg scan_box=841,524,1062,579 size=700x174
2026-12-02 09:06:42 UTC  CROP  P09 P09_c01.jpg scan_box=1485,736,1667,785 size=700x188
2026-12-02 09:06:43 UTC  CROP  P11 P11_c01.jpg scan_box=648,890,849,948 size=700x202
2026-12-02 09:06:43 UTC  CROP  P12 P12_c01.jpg scan_box=205,1116,399,1173 size=700x206
2026-12-02 09:06:43 UTC  CROP  P14 P14_c01.jpg scan_box=493,1203,557,1277 size=605x700
2026-12-02 09:06:43 UTC  CROP  P16 P16_c01.jpg scan_box=626,1359,685,1408 size=700x581
2026-12-02 09:06:43 UTC  CROP  P18 P18_c01.jpg scan_box=826,1502,952,1549 size=700x261
2026-12-02 09:06:43 UTC  CROP  P19 P19_c01.jpg scan_box=1265,1569,1385,1617 size=700x280
2026-12-02 09:06:43 UTC  CROP  P20 P20_c01.jpg scan_box=1128,1634,1251,1690 size=700x319
2026-12-02 09:06:44 UTC  CROP  P22 P22_c01.jpg scan_box=417,1788,676,1843 size=700x149
2026-12-02 09:06:44 UTC  CROP  P23 P23_c01.jpg scan_box=870,1982,1014,2049 size=700x326
2026-12-02 09:06:44 UTC  CROP  P24 P24_c01.jpg scan_box=382,2080,552,2134 size=700x222
2026-12-02 09:06:44 UTC  CROP  P25 P25_c01.jpg scan_box=880,2077,1029,2127 size=700x235
2026-12-02 09:06:44 UTC  CROP  P26 P26_c01.jpg scan_box=3,884,368,1265 size=671x700
2026-12-02 09:06:44 UTC  CROP  P27 P27_c01.jpg scan_box=1061,2154,1611,2279 size=700x159 on=G06
2026-12-02 09:06:45 UTC  CROP  P28 P28_c01.jpg scan_box=23,2248,116,2337 size=700x670
2026-12-02 09:12:48 UTC  READINGS  places=20 letters=39 seen_sha256=c3aeb11782c81c3f17f3cb4962e20a27eb45e0c7100faa59a84091c81a2b7aa7
2026-12-02 09:18:29 UTC  CROP  X01 X01_c01.jpg scan_box=831,20,963,112 size=700x488 on=page.jpg
2026-12-02 09:18:29 UTC  CROP  X02 X02_c01.jpg scan_box=290,2049,439,2105 size=700x263 on=G06
2026-12-02 09:18:29 UTC  CROP  P28 P28_c02.jpg scan_box=458,1982,1013,2050 size=700x86 on=G06
2026-12-02 09:28:25 UTC  APPLY  places=20 changed=14 page_sha256=aec47d34b5510d2324207ff608c18365ff48eb763ad7e15d4e47a96958001241 answers_sha256=89ca10698d54d43f16478a8219ced1d3d06f87cacd22d9a0fa57abec93c024bf unknown_commands=0
2026-12-02 09:28:25 UTC  DONE  all conditions hold
2026-12-02 09:30:58 UTC  DONE  all conditions hold
```
