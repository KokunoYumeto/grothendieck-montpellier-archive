# How the run worked: Q87_01_87_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_01_87_003

Page: cote 87, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:50 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 12:21:26 UTC  CROP  P01 P01_c01.jpg scan_box=885,256,1140,352 size=700x264
2026-12-02 12:21:26 UTC  CROP  P03 P03_c01.jpg scan_box=611,477,978,567 size=700x172
2026-12-02 12:21:27 UTC  CROP  P04 P04_c01.jpg scan_box=479,689,708,824 size=700x413
2026-12-02 12:21:27 UTC  CROP  P05 P05_c01.jpg scan_box=230,841,330,922 size=700x567
2026-12-02 12:21:27 UTC  CROP  P06 P06_c01.jpg scan_box=536,823,782,908 size=700x242
2026-12-02 12:21:27 UTC  CROP  P07 P07_c01.jpg scan_box=968,839,1130,945 size=700x458
2026-12-02 12:21:28 UTC  CROP  P08 P08_c01.jpg scan_box=844,1307,1283,1514 size=700x330
2026-12-02 12:21:28 UTC  CROP  P08 P08_c02.jpg scan_box=852,1530,1300,1765 size=700x367
2026-12-02 12:21:28 UTC  CROP  P09 P09_c01.jpg scan_box=531,1715,784,1800 size=700x235
2026-12-02 12:21:28 UTC  CROP  P10 P10_c01.jpg scan_box=1099,1734,1342,1807 size=700x210
2026-12-02 12:21:29 UTC  CROP  P13 P13_c01.jpg scan_box=1250,1868,1464,1957 size=700x291
2026-12-02 12:21:29 UTC  CROP  P14 P14_c01.jpg scan_box=307,2005,394,2074 size=700x555
2026-12-02 12:21:29 UTC  CROP  P15 P15_c01.jpg scan_box=555,2003,897,2087 size=700x172
2026-12-02 12:21:29 UTC  CROP  P16 P16_c01.jpg scan_box=1142,2011,1233,2084 size=700x562
2026-12-02 12:21:30 UTC  CROP  P17 P17_c01.jpg scan_box=589,2103,998,2199 size=700x164
2026-12-02 12:21:30 UTC  CROP  P18 P18_c01.jpg scan_box=1334,1520,1643,1752 size=700x526 on=G03
2026-12-02 12:22:29 UTC  READINGS  places=15 letters=28 seen_sha256=d5ed97b096162c8211809339f5028e167d95cddc47d48b824f5abf1ebc8e93e9
2026-12-02 12:23:22 UTC  CROP  P08 P08_c03.jpg scan_box=231,1095,777,1418 size=700x414 on=page.jpg
2026-12-02 12:23:22 UTC  CROP  P10 P10_c02.jpg scan_box=795,1738,1094,1840 size=700x239
2026-12-02 12:25:32 UTC  APPLY  places=15 changed=6 page_sha256=56c14b7585d5d82188e7a6f2ce95fb1307a5d08e2e7b58110a4a8544b992ea31 answers_sha256=8f748c6c85cd25d140b33c4a613b21ea1405e76fbe4847db8fd305dfe0528d5b unknown_commands=0
2026-12-02 12:25:32 UTC  DONE  all conditions hold
2026-12-02 12:55:46 UTC  DONE  all conditions hold
```
