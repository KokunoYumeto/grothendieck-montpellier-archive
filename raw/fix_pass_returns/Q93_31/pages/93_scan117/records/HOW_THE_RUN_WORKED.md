# How the run worked: Q93_31_93_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_31_93_117

Page: cote 93, scan 117. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P14 (none (G04 x1.00)).

## The log

```
2026-12-02 08:37:12 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=18
2026-12-02 08:38:26 UTC  CROP  P01 P01_c01.jpg scan_box=768,51,916,124 size=700x345
2026-12-02 08:38:27 UTC  CROP  P02 P02_c01.jpg scan_box=735,117,920,181 size=700x242
2026-12-02 08:38:27 UTC  CROP  P03 P03_c01.jpg scan_box=275,299,822,479 size=700x230
2026-12-02 08:38:27 UTC  CROP  P03 P03_c02.jpg scan_box=925,316,1475,472 size=700x199
2026-12-02 08:38:27 UTC  CROP  P04 P04_c01.jpg scan_box=702,608,1026,684 size=700x164
2026-12-02 08:38:27 UTC  CROP  P05 P05_c01.jpg scan_box=302,789,629,839 size=700x107
2026-12-02 08:38:27 UTC  CROP  P06 P06_c01.jpg scan_box=921,783,1212,845 size=700x149
2026-12-02 08:38:28 UTC  CROP  P08 P08_c01.jpg scan_box=572,928,1066,1122 size=700x275
2026-12-02 08:38:28 UTC  CROP  P08 P08_c02.jpg scan_box=1125,930,1438,1025 size=700x212
2026-12-02 08:38:28 UTC  CROP  P13 P13_c01.jpg scan_box=537,1361,1121,1442 size=700x97
2026-12-02 08:38:28 UTC  CROP  P13 P13_c02.jpg scan_box=1115,1357,1480,1487 size=700x249
2026-12-02 08:38:28 UTC  CROP  P15 P15_c01.jpg scan_box=888,1531,1100,1609 size=700x258
2026-12-02 08:38:28 UTC  CROP  P16 P16_c01.jpg scan_box=823,1748,1000,1816 size=700x269
2026-12-02 08:38:29 UTC  CROP  P17 P17_c01.jpg scan_box=1160,1978,1450,2054 size=700x183
2026-12-02 08:38:29 UTC  CROP  P18 P18_c01.jpg scan_box=1140,2095,1264,2169 size=700x418
2026-12-02 08:38:29 UTC  CROP  P19 P19_c01.jpg scan_box=91,259,291,609 size=400x700 on=G02
2026-12-02 08:39:35 UTC  CROP  P17 P17_c02.jpg scan_box=293,2022,496,2119 size=700x334
2026-12-02 08:39:35 UTC  CROP  P19 P19_c02.jpg scan_box=84,250,310,634 size=412x700 on=page.jpg
2026-12-02 08:41:13 UTC  READINGS  places=14 letters=26 seen_sha256=e381be54ff02ccc92030d7a19727881928b6801289bdecdf1a38a3de6655e1f6
2026-12-02 08:42:45 UTC  CROP  P04 P04_c02.jpg scan_box=1242,612,1384,686 size=700x365
2026-12-02 08:42:45 UTC  CROP  X01 X01_c01.jpg scan_box=972,719,1120,784 size=700x307 on=G03
2026-12-02 08:42:45 UTC  CROP  X02 X02_c01.jpg scan_box=1167,1972,1455,2108 size=700x331 on=G06
2026-12-02 08:44:39 UTC  APPLY  places=14 changed=12 page_sha256=eaa00e11c7afc1f83c491e581213434a290e60127029e4dda30b07f8eb48e727 answers_sha256=265b003c65bd7a1c004b2827c4399dc7fda6442a8e0d31eaf2b9dd99d167db99 unknown_commands=0
2026-12-02 08:44:40 UTC  DONE  all conditions hold
2026-12-02 09:33:30 UTC  DONE  all conditions hold
```
