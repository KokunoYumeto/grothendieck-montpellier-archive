# How the run worked: Q157x5_14_157-5_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_14_157-5_070

Page: cote 157-5, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=24
2026-12-03 20:40:14 UTC  CROP  P05 P05_c01.jpg scan_box=1213,269,1453,377 size=700x315
2026-12-03 20:40:14 UTC  CROP  P09 P09_c01.jpg scan_box=621,515,888,616 size=700x265
2026-12-03 20:40:14 UTC  CROP  P11 P11_c01.jpg scan_box=1512,668,1639,752 size=700x463
2026-12-03 20:40:15 UTC  CROP  P12 P12_c01.jpg scan_box=728,819,875,907 size=700x419
2026-12-03 20:40:15 UTC  CROP  P15 P15_c01.jpg scan_box=1259,905,1519,982 size=700x207
2026-12-03 20:40:15 UTC  CROP  P16 P16_c01.jpg scan_box=748,1092,980,1213 size=700x365
2026-12-03 20:40:15 UTC  CROP  P16 P16_c02.jpg scan_box=788,1220,967,1328 size=700x422
2026-12-03 20:40:15 UTC  CROP  P16 P16_c03.jpg scan_box=966,1105,1185,1211 size=700x339
2026-12-03 20:40:15 UTC  CROP  P18 P18_c01.jpg scan_box=597,1816,856,1915 size=700x268
2026-12-03 20:40:15 UTC  CROP  P20 P20_c01.jpg scan_box=311,2119,475,2203 size=700x359
2026-12-03 20:40:15 UTC  CROP  P21 P21_c01.jpg scan_box=763,2157,1031,2220 size=700x165
2026-12-03 20:40:15 UTC  CROP  P22 P22_c01.jpg scan_box=472,2228,882,2301 size=700x125
2026-12-03 20:40:15 UTC  CROP  P03 P03_c01.jpg scan_box=248,321,636,412 size=700x164
2026-12-03 20:42:00 UTC  READINGS  places=10 letters=10 seen_sha256=e507b66ccadec7070f743460c72344d924bd3d40e7c68a4cd3a73664b3f5deaa
2026-12-03 20:42:36 UTC  APPLY  places=10 changed=8 page_sha256=f4a009964c7a47ea95fedea36ea05f1e2ed2178d777147d64997a3606c89a83f answers_sha256=9459f3916f428c6e70ffebb7ac143f058e38646b708928d9b1ecc0764a1536f6 unknown_commands=0
2026-12-03 20:42:37 UTC  DONE  all conditions hold
2026-12-03 20:47:09 UTC  DONE  all conditions hold
```
