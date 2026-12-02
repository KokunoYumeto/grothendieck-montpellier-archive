# How the run worked: Q23_15_23_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_15_23_013

Page: cote 23, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:15 UTC.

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
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:03:47 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=17
2026-12-02 12:07:12 UTC  CROP  P01 P01_c01.jpg scan_box=293,57,397,130 size=700x491
2026-12-02 12:07:12 UTC  CROP  P03 P03_c01.jpg scan_box=554,162,885,241 size=700x167
2026-12-02 12:07:12 UTC  CROP  P03 P03_c02.jpg scan_box=1020,172,1319,267 size=700x222
2026-12-02 12:07:12 UTC  CROP  P04 P04_c01.jpg scan_box=938,443,1143,519 size=700x260
2026-12-02 12:07:13 UTC  CROP  P05 P05_c01.jpg scan_box=1301,645,1484,770 size=700x478
2026-12-02 12:07:13 UTC  CROP  P07 P07_c01.jpg scan_box=720,1023,1500,1132 size=700x98
2026-12-02 12:07:13 UTC  CROP  P08 P08_c01.jpg scan_box=1046,1237,1484,1356 size=700x190
2026-12-02 12:07:13 UTC  CROP  P10 P10_c01.jpg scan_box=400,1501,623,1584 size=700x261
2026-12-02 12:07:13 UTC  CROP  P11 P11_c01.jpg scan_box=769,1450,1397,1570 size=700x134
2026-12-02 12:07:14 UTC  CROP  P12 P12_c01.jpg scan_box=1128,1791,1277,1874 size=700x390
2026-12-02 12:07:14 UTC  CROP  P12 P12_c02.jpg scan_box=1278,1813,1417,1886 size=700x368
2026-12-02 12:07:14 UTC  CROP  P14 P14_c01.jpg scan_box=450,2039,845,2114 size=700x133
2026-12-02 12:07:14 UTC  CROP  P15 P15_c01.jpg scan_box=1383,2032,1747,2159 size=700x244
2026-12-02 12:07:14 UTC  CROP  P16 P16_c01.jpg scan_box=1120,2135,1365,2191 size=700x160
2026-12-02 12:07:15 UTC  CROP  P18 P18_c01.jpg scan_box=43,1396,176,2078 size=137x700 on=page.jpg
2026-12-02 12:07:15 UTC  CROP  P18 P18_c02.jpg scan_box=43,730,180,1428 size=137x700 on=page.jpg
2026-12-02 12:07:15 UTC  CROP  P18 P18_c03.jpg scan_box=43,75,180,766 size=139x700 on=page.jpg
2026-12-02 12:07:15 UTC  CROP  P19 P19_c01.jpg scan_box=175,1396,460,2078 size=293x700 on=page.jpg
2026-12-02 12:07:16 UTC  CROP  P19 P19_c02.jpg scan_box=175,730,460,1428 size=286x700 on=page.jpg
2026-12-02 12:07:16 UTC  CROP  P19 P19_c03.jpg scan_box=175,75,460,766 size=289x700 on=page.jpg
2026-12-02 12:09:18 UTC  CROP  P07 P07_c02.jpg scan_box=1052,1062,1490,1129 size=700x107
2026-12-02 12:10:40 UTC  READINGS  places=18 letters=36 seen_sha256=a69c331e7838622a73ad0cb048fbed8d6cd25737a8d8df38c6c80354ec544580
2026-12-02 12:12:18 UTC  CROP  X01 X01_c01.jpg scan_box=1587,2090,1763,2230 size=700x557 on=page.jpg
2026-12-02 12:12:18 UTC  CROP  P19 P19_c04.jpg scan_box=327,626,464,1125 size=192x700 on=page.jpg
2026-12-02 12:16:31 UTC  APPLY  places=18 changed=8 page_sha256=75bdd3e35e21a586dd09e118a9ab552d4952c7b25908fe3053734fdfae6f3d7d answers_sha256=3c30f8c88bf6882473a8fab7f4be1dba6c2ae1a42baebc26e9820c36ff7d56d8 unknown_commands=0
2026-12-02 12:16:32 UTC  DONE  all conditions hold
2026-12-02 12:17:15 UTC  DONE  all conditions hold
```
