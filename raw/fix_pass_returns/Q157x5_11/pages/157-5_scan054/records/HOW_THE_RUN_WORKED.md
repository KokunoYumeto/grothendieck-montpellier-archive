# How the run worked: Q157x5_11_157-5_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_11_157-5_054

Page: cote 157-5, scan 54. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:49 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=19
2026-12-03 15:37:27 UTC  CROP  P01 P01_c01.jpg scan_box=1127,82,1326,161 size=700x278
2026-12-03 15:37:28 UTC  CROP  P07 P07_c01.jpg scan_box=682,994,855,1074 size=700x324
2026-12-03 15:37:28 UTC  CROP  P08 P08_c01.jpg scan_box=1071,938,1399,1019 size=700x173
2026-12-03 15:37:28 UTC  CROP  P10 P10_c01.jpg scan_box=901,1168,1131,1254 size=700x262
2026-12-03 15:37:29 UTC  CROP  P12 P12_c01.jpg scan_box=1212,1193,1342,1278 size=700x458
2026-12-03 15:37:29 UTC  CROP  P16 P16_c01.jpg scan_box=1365,1696,1560,1775 size=700x284
2026-12-03 15:37:29 UTC  CROP  P18 P18_c01.jpg scan_box=376,2260,483,2323 size=700x412
2026-12-03 15:37:51 UTC  CROP  P17 P17_c01.jpg scan_box=231,1966,431,2066 size=700x350 on=page.jpg
2026-12-03 15:38:38 UTC  READINGS  places=8 letters=8 seen_sha256=80c94bcf60534af785db4c508f296be2a97cf2d61284f63ea9733dbff9353183
2026-12-03 15:39:38 UTC  CROP  P16 P16_c02.jpg scan_box=1500,1717,1552,1775 size=628x700
2026-12-03 15:40:31 UTC  APPLY  places=8 changed=8 page_sha256=6dd1086f5d999555d25a3aa7ace89505100e7398d0b88901f60ba22e789fffa0 answers_sha256=a126e5fa969d58fde6f7de27809241b685316d1a0ab48543d58ba51ff2178233 unknown_commands=0
2026-12-03 15:40:31 UTC  DONE  all conditions hold
```
