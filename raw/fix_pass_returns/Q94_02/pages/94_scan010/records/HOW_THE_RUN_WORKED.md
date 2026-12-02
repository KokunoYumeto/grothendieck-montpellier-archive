# How the run worked: Q94_02_94_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q94_02_94_010

Page: cote 94, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:54 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-02 12:26:59 UTC  CROP  P01 P01_c01.jpg scan_box=535,140,797,228 size=700x235
2026-12-02 12:26:59 UTC  CROP  P01 P01_c02.jpg scan_box=842,140,1142,237 size=700x226
2026-12-02 12:26:59 UTC  CROP  P01 P01_c03.jpg scan_box=1228,137,1658,256 size=700x194
2026-12-02 12:26:59 UTC  CROP  P02 P02_c01.jpg scan_box=1311,296,1624,452 size=700x349 on=page.jpg
2026-12-02 12:27:00 UTC  CROP  P04 P04_c01.jpg scan_box=554,570,861,648 size=700x178
2026-12-02 12:27:00 UTC  CROP  P06 P06_c01.jpg scan_box=667,647,822,720 size=700x330
2026-12-02 12:27:00 UTC  CROP  P08 P08_c01.jpg scan_box=443,804,706,932 size=700x341
2026-12-02 12:27:00 UTC  CROP  P08 P08_c02.jpg scan_box=712,796,1099,933 size=700x248
2026-12-02 12:27:00 UTC  CROP  P11 P11_c01.jpg scan_box=999,1048,1308,1125 size=700x174
2026-12-02 12:27:01 UTC  CROP  P12 P12_c01.jpg scan_box=583,1232,946,1315 size=700x160
2026-12-02 12:27:01 UTC  CROP  P12 P12_c02.jpg scan_box=972,1229,1269,1315 size=700x203
2026-12-02 12:27:01 UTC  CROP  P18 P18_c01.jpg scan_box=1437,1688,1667,1774 size=700x262
2026-12-02 12:27:52 UTC  CROP  P01 P01_c04.jpg scan_box=1473,142,1660,232 size=700x337
2026-12-02 12:27:52 UTC  CROP  P12 P12_c03.jpg scan_box=1081,1239,1213,1301 size=700x329
2026-12-02 12:28:38 UTC  READINGS  places=9 letters=17 seen_sha256=474fa7e1a04675f10957d82b3414d5711326da29291f02640d4138373c4ff82f
2026-12-02 12:30:01 UTC  APPLY  places=9 changed=6 page_sha256=835e12442ca9e3302c35756be37bfe20ddadb26e080ac51ccfe90fa3a292dfe8 answers_sha256=55d0d93e0c49277ff11505d5dea72bb6aed67f68e73ed998f31f71a8d84016c8 unknown_commands=0
2026-12-02 12:30:01 UTC  DONE  all conditions hold
2026-12-02 12:45:34 UTC  APPLY  places=9 changed=6 page_sha256=835e12442ca9e3302c35756be37bfe20ddadb26e080ac51ccfe90fa3a292dfe8 answers_sha256=a0d07c46fe513de50d72d33e17d8910b772c5eb0b986c29fdf7970e36472bbca unknown_commands=0
2026-12-02 12:45:34 UTC  DONE  all conditions hold
2026-12-02 12:58:20 UTC  DONE  all conditions hold
```
