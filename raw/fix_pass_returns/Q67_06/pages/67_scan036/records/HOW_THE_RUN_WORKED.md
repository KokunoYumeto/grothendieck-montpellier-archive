# How the run worked: Q67_06_67_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_06_67_036

Page: cote 67, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: X01 (none (G04 x0.72)).

## The log

```
2026-12-02 11:41:54 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=25
2026-12-02 11:43:25 UTC  CROP  P01 P01_c01.jpg scan_box=152,134,309,215 size=700x361
2026-12-02 11:43:25 UTC  CROP  P03 P03_c01.jpg scan_box=1047,191,1471,341 size=700x248
2026-12-02 11:43:26 UTC  CROP  P04 P04_c01.jpg scan_box=641,318,1114,444 size=700x186
2026-12-02 11:43:26 UTC  CROP  P05 P05_c01.jpg scan_box=177,473,277,551 size=700x546
2026-12-02 11:43:26 UTC  CROP  P07 P07_c01.jpg scan_box=523,580,786,674 size=700x250
2026-12-02 11:43:26 UTC  CROP  P10 P10_c01.jpg scan_box=1292,858,1498,932 size=700x251
2026-12-02 11:43:27 UTC  CROP  P11 P11_c01.jpg scan_box=364,1196,694,1305 size=700x231 on=G03
2026-12-02 11:43:27 UTC  CROP  P12 P12_c01.jpg scan_box=406,1456,733,1572 size=700x248
2026-12-02 11:43:27 UTC  CROP  P12 P12_c02.jpg scan_box=735,1433,1039,1534 size=700x233
2026-12-02 11:43:27 UTC  CROP  P13 P13_c01.jpg scan_box=200,1588,384,1695 size=700x407
2026-12-02 11:43:28 UTC  CROP  P14 P14_c01.jpg scan_box=214,1693,792,1798 size=700x127 on=G04
2026-12-02 11:43:28 UTC  CROP  P17 P17_c01.jpg scan_box=484,1887,631,1997 size=700x524
2026-12-02 11:43:28 UTC  CROP  P18 P18_c01.jpg scan_box=932,1992,1183,2093 size=700x282
2026-12-02 11:43:28 UTC  CROP  P19 P19_c01.jpg scan_box=267,2115,465,2220 size=700x371
2026-12-02 11:43:28 UTC  CROP  P22 P22_c01.jpg scan_box=967,2330,1124,2471 size=700x629
2026-12-02 11:43:29 UTC  CROP  P23 P23_c01.jpg scan_box=428,2437,611,2576 size=700x532
2026-12-02 11:43:29 UTC  CROP  P24 P24_c01.jpg scan_box=354,2600,597,2695 size=700x274
2026-12-02 11:43:29 UTC  CROP  P25 P25_c01.jpg scan_box=626,2679,845,2782 size=700x329
2026-12-02 11:43:29 UTC  CROP  P25 P25_c02.jpg scan_box=1025,2670,1333,2772 size=700x232
2026-12-02 11:43:30 UTC  CROP  P26 P26_c01.jpg scan_box=1635,1887,2192,2137 size=700x314 on=G05
2026-12-02 11:43:30 UTC  CROP  P26 P26_c02.jpg scan_box=1760,2407,2212,2837 size=700x666 on=G06
2026-12-02 11:44:48 UTC  READINGS  places=18 letters=36 seen_sha256=a903579dbf8f53f0711b12ebaa5b156856d9010eb65267c61c7232533f51795e
2026-12-02 11:46:47 UTC  CROP  P07 P07_c02.jpg scan_box=169,589,461,728 size=700x333
2026-12-02 11:46:48 UTC  CROP  P12 P12_c03.jpg scan_box=214,1478,388,1569 size=700x366
2026-12-02 11:49:23 UTC  APPLY  places=18 changed=10 page_sha256=6e22e7bb43cb24cb8bda605b1703a9505bf8ffd1c2ad1d6c627a5fff2fb51a4d answers_sha256=d93990712a84c1002b6ec9809bae834db06c7ab6184184e7175362b3e644976f unknown_commands=0
2026-12-02 11:49:24 UTC  DONE  all conditions hold
2026-12-02 12:05:33 UTC  APPLY  places=18 changed=10 page_sha256=6e22e7bb43cb24cb8bda605b1703a9505bf8ffd1c2ad1d6c627a5fff2fb51a4d answers_sha256=32b7f76d09256f7f02abf3fff401708d551058c7c9bbbd2b090a2380801be039 unknown_commands=0
2026-12-02 12:05:33 UTC  DONE  all conditions hold
2026-12-02 12:08:08 UTC  APPLY  places=18 changed=11 page_sha256=fcfd3d2ed7e73a5d5c05e09ee6eb8a4d5e019d49d94c1fbab7a6fb0686d3a63a answers_sha256=32b7f76d09256f7f02abf3fff401708d551058c7c9bbbd2b090a2380801be039 unknown_commands=0
2026-12-02 12:08:08 UTC  DONE  all conditions hold
2026-12-02 12:14:13 UTC  DONE  all conditions hold
```
