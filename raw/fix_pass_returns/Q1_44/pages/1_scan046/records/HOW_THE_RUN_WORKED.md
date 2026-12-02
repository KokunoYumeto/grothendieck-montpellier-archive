# How the run worked: Q1_44_1_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_44_1_046

Page: cote 1, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 9 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:25 UTC  PLACES  places=21 pictures=5 his=2 placed_by_map=31
2026-12-02 08:33:35 UTC  CROP  P01 P01_c01.jpg scan_box=659,194,1059,280 size=700x150
2026-12-02 08:33:35 UTC  CROP  P02 P02_c01.jpg scan_box=908,320,1067,400 size=700x352
2026-12-02 08:33:35 UTC  CROP  P02 P02_c02.jpg scan_box=1156,301,1316,392 size=700x398
2026-12-02 08:33:35 UTC  CROP  P03 P03_c01.jpg scan_box=1450,318,1619,395 size=700x319
2026-12-02 08:33:36 UTC  CROP  P04 P04_c01.jpg scan_box=498,382,688,464 size=700x302
2026-12-02 08:33:36 UTC  CROP  P05 P05_c01.jpg scan_box=1345,498,1669,582 size=700x181
2026-12-02 08:33:36 UTC  CROP  P06 P06_c01.jpg scan_box=762,680,852,763 size=700x646
2026-12-02 08:33:36 UTC  CROP  P06 P06_c02.jpg scan_box=972,680,1114,767 size=700x429
2026-12-02 08:33:36 UTC  CROP  P09 P09_c01.jpg scan_box=534,820,968,900 size=700x129
2026-12-02 08:33:37 UTC  CROP  P10 P10_c01.jpg scan_box=434,895,660,953 size=700x180
2026-12-02 08:33:37 UTC  CROP  P12 P12_c01.jpg scan_box=1451,917,1544,988 size=700x534
2026-12-02 08:33:37 UTC  CROP  P13 P13_c01.jpg scan_box=596,986,854,1041 size=700x149
2026-12-02 08:33:37 UTC  CROP  P15 P15_c01.jpg scan_box=975,998,1136,1042 size=700x191
2026-12-02 08:33:37 UTC  CROP  P16 P16_c01.jpg scan_box=358,1026,431,1068 size=700x403
2026-12-02 08:33:37 UTC  CROP  P16 P16_c02.jpg scan_box=731,1023,1018,1077 size=700x132
2026-12-02 08:33:38 UTC  CROP  P17 P17_c01.jpg scan_box=514,1068,654,1101 size=700x165
2026-12-02 08:33:38 UTC  CROP  P20 P20_c01.jpg scan_box=340,1145,485,1196 size=700x246
2026-12-02 08:33:38 UTC  CROP  P23 P23_c01.jpg scan_box=938,1401,1057,1463 size=700x365
2026-12-02 08:33:38 UTC  CROP  P24 P24_c01.jpg scan_box=1466,1465,1677,1573 size=700x358 on=page.jpg
2026-12-02 08:33:38 UTC  CROP  P25 P25_c01.jpg scan_box=374,1547,722,1621 size=700x149
2026-12-02 08:33:38 UTC  CROP  P28 P28_c01.jpg scan_box=1202,1657,1512,1727 size=700x158 on=G05
2026-12-02 08:33:39 UTC  CROP  P29 P29_c01.jpg scan_box=374,1856,443,1921 size=700x659
2026-12-02 08:33:39 UTC  CROP  P29 P29_c02.jpg scan_box=651,1843,898,1927 size=700x238
2026-12-02 08:33:40 UTC  CROP  P31 P31_c01.jpg scan_box=398,2039,978,2105 size=700x80
2026-12-02 08:33:40 UTC  CROP  P32 P32_c01.jpg scan_box=79,46,268,582 size=247x700 on=G01
2026-12-02 08:35:11 UTC  READINGS  places=21 letters=41 seen_sha256=223841270bfd90816fd1db840a3ad452638117c8ff8e31f1de31895db4ad6865
2026-12-02 08:36:35 UTC  CROP  X01 X01_c01.jpg scan_box=878,1551,960,1611 size=700x512 on=G04
2026-12-02 08:36:35 UTC  CROP  X02 X02_c01.jpg scan_box=388,1939,783,2037 size=700x174 on=G05
2026-12-02 08:38:23 UTC  APPLY  places=21 changed=7 page_sha256=d777bf9ee95499ecad8109d4e572ac5cb711d8b070c35c79755605a049740efb answers_sha256=74dd6d2005f7a1154a326fe9155529d58f175b523b679af3b213e80db8132d83 unknown_commands=0
2026-12-02 08:38:23 UTC  DONE  all conditions hold
2026-12-02 08:40:01 UTC  APPLY  places=21 changed=6 page_sha256=1cdf0bddb01bb8578d0ceae2342c1eefa6c09429860ee13b19a6e4d49ae5b95d answers_sha256=232403f43000118a5c215b079fa59d0f3c29ed47f362c13464e8e505ea9269e2 unknown_commands=0
2026-12-02 08:40:02 UTC  DONE  all conditions hold
2026-12-02 08:59:49 UTC  DONE  all conditions hold
```
