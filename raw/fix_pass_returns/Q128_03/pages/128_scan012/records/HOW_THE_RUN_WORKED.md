# How the run worked: Q128_03_128_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_03_128_012

Page: cote 128, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:47 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=26
2026-12-02 12:34:23 UTC  CROP  P03 P03_c01.jpg scan_box=1354,201,1630,276 size=700x190
2026-12-02 12:34:23 UTC  CROP  P04 P04_c01.jpg scan_box=1037,288,1641,382 size=700x109
2026-12-02 12:34:23 UTC  CROP  P05 P05_c01.jpg scan_box=426,438,1120,531 size=700x94
2026-12-02 12:34:23 UTC  CROP  P08 P08_c01.jpg scan_box=616,722,753,803 size=700x414
2026-12-02 12:34:24 UTC  CROP  P09 P09_c01.jpg scan_box=1275,692,1522,774 size=700x232
2026-12-02 12:34:24 UTC  CROP  P10 P10_c01.jpg scan_box=984,780,1048,853 size=614x700
2026-12-02 12:34:24 UTC  CROP  P16 P16_c01.jpg scan_box=1218,1050,1381,1128 size=700x335
2026-12-02 12:34:24 UTC  CROP  P17 P17_c01.jpg scan_box=1515,1053,1641,1122 size=700x383
2026-12-02 12:34:24 UTC  CROP  P18 P18_c01.jpg scan_box=722,1197,806,1268 size=700x592
2026-12-02 12:34:24 UTC  CROP  P19 P19_c01.jpg scan_box=840,1175,1008,1255 size=700x333
2026-12-02 12:34:25 UTC  CROP  P21 P21_c01.jpg scan_box=1503,1140,1567,1202 size=700x678
2026-12-02 12:34:25 UTC  CROP  P23 P23_c01.jpg scan_box=785,1272,860,1338 size=700x616
2026-12-02 12:34:25 UTC  CROP  P24 P24_c01.jpg scan_box=1330,1245,1575,1326 size=700x231
2026-12-02 12:34:25 UTC  CROP  P27 P27_c01.jpg scan_box=53,1035,323,1269 size=700x607 on=G04
2026-12-02 12:35:34 UTC  READINGS  places=14 letters=27 seen_sha256=9a109d51bba7f7f79a153b00c5326dc6b919eaa1a74f120731d38dc22264772a
2026-12-02 12:38:30 UTC  APPLY  places=14 changed=7 page_sha256=ed2332cec68faf8140214733c4fccb1cd2ad0b1e89357b368805ee545c896dfb answers_sha256=593908532a8d3ce37b16df2f152aee9b70fcb5e77838f9e5bacb6d0d9365feee unknown_commands=0
2026-12-02 12:38:31 UTC  DONE  all conditions hold
2026-12-02 13:17:17 UTC  DONE  all conditions hold
```
