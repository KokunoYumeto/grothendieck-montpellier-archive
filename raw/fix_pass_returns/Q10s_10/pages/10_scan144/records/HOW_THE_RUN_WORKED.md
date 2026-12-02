# How the run worked: Q10s_10_10_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_10_10_144

Page: cote 10, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 13 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P21 (none (G03 x0.91)).

## The log

```
2026-12-02 15:35:29 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=33
2026-12-02 15:37:34 UTC  CROP  P01 P01_c01.jpg scan_box=728,82,1023,162 size=700x190
2026-12-02 15:37:34 UTC  CROP  P02 P02_c01.jpg scan_box=324,156,720,233 size=700x136
2026-12-02 15:37:34 UTC  CROP  P03 P03_c01.jpg scan_box=774,164,1147,278 size=700x214
2026-12-02 15:37:34 UTC  CROP  P03 P03_c02.jpg scan_box=1199,188,1454,254 size=700x181
2026-12-02 15:37:35 UTC  CROP  P04 P04_c01.jpg scan_box=435,300,569,357 size=700x298
2026-12-02 15:37:35 UTC  CROP  P05 P05_c01.jpg scan_box=1202,284,1400,370 size=700x304
2026-12-02 15:37:35 UTC  CROP  P07 P07_c01.jpg scan_box=492,378,712,443 size=700x207
2026-12-02 15:37:35 UTC  CROP  P08 P08_c01.jpg scan_box=1057,381,1200,437 size=700x274
2026-12-02 15:37:35 UTC  CROP  P09 P09_c01.jpg scan_box=604,557,1104,651 size=700x132
2026-12-02 15:37:35 UTC  CROP  P10 P10_c01.jpg scan_box=336,603,437,669 size=700x457
2026-12-02 15:37:36 UTC  CROP  P11 P11_c01.jpg scan_box=401,693,814,752 size=700x100
2026-12-02 15:37:36 UTC  CROP  P14 P14_c01.jpg scan_box=676,851,987,925 size=700x167
2026-12-02 15:37:36 UTC  CROP  P14 P14_c02.jpg scan_box=1271,733,1561,819 size=700x208
2026-12-02 15:37:36 UTC  CROP  P15 P15_c01.jpg scan_box=353,896,560,962 size=700x223
2026-12-02 15:37:36 UTC  CROP  P18 P18_c01.jpg scan_box=349,944,841,1004 size=700x85
2026-12-02 15:37:37 UTC  CROP  P19 P19_c01.jpg scan_box=994,926,1222,1012 size=700x264
2026-12-02 15:37:37 UTC  CROP  P20 P20_c01.jpg scan_box=577,1022,737,1093 size=700x311
2026-12-02 15:37:37 UTC  CROP  P22 P22_c01.jpg scan_box=543,1109,786,1178 size=700x199
2026-12-02 15:38:00 UTC  CROP  P25 P25_c01.jpg scan_box=1167,1273,1439,1365 size=700x237
2026-12-02 15:38:01 UTC  CROP  P26 P26_c01.jpg scan_box=379,1478,500,1567 size=700x515
2026-12-02 15:38:01 UTC  CROP  P27 P27_c01.jpg scan_box=369,1593,631,1672 size=700x211
2026-12-02 15:38:01 UTC  CROP  P28 P28_c01.jpg scan_box=318,1710,658,1851 size=700x290
2026-12-02 15:38:01 UTC  CROP  P29 P29_c01.jpg scan_box=806,1736,1285,1815 size=700x115
2026-12-02 15:38:01 UTC  CROP  P30 P30_c01.jpg scan_box=546,1854,645,1915 size=700x431
2026-12-02 15:38:02 UTC  CROP  P32 P32_c01.jpg scan_box=210,1908,548,1985 size=700x159
2026-12-02 15:38:02 UTC  CROP  P34 P34_c01.jpg scan_box=45,512,338,1119 size=338x700
2026-12-02 15:38:02 UTC  CROP  P34 P34_c02.jpg scan_box=49,26,330,584 size=353x700
2026-12-02 15:38:02 UTC  CROP  P35 P35_c01.jpg scan_box=98,1085,334,1445 size=459x700
2026-12-02 15:38:02 UTC  CROP  P36 P36_c01.jpg scan_box=11,1631,383,2079 size=581x700
2026-12-02 15:38:02 UTC  CROP  P37 P37_c01.jpg scan_box=151,1756,497,2121 size=664x700
2026-12-02 15:38:03 UTC  CROP  P39 P39_c01.jpg scan_box=7,1878,349,2113 size=700x481
2026-12-02 15:39:48 UTC  READINGS  places=29 letters=30 seen_sha256=ebc3e247996eb80f5276ba25bf5b2876c4b6fe8e40fe94766040d552d87a75be
2026-12-02 15:41:11 UTC  CROP  P09 P09_c02.jpg scan_box=571,480,1104,579 size=700x130
2026-12-02 15:41:11 UTC  CROP  P34 P34_c03.jpg scan_box=1283,720,1572,818 size=700x237 on=G02
2026-12-02 15:43:42 UTC  APPLY  places=29 changed=26 page_sha256=d512dc1c257ad7b5759886bfb6c72524f931ca38c56211122c963742574f92d1 answers_sha256=2b5807a6580002cc7d4d9a782e412cf2dac6dcb4eb8031c48421d4ed83f2ef0d unknown_commands=1
2026-12-02 15:43:42 UTC  DONE  all conditions hold
2026-12-02 15:44:10 UTC  DONE  all conditions hold
2026-12-02 16:03:00 UTC  DONE  all conditions hold
```
