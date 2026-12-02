# How the run worked: Q89_03_89_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_03_89_016

Page: cote 89, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:12 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-02 12:35:02 UTC  CROP  P03 P03_c01.jpg scan_box=1253,64,1663,203 size=700x237
2026-12-02 12:35:02 UTC  CROP  P04 P04_c01.jpg scan_box=1186,183,1422,265 size=700x243
2026-12-02 12:35:02 UTC  CROP  P05 P05_c01.jpg scan_box=541,237,861,358 size=700x265
2026-12-02 12:35:02 UTC  CROP  P06 P06_c01.jpg scan_box=219,369,538,449 size=700x176
2026-12-02 12:35:02 UTC  CROP  P07 P07_c01.jpg scan_box=163,432,390,533 size=700x311
2026-12-02 12:35:02 UTC  CROP  P07 P07_c02.jpg scan_box=1245,418,1515,513 size=700x246
2026-12-02 12:35:02 UTC  CROP  P08 P08_c01.jpg scan_box=203,629,619,724 size=700x160
2026-12-02 12:35:03 UTC  CROP  P08 P08_c02.jpg scan_box=620,633,942,723 size=700x196
2026-12-02 12:35:03 UTC  CROP  P13 P13_c01.jpg scan_box=344,1336,536,1450 size=700x416
2026-12-02 12:35:03 UTC  CROP  P18 P18_c01.jpg scan_box=537,1658,828,1789 size=700x315
2026-12-02 12:35:03 UTC  CROP  P18 P18_c02.jpg scan_box=859,1640,1291,1768 size=700x207
2026-12-02 12:35:03 UTC  CROP  P19 P19_c01.jpg scan_box=564,1814,994,1977 size=700x265
2026-12-02 12:35:04 UTC  CROP  P19 P19_c02.jpg scan_box=1069,1790,1521,1952 size=700x251
2026-12-02 12:35:04 UTC  CROP  P21 P21_c01.jpg scan_box=455,2080,1013,2192 size=700x141
2026-12-02 12:35:04 UTC  CROP  P21 P21_c02.jpg scan_box=1138,2070,1421,2193 size=700x304
2026-12-02 12:36:19 UTC  READINGS  places=10 letters=20 seen_sha256=cae644e1f8fdfadecc3b86e3f3f0dd40b89028f13e426d17494d2751469c26a6
2026-12-02 12:37:34 UTC  CROP  P21 P21_c03.jpg scan_box=1012,2096,1124,2171 size=700x469
2026-12-02 12:39:41 UTC  APPLY  places=10 changed=4 page_sha256=9cd97a3284a8d11ac0c275f67f2891ee82fdf5822e2cf19688569b958852ce76 answers_sha256=08c8d8f85f3e914300fca4eb1a9977d7b8dbac6e61f67f2af5a57efa4e54466a unknown_commands=0
2026-12-02 12:39:41 UTC  DONE  all conditions hold
2026-12-02 12:52:55 UTC  DONE  all conditions hold
```
