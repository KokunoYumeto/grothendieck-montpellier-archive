# How the run worked: Q157x5_21_157-5_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_21_157-5_108

Page: cote 157-5, scan 108. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 2 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:29 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=24
2026-12-03 20:12:37 UTC  CROP  P01 P01_c01.jpg scan_box=235,70,1000,353 size=700x259
2026-12-03 20:12:38 UTC  CROP  P01 P01_c02.jpg scan_box=976,71,1682,331 size=700x258
2026-12-03 20:12:38 UTC  CROP  P01 P01_c03.jpg scan_box=567,312,1110,423 size=700x143
2026-12-03 20:12:38 UTC  CROP  P07 P07_c01.jpg scan_box=215,903,539,1014 size=700x240
2026-12-03 20:12:38 UTC  CROP  P07 P07_c02.jpg scan_box=653,824,1327,976 size=700x158
2026-12-03 20:12:38 UTC  CROP  P11 P11_c01.jpg scan_box=1110,1201,1423,1369 size=700x376
2026-12-03 20:12:38 UTC  CROP  P16 P16_c01.jpg scan_box=614,1811,1183,1993 size=700x224
2026-12-03 20:12:38 UTC  CROP  P17 P17_c01.jpg scan_box=478,1975,827,2100 size=700x251
2026-12-03 20:12:38 UTC  CROP-REFUSED  P16 used=8 cap=8
2026-12-03 20:12:38 UTC  CROP-REFUSED  P19 used=8 cap=8
2026-12-03 20:12:50 UTC  READINGS  places=6 letters=6 seen_sha256=c503c32d2b63fd66f7faf49daff1954590309e6de0ca83b9119ed644e6e221cf
2026-12-03 20:12:55 UTC  CROP  P23 P23_c01.jpg scan_box=389,2238,599,2342 size=700x347
2026-12-03 20:12:55 UTC  CROP  P20 P20_c01.jpg scan_box=503,2137,826,2248 size=700x241
2026-12-03 20:13:23 UTC  APPLY  places=6 changed=3 page_sha256=02f16940760be9bfebe4c1c2414ac09bdc82d184348d60842930ce7c57bb9da9 answers_sha256=be23ba02373bceb930a02a6ca9ed76359c74af4608226b04f655260ff513a8bf unknown_commands=0
2026-12-03 20:13:23 UTC  DONE  all conditions hold
2026-12-03 20:14:52 UTC  DONE  all conditions hold
```
