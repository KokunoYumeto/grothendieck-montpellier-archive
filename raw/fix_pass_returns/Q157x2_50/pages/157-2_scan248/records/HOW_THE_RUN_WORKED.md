# How the run worked: Q157x2_50_157-2_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_50_157-2_248

Page: cote 157-2, scan 248. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:34 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 15:29:38 UTC  CROP  P01 P01_c01.jpg scan_box=740,88,885,188 size=700x483
2026-12-03 15:29:38 UTC  CROP  P01 P01_c02.jpg scan_box=1109,119,1291,189 size=700x269
2026-12-03 15:29:39 UTC  CROP  P02 P02_c01.jpg scan_box=615,293,729,377 size=700x516
2026-12-03 15:29:40 UTC  CROP  P02 P02_c02.jpg scan_box=1187,251,1365,353 size=700x401
2026-12-03 15:29:40 UTC  CROP  P03 P03_c01.jpg scan_box=245,559,921,687 size=700x133
2026-12-03 15:29:40 UTC  CROP  P05 P05_c01.jpg scan_box=410,714,946,838 size=700x162
2026-12-03 15:29:40 UTC  CROP  P10 P10_c01.jpg scan_box=488,1148,854,1262 size=700x218
2026-12-03 15:29:40 UTC  CROP  P12 P12_c01.jpg scan_box=244,1370,449,1463 size=700x318
2026-12-03 15:29:41 UTC  CROP  P17 P17_c01.jpg scan_box=403,1609,719,1712 size=700x228
2026-12-03 15:29:41 UTC  CROP  P20 P20_c01.jpg scan_box=714,1772,907,1849 size=700x279
2026-12-03 15:29:41 UTC  CROP  P22 P22_c01.jpg scan_box=244,2222,483,2334 size=700x328
2026-12-03 15:29:42 UTC  CROP  P23 P23_c01.jpg scan_box=11,1872,523,2343 size=700x644 on=page.jpg
2026-12-03 15:29:42 UTC  CROP  P23 P23_c02.jpg scan_box=351,1653,738,2120 size=580x700 on=page.jpg
2026-12-03 15:31:17 UTC  READINGS  places=10 letters=10 seen_sha256=e605bf40ad9ca4f7a8e90d345a54c954d7a96dbb6909566ec9134c721bd2ee2d
2026-12-03 15:33:50 UTC  CROP  X01 X01_c01.jpg scan_box=798,727,934,783 size=700x288 on=G02
2026-12-03 15:35:03 UTC  APPLY  places=10 changed=9 page_sha256=bab2af0dac9be572649737241540867a6631d24d5ab7f10a173b85b9d1a6b8e0 answers_sha256=fc3a193172ead7c828ebce92fbfe26c8d1927d9c8bdfcb513de2adf1ef7828f5 unknown_commands=0
2026-12-03 15:35:03 UTC  DONE  all conditions hold
```
