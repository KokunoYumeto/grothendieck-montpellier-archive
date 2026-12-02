# How the run worked: Q101_06_101_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_06_101_036

Page: cote 101, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P07 (none (G03 x1.00)).

## The log

```
2026-12-02 09:31:16 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=23
2026-12-02 09:32:31 UTC  CROP  P01 P01_c01.jpg scan_box=164,132,311,178 size=700x219
2026-12-02 09:32:31 UTC  CROP  P04 P04_c01.jpg scan_box=46,278,187,348 size=700x348
2026-12-02 09:32:32 UTC  CROP  P05 P05_c01.jpg scan_box=46,662,322,1204 size=356x700
2026-12-02 09:32:32 UTC  CROP  P05 P05_c02.jpg scan_box=947,685,1703,831 size=700x135
2026-12-02 09:32:32 UTC  CROP  P05 P05_c03.jpg scan_box=537,357,907,658 size=700x569
2026-12-02 09:32:32 UTC  CROP  P08 P08_c01.jpg scan_box=1064,1251,1332,1305 size=700x141
2026-12-02 09:32:32 UTC  CROP  P09 P09_c01.jpg scan_box=788,1416,885,1474 size=700x419
2026-12-02 09:32:32 UTC  CROP  P12 P12_c01.jpg scan_box=531,1726,770,1796 size=700x205
2026-12-02 09:32:32 UTC  CROP  P13 P13_c01.jpg scan_box=822,1726,1300,1800 size=700x108
2026-12-02 09:32:33 UTC  CROP  P15 P15_c01.jpg scan_box=372,1855,887,1928 size=700x99
2026-12-02 09:32:33 UTC  CROP  P16 P16_c01.jpg scan_box=1152,1831,1612,1921 size=700x137
2026-12-02 09:32:33 UTC  CROP  P17 P17_c01.jpg scan_box=1150,1903,1642,1972 size=700x98
2026-12-02 09:32:33 UTC  CROP  P21 P21_c01.jpg scan_box=873,2154,978,2214 size=700x400
2026-12-02 09:32:33 UTC  CROP  P22 P22_c01.jpg scan_box=962,2161,1037,2214 size=700x495
2026-12-02 09:32:33 UTC  CROP  P23 P23_c01.jpg scan_box=1329,2143,1498,2204 size=700x253
2026-12-02 09:32:34 UTC  CROP  P24 P24_c01.jpg scan_box=1209,971,1701,1192 size=700x314 on=G02
2026-12-02 09:32:34 UTC  CROP  P25 P25_c01.jpg scan_box=187,603,485,692 size=700x209 on=G02
2026-12-02 09:33:44 UTC  CROP  P13 P13_c02.jpg scan_box=1087,1734,1274,1794 size=700x225
2026-12-02 09:33:44 UTC  CROP  P24 P24_c02.jpg scan_box=1195,1084,1709,1240 size=700x212 on=G02
2026-12-02 09:34:53 UTC  READINGS  places=17 letters=34 seen_sha256=b49eee54a0e29fae082cb6c693d465e5c969ddafc3c2650a4a7de917a273fe92
2026-12-02 09:41:45 UTC  APPLY  places=17 changed=11 page_sha256=ecb69fd04b3658aa21608eb63b0dc356b2e8f3a9e39d9121e3232478fca83a15 answers_sha256=e2e343366473df21ba217fb1abaf5e13720e9ad66d28ef6490e0268d54a75de5 unknown_commands=0
2026-12-02 09:41:45 UTC  DONE  all conditions hold
2026-12-02 09:43:32 UTC  DONE  all conditions hold
```
