# How the run worked: Q157x2_48_157-2_241

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_48_157-2_241

Page: cote 157-2, scan 241. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:08 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=24
2026-12-03 16:10:05 UTC  CROP  P01 P01_c01.jpg scan_box=485,177,714,257 size=700x245
2026-12-03 16:10:05 UTC  CROP  P04 P04_c01.jpg scan_box=999,251,1582,330 size=700x95
2026-12-03 16:10:05 UTC  CROP  P05 P05_c01.jpg scan_box=598,340,814,416 size=700x246
2026-12-03 16:10:05 UTC  CROP  P06 P06_c01.jpg scan_box=1183,307,1649,382 size=700x113
2026-12-03 16:10:05 UTC  CROP  P08 P08_c01.jpg scan_box=764,387,1288,484 size=700x130
2026-12-03 16:10:06 UTC  CROP  P16 P16_c01.jpg scan_box=525,1778,1060,1951 size=700x226 on=G04
2026-12-03 16:10:06 UTC  CROP  P16 P16_c02.jpg scan_box=642,878,1318,1021 size=700x148
2026-12-03 16:10:06 UTC  CROP  P20 P20_c01.jpg scan_box=1130,1829,1352,1936 size=700x337
2026-12-03 16:10:06 UTC  CROP  P21 P21_c01.jpg scan_box=269,2043,802,2145 size=700x134
2026-12-03 16:10:06 UTC  CROP  P26 P26_c01.jpg scan_box=24,2044,297,2343 size=639x700
2026-12-03 16:13:06 UTC  READINGS  places=9 letters=9 seen_sha256=bc83d37957a578acbf732924e8ccccdb6f5a15a33b67b6eaea8fb3c1e85af860
2026-12-03 16:15:18 UTC  CROP  P16 P16_c03.jpg scan_box=1145,1042,1508,1156 size=700x220
2026-12-03 16:15:18 UTC  CROP  X01 X01_c01.jpg scan_box=616,261,787,337 size=700x311 on=G01
2026-12-03 16:18:39 UTC  APPLY  places=9 changed=8 page_sha256=6361d6ef41577ee3fc5df0db475e0b35d9daff2958a75debae5905852763665e answers_sha256=57dafb3c685747849b8572d043f4014b115be1a24d793713d97e2820be2c0139 unknown_commands=0
2026-12-03 16:18:40 UTC  DONE  all conditions hold
2026-12-03 16:27:41 UTC  DONE  all conditions hold
```
