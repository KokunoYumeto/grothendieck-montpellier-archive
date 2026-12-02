# How the run worked: Q23_14_23_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_14_23_006

Page: cote 23, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:44 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=21
2026-12-02 12:56:50 UTC  CROP  P01 P01_c01.jpg scan_box=300,26,707,251 size=700x387
2026-12-02 12:56:51 UTC  CROP  P02 P02_c01.jpg scan_box=182,293,680,423 size=700x183
2026-12-02 12:56:52 UTC  CROP  P04 P04_c01.jpg scan_box=806,667,910,766 size=700x666
2026-12-02 12:56:52 UTC  CROP  P06 P06_c01.jpg scan_box=710,783,1310,892 size=700x127
2026-12-02 12:56:53 UTC  CROP  P09 P09_c01.jpg scan_box=1006,922,1626,1030 size=700x122
2026-12-02 12:56:54 UTC  CROP  P10 P10_c01.jpg scan_box=1267,1070,1409,1201 size=700x646
2026-12-02 12:56:54 UTC  CROP  P12 P12_c01.jpg scan_box=1334,1258,1689,1351 size=700x183
2026-12-02 12:56:56 UTC  CROP  P15 P15_c01.jpg scan_box=1210,1365,1415,1444 size=700x270
2026-12-02 12:56:56 UTC  CROP  P18 P18_c01.jpg scan_box=744,1700,910,1790 size=700x380
2026-12-02 12:56:57 UTC  CROP  P19 P19_c01.jpg scan_box=627,1753,1201,1949 size=700x239
2026-12-02 12:56:58 UTC  CROP  P20 P20_c01.jpg scan_box=498,1902,838,2014 size=700x231
2026-12-02 12:56:58 UTC  CROP  P20 P20_c02.jpg scan_box=834,1889,1509,1995 size=700x110
2026-12-02 12:56:59 UTC  CROP  P21 P21_c01.jpg scan_box=997,1980,1591,2067 size=700x103
2026-12-02 12:58:34 UTC  CROP  P22 P22_c01.jpg scan_box=921,139,1361,409 size=700x430 on=G01
2026-12-02 12:58:35 UTC  CROP  P23 P23_c01.jpg scan_box=15,956,459,1372 size=700x656 on=page.jpg
2026-12-02 12:58:36 UTC  CROP  P24 P24_c01.jpg scan_box=43,1846,444,2023 size=700x309 on=page.jpg
2026-12-02 12:58:37 UTC  CROP  P25 P25_c01.jpg scan_box=622,1993,783,2125 size=700x574 on=G05
2026-12-02 12:58:37 UTC  CROP  P21 P21_c02.jpg scan_box=997,1987,1132,2042 size=700x285 on=G05
2026-12-02 12:58:38 UTC  CROP  P02 P02_c02.jpg scan_box=342,299,488,379 size=700x384 on=G01
2026-12-02 13:00:18 UTC  READINGS  places=16 letters=28 seen_sha256=7bc94965e247d20d95ab23c527027c78de215bc44bacc54ae3b6934fde10ed9e
2026-12-02 13:02:23 UTC  CROP  P22 P22_c02.jpg scan_box=1217,247,1364,321 size=700x352 on=G01
2026-12-02 13:02:24 UTC  CROP  P23 P23_c02.jpg scan_box=23,1144,412,1376 size=700x417 on=page.jpg
2026-12-02 13:02:24 UTC  CROP  P03 P03_c01.jpg scan_box=918,546,1185,641 size=700x249 on=G02
2026-12-02 13:02:25 UTC  CROP  P11 P11_c01.jpg scan_box=375,1266,643,1378 size=700x293 on=G03
2026-12-02 13:06:43 UTC  APPLY  places=16 changed=12 page_sha256=6b00c6196246b00aaee48548b5c966d3f8a45b522025cd3e2505708cd3538f05 answers_sha256=35f2a457889f77d4c633d03abc4d91b16389b076d6fdb8f3ae5f65105feae537 unknown_commands=0
2026-12-02 13:06:43 UTC  DONE  all conditions hold
2026-12-02 13:09:56 UTC  APPLY  places=16 changed=12 page_sha256=6b00c6196246b00aaee48548b5c966d3f8a45b522025cd3e2505708cd3538f05 answers_sha256=2b4528b28ea3fd4c723f4a5ca83ccb41ebc66a071bbfa4c2431655dcd8be2738 unknown_commands=0
2026-12-02 13:09:56 UTC  DONE  all conditions hold
2026-12-02 13:11:18 UTC  DONE  all conditions hold
```
