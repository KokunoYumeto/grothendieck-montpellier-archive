# How the run worked: Q157x5_74_157-5_373

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_74_157-5_373

Page: cote 157-5, scan 373. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:37 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=20
2026-12-03 20:15:51 UTC  CROP  P04 P04_c01.jpg scan_box=1131,417,1667,549 size=700x172
2026-12-03 20:15:51 UTC  CROP  P09 P09_c01.jpg scan_box=517,897,684,1041 size=700x604
2026-12-03 20:15:51 UTC  CROP  P11 P11_c01.jpg scan_box=487,997,635,1126 size=700x610
2026-12-03 20:15:51 UTC  CROP  P16 P16_c01.jpg scan_box=197,1395,817,1772 size=700x426
2026-12-03 20:15:52 UTC  CROP  P16 P16_c02.jpg scan_box=714,1493,1336,1867 size=700x421
2026-12-03 20:15:52 UTC  CROP  P16 P16_c03.jpg scan_box=205,1730,794,2001 size=700x322
2026-12-03 20:15:52 UTC  CROP  P16 P16_c04.jpg scan_box=970,1679,1652,2005 size=700x335
2026-12-03 20:15:52 UTC  CROP  P18 P18_c01.jpg scan_box=274,2066,597,2223 size=700x340
2026-12-03 20:15:52 UTC  CROP  P21 P21_c01.jpg scan_box=3,1998,303,2345 size=605x700
2026-12-03 20:15:52 UTC  CROP  P22 P22_c01.jpg scan_box=1100,2117,1647,2353 size=700x302
2026-12-03 20:16:09 UTC  READINGS  places=7 letters=7 seen_sha256=959fd98565f50a80e8a5e42e208dce243635b5a58e5e64b5e368baa200d09d8b
2026-12-03 20:16:49 UTC  APPLY  places=7 changed=6 page_sha256=e04de97a7480bb827fa4cc759cd50a17d30d37673fe425181583acfcdda489c0 answers_sha256=217f1aaa234afe23dfe20c5b2426eac2c92afcf067e5cb343136db5560c6902c unknown_commands=0
2026-12-03 20:16:49 UTC  DONE  all conditions hold
2026-12-03 20:18:41 UTC  DONE  all conditions hold
```
