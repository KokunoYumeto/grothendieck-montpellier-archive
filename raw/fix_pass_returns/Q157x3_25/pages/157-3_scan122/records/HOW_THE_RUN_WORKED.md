# How the run worked: Q157x3_25_157-3_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_25_157-3_122

Page: cote 157-3, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 17:02:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:57:06 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=24
2026-12-03 16:57:56 UTC  CROP  P04 P04_c01.jpg scan_box=560,366,850,448 size=700x198
2026-12-03 16:57:56 UTC  CROP  P04 P04_c02.jpg scan_box=905,338,1137,444 size=700x320
2026-12-03 16:57:57 UTC  CROP  P05 P05_c01.jpg scan_box=560,483,818,560 size=700x209
2026-12-03 16:57:57 UTC  CROP  P05 P05_c02.jpg scan_box=901,508,1174,653 size=700x372
2026-12-03 16:57:57 UTC  CROP  P09 P09_c01.jpg scan_box=1259,1205,1591,1310 size=700x221
2026-12-03 16:57:57 UTC  CROP  P10 P10_c01.jpg scan_box=1015,1359,1107,1426 size=700x510
2026-12-03 16:57:58 UTC  CROP  P11 P11_c01.jpg scan_box=508,1486,624,1553 size=700x404
2026-12-03 16:57:58 UTC  CROP  P16 P16_c01.jpg scan_box=609,1548,767,1634 size=700x381
2026-12-03 16:57:58 UTC  CROP  P17 P17_c01.jpg scan_box=1015,1535,1120,1610 size=700x500
2026-12-03 16:57:58 UTC  CROP  P18 P18_c01.jpg scan_box=1160,1579,1357,1690 size=700x394
2026-12-03 16:57:59 UTC  CROP  P19 P19_c01.jpg scan_box=244,1865,527,1929 size=700x158 on=G05
2026-12-03 16:57:59 UTC  CROP  P24 P24_c01.jpg scan_box=656,2012,769,2085 size=700x452
2026-12-03 16:59:00 UTC  READINGS  places=10 letters=10 seen_sha256=8217a6bef4457ff1127e8e27d73b289a8d1c47ecb7bc362981060740d2b1dd60
2026-12-03 17:02:20 UTC  APPLY  places=10 changed=8 page_sha256=bd30ac588e42afa5f6c68538c18c12af18f81290e59b30ab9253d89a27cf102d answers_sha256=37c7b57f9d5a206f222fedf639193aa1c38053c2e7c6f5fad00e1c16170e4d4d unknown_commands=0
2026-12-03 17:02:20 UTC  DONE  all conditions hold
```
