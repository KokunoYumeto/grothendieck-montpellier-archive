# How the run worked: Q157x4_59_157-4_296

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_59_157-4_296

Page: cote 157-4, scan 296. Written by tools/done.py from out/progress.log, 2026-12-03 19:08:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:03:38 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-03 19:04:39 UTC  CROP  P01 P01_c01.jpg scan_box=1001,194,1188,290 size=700x359 on=G01
2026-12-03 19:04:39 UTC  CROP  P07 P07_c01.jpg scan_box=239,1723,1084,1934 size=700x175 on=G03
2026-12-03 19:04:39 UTC  CROP  P09 P09_c01.jpg scan_box=629,1364,1031,1604 size=700x418 on=G03
2026-12-03 19:04:39 UTC  CROP  P10 P10_c01.jpg scan_box=351,1507,486,1595 size=700x456 on=G03
2026-12-03 19:04:39 UTC  CROP  P16 P16_c01.jpg scan_box=1132,1853,1422,1986 size=700x321 on=G04
2026-12-03 19:05:30 UTC  READINGS  places=5 letters=5 seen_sha256=cdd0e03bda3cfbed2db7a121bb3d41e48d1c060f563bd910b476a112e3dbbd41
2026-12-03 19:07:16 UTC  CROP  P07 P07_c02.jpg scan_box=244,1746,356,1856 size=700x688 on=G03
2026-12-03 19:07:17 UTC  CROP  X01 X01_c01.jpg scan_box=632,23,772,139 size=700x580 on=page.jpg
2026-12-03 19:08:41 UTC  APPLY  places=5 changed=3 page_sha256=a893fc5f847c5f7cb0ea520dd07c99861982df803d06fe6df09e59a0c8c122f8 answers_sha256=ee9d5f9a148e8541f5ce9067dc516857e69a73823a5c10a055c84049f1be80d2 unknown_commands=0
2026-12-03 19:08:41 UTC  DONE  all conditions hold
```
