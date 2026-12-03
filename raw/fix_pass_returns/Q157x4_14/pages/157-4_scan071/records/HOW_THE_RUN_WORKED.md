# How the run worked: Q157x4_14_157-4_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_14_157-4_071

Page: cote 157-4, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 17:34:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:29:01 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=20
2026-12-03 17:29:57 UTC  CROP  P02 P02_c01.jpg scan_box=917,179,1229,293 size=700x256
2026-12-03 17:29:57 UTC  CROP  P05 P05_c01.jpg scan_box=560,460,939,568 size=700x199
2026-12-03 17:29:58 UTC  CROP  P06 P06_c01.jpg scan_box=640,674,983,905 size=700x471
2026-12-03 17:29:58 UTC  CROP  P06 P06_c02.jpg scan_box=943,734,1151,1010 size=528x700
2026-12-03 17:29:59 UTC  CROP  P07 P07_c01.jpg scan_box=983,1158,1277,1292 size=700x319
2026-12-03 17:29:59 UTC  CROP  P12 P12_c01.jpg scan_box=1140,1697,1452,1797 size=700x224
2026-12-03 17:30:00 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1684,1657,1791 size=700x357
2026-12-03 17:30:00 UTC  CROP  P16 P16_c01.jpg scan_box=1527,1766,1664,1872 size=700x542
2026-12-03 17:30:01 UTC  CROP  P19 P19_c01.jpg scan_box=335,2207,434,2309 size=679x700
2026-12-03 17:30:01 UTC  CROP  P20 P20_c01.jpg scan_box=1201,2200,1315,2306 size=700x651
2026-12-03 17:31:22 UTC  READINGS  places=9 letters=9 seen_sha256=7c668bef0937df7883a122eb1b2a444155280c351f3855e4866584ad28302dd8
2026-12-03 17:32:34 UTC  CROP  X01 X01_c01.jpg scan_box=1288,1790,1367,1872 size=674x700 on=G03
2026-12-03 17:34:19 UTC  APPLY  places=9 changed=10 page_sha256=8a1b41ad272bad5a1e141041ab5f68d8d36102148de05cf3558e9ce012d71b3a answers_sha256=e65ddd911fc23004b0776e15e3d2e99195b37ce5d5452f090a5cf41acd05f80e unknown_commands=0
2026-12-03 17:34:19 UTC  DONE  all conditions hold
2026-12-03 17:34:35 UTC  DONE  all conditions hold
```
