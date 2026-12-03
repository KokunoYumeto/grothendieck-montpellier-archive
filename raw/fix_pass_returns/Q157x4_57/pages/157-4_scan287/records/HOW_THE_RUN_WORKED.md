# How the run worked: Q157x4_57_157-4_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_57_157-4_287

Page: cote 157-4, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 16:32:03 UTC.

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
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:30 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=17
2026-12-03 16:03:26 UTC  CROP  P02 P02_c01.jpg scan_box=1134,234,1416,300 size=700x164
2026-12-03 16:03:27 UTC  CROP  P02 P02_c02.jpg scan_box=738,278,1050,389 size=700x249
2026-12-03 16:03:27 UTC  CROP  P05 P05_c01.jpg scan_box=536,631,1069,738 size=700x141
2026-12-03 16:03:27 UTC  CROP  P05 P05_c02.jpg scan_box=1158,612,1564,720 size=700x186
2026-12-03 16:03:27 UTC  CROP  P08 P08_c01.jpg scan_box=251,1031,523,1113 size=700x211
2026-12-03 16:03:27 UTC  CROP  P11 P11_c01.jpg scan_box=1223,1441,1337,1521 size=700x491
2026-12-03 16:03:28 UTC  CROP  P15 P15_c01.jpg scan_box=1131,1857,1371,1929 size=700x210
2026-12-03 16:03:28 UTC  CROP  P16 P16_c01.jpg scan_box=408,2014,632,2120 size=700x331
2026-12-03 16:03:28 UTC  CROP  P17 P17_c01.jpg scan_box=793,2146,1071,2230 size=700x212
2026-12-03 16:03:57 UTC  CROP  P05 P05_c03.jpg scan_box=1497,590,1665,773 size=643x700 on=page.jpg
2026-12-03 16:04:13 UTC  READINGS  places=7 letters=7 seen_sha256=cebea1531d25de7a8910d5cb60ed30ecb44831ecd1c1acb9755c4d00e944cfbc
2026-12-03 16:05:41 UTC  APPLY  places=7 changed=7 page_sha256=cadaa732a053bfd514d370b58b69beb3a02554867678e65eec6aaddd0b501667 answers_sha256=ef8f63bcb751cd63a326f5a2d6ab9377f7050fd873d919e0e24a24c0af60b4e9 unknown_commands=0
2026-12-03 16:05:41 UTC  DONE  all conditions hold
2026-12-03 16:32:03 UTC  DONE  all conditions hold
```
