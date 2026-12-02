# How the run worked: Q134x2_20_134-2_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_20_134-2_032

Page: cote 134-2, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P21 (none (G08 x1.00)).

## The log

```
2026-12-02 13:37:22 UTC  PLACES  places=7 pictures=9 his=0 placed_by_map=26
2026-12-02 13:38:43 UTC  CROP  P01 P01_c01.jpg scan_box=1249,112,1443,164 size=700x188
2026-12-02 13:38:43 UTC  CROP  P02 P02_c01.jpg scan_box=512,166,660,218 size=700x246
2026-12-02 13:38:43 UTC  CROP  P18 P18_c01.jpg scan_box=841,1437,1098,1491 size=700x147
2026-12-02 13:38:43 UTC  CROP  P20 P20_c01.jpg scan_box=1566,1472,1673,1554 size=700x536
2026-12-02 13:38:43 UTC  CROP  P24 P24_c01.jpg scan_box=1521,2070,1675,2132 size=700x282
2026-12-02 13:38:44 UTC  CROP  P25 P25_c01.jpg scan_box=1595,2143,1674,2194 size=700x452
2026-12-02 13:38:44 UTC  CROP  P29 P29_c01.jpg scan_box=40,1761,262,1991 size=676x700 on=G08
2026-12-02 13:38:44 UTC  CROP  P03 P03_c01.jpg scan_box=891,220,1010,278 size=700x341 on=G01
2026-12-02 13:39:57 UTC  READINGS  places=7 letters=7 seen_sha256=2af83af5455f7dea8ddf7cd1eff3563893907fb460ee98af54ad7964b730c0e6
2026-12-02 13:41:58 UTC  CROP  X01 X01_c01.jpg scan_box=808,39,886,109 size=700x628 on=G01
2026-12-02 13:43:14 UTC  CROP  X05 X05_c01.jpg scan_box=1002,2198,1070,2258 size=700x618 on=G09
2026-12-02 13:44:29 UTC  APPLY  places=7 changed=10 page_sha256=136facdf33b5daa875d0b6d449538587ee331d5428873baaba22120d0df67033 answers_sha256=549456a1508e69bca849383aba39bdccc0422db91af366b78ece62154ee5b091 unknown_commands=0
2026-12-02 13:44:29 UTC  DONE  all conditions hold
2026-12-02 14:19:22 UTC  DONE  all conditions hold
```
