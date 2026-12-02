# How the run worked: Q156x5s_03_156-5_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_03_156-5_021

Page: cote 156-5, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 9 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P36 (none (G04 x0.75)).

## The log

```
2026-12-02 15:51:48 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=46
2026-12-02 15:53:05 UTC  CROP  P01 P01_c01.jpg scan_box=1296,51,1663,153 size=700x195
2026-12-02 15:53:05 UTC  CROP  P03 P03_c01.jpg scan_box=275,372,463,463 size=700x339
2026-12-02 15:53:06 UTC  CROP  P05 P05_c01.jpg scan_box=1326,352,1594,445 size=700x243
2026-12-02 15:53:06 UTC  CROP  P06 P06_c01.jpg scan_box=254,538,707,633 size=700x147
2026-12-02 15:53:06 UTC  CROP  P07 P07_c01.jpg scan_box=732,495,963,600 size=700x318
2026-12-02 15:53:06 UTC  CROP  P08 P08_c01.jpg scan_box=971,493,1204,593 size=700x300
2026-12-02 15:53:06 UTC  CROP  P09 P09_c01.jpg scan_box=1226,495,1658,588 size=700x151
2026-12-02 15:53:06 UTC  CROP  P14 P14_c01.jpg scan_box=459,855,628,945 size=700x373
2026-12-02 15:53:07 UTC  CROP  P15 P15_c01.jpg scan_box=848,784,1056,911 size=700x427
2026-12-02 15:53:07 UTC  CROP  P21 P21_c01.jpg scan_box=1378,967,1572,1070 size=700x372
2026-12-02 15:53:07 UTC  CROP  P25 P25_c01.jpg scan_box=528,1278,737,1400 size=700x409
2026-12-02 15:53:07 UTC  CROP  P28 P28_c01.jpg scan_box=585,1366,782,1473 size=700x380
2026-12-02 15:53:07 UTC  CROP  P33 P33_c01.jpg scan_box=1284,1400,1577,1487 size=700x208
2026-12-02 15:53:07 UTC  CROP  P34 P34_c01.jpg scan_box=247,1563,372,1667 size=700x582
2026-12-02 15:53:08 UTC  CROP  P35 P35_c01.jpg scan_box=719,1529,887,1616 size=700x362
2026-12-02 15:53:08 UTC  CROP  P37 P37_c01.jpg scan_box=756,1724,913,1822 size=700x437
2026-12-02 15:53:08 UTC  CROP  P43 P43_c01.jpg scan_box=594,2173,937,2316 size=700x292
2026-12-02 15:53:08 UTC  CROP  P43 P43_c02.jpg scan_box=947,2164,1175,2311 size=700x451
2026-12-02 15:53:08 UTC  CROP  P46 P46_c01.jpg scan_box=1444,2216,1671,2314 size=700x302
2026-12-02 15:53:08 UTC  CROP  P47 P47_c01.jpg scan_box=7,15,522,661 size=558x700 on=page.jpg
2026-12-02 15:53:09 UTC  CROP  P49 P49_c01.jpg scan_box=10,2022,351,2335 size=700x643
2026-12-02 15:53:09 UTC  CROP  X01 X01_c01.jpg scan_box=1035,46,1198,136 size=700x387 on=G01
2026-12-02 15:55:54 UTC  READINGS  places=22 letters=27 seen_sha256=6eb10a334f9fcb678f48eae75826b5d9767ebd3c2411c79243fb4b469ae0ea4b
2026-12-02 15:57:14 UTC  CROP  P47 P47_c02.jpg scan_box=15,227,446,625 size=700x646 on=page.jpg
2026-12-02 15:57:14 UTC  CROP  P32 P32_c01.jpg scan_box=881,1431,986,1516 size=700x567
2026-12-02 15:58:34 UTC  CROP  P44 P44_c01.jpg scan_box=1271,2148,1679,2207 size=700x101 on=G05
2026-12-02 16:00:06 UTC  APPLY  places=22 changed=20 page_sha256=96bfa36b890bbf31adee839c14f09667ac80822627a3b2e16bb46143036a3e12 answers_sha256=c770330122ed41489ab5aea94a55a9f8860d7e4b8912e253d4c7f95f3ba9667e unknown_commands=0
2026-12-02 16:00:06 UTC  DONE  all conditions hold
2026-12-02 16:00:44 UTC  APPLY  places=22 changed=19 page_sha256=dc8853d49814c561c904a518f75bd5f8b16daf29df030e3b3e458dc700e8091c answers_sha256=495ffc64cae0306c23f730110a364e08e5fcae4c513ad568d1adb8d04288f29f unknown_commands=0
2026-12-02 16:00:44 UTC  DONE  all conditions hold
```
