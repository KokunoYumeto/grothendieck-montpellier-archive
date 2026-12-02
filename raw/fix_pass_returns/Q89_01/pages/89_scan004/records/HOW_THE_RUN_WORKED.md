# How the run worked: Q89_01_89_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_01_89_004

Page: cote 89, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=17
2026-12-02 09:15:43 UTC  CROP  P03 P03_c01.jpg scan_box=1553,222,1621,319 size=491x700
2026-12-02 09:15:43 UTC  CROP  P04 P04_c01.jpg scan_box=1592,222,1669,324 size=528x700
2026-12-02 09:15:44 UTC  CROP  P05 P05_c01.jpg scan_box=532,408,741,550 size=700x476
2026-12-02 09:15:44 UTC  CROP  P05 P05_c02.jpg scan_box=782,390,980,501 size=700x392
2026-12-02 09:15:44 UTC  CROP  P07 P07_c01.jpg scan_box=897,687,1106,774 size=700x291
2026-12-02 09:15:45 UTC  CROP  P08 P08_c01.jpg scan_box=586,850,920,995 size=700x304
2026-12-02 09:15:45 UTC  CROP  P09 P09_c01.jpg scan_box=1003,898,1424,1044 size=700x243
2026-12-02 09:15:46 UTC  CROP  P11 P11_c01.jpg scan_box=602,1158,1010,1328 size=700x292
2026-12-02 09:15:46 UTC  CROP  P13 P13_c01.jpg scan_box=631,1383,855,1464 size=700x253
2026-12-02 09:15:46 UTC  CROP  P14 P14_c01.jpg scan_box=616,1486,806,1574 size=700x324
2026-12-02 09:15:47 UTC  CROP  P15 P15_c01.jpg scan_box=373,1549,620,1746 size=700x558
2026-12-02 09:15:47 UTC  CROP  P15 P15_c02.jpg scan_box=731,1572,1240,1757 size=700x254
2026-12-02 09:15:47 UTC  CROP  P15 P15_c03.jpg scan_box=453,1749,707,1995 size=700x678
2026-12-02 09:15:48 UTC  CROP  P16 P16_c01.jpg scan_box=208,2145,693,2226 size=700x117
2026-12-02 09:15:48 UTC  CROP  P17 P17_c01.jpg scan_box=1468,2159,1566,2225 size=700x471
2026-12-02 09:16:32 UTC  CROP  P11 P11_c02.jpg scan_box=409,1230,510,1304 size=700x513
2026-12-02 09:17:05 UTC  READINGS  places=12 letters=23 seen_sha256=7f250e7f31b28a5f07568472fa05e7f0c816def344804e776270de98575688d4
2026-12-02 09:18:47 UTC  APPLY  places=12 changed=8 page_sha256=f71bbee7f5015a14910c48feaff0b01d379f5bbbbb21eaa4692306717e8c4f3a answers_sha256=1208393b3c2885a64d576ec7dc65ad1f30779b08f172a7409c5e3ce781756f00 unknown_commands=0
2026-12-02 09:18:47 UTC  DONE  all conditions hold
2026-12-02 09:48:31 UTC  DONE  all conditions hold
2026-12-02 09:53:35 UTC  DONE  all conditions hold
```
