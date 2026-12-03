# How the run worked: Q157x2_82_157-2_411

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_82_157-2_411

Page: cote 157-2, scan 411. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:51 UTC.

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
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:09 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=21
2026-12-03 16:09:36 UTC  CROP  P05 P05_c01.jpg scan_box=677,446,989,541 size=700x213
2026-12-03 16:09:36 UTC  CROP  P09 P09_c01.jpg scan_box=1153,867,1266,943 size=700x471
2026-12-03 16:09:36 UTC  CROP  P14 P14_c01.jpg scan_box=321,1170,896,1299 size=700x157
2026-12-03 16:09:36 UTC  CROP  P15 P15_c01.jpg scan_box=201,1290,653,1397 size=700x166
2026-12-03 16:09:37 UTC  CROP  P19 P19_c01.jpg scan_box=230,1743,410,1839 size=700x373
2026-12-03 16:09:37 UTC  CROP  P22 P22_c01.jpg scan_box=23,1147,446,1546 size=700x660 on=page.jpg
2026-12-03 16:09:37 UTC  CROP  P22 P22_c02.jpg scan_box=11,1422,490,1781 size=700x525 on=page.jpg
2026-12-03 16:09:37 UTC  CROP  P23 P23_c01.jpg scan_box=15,1633,514,2076 size=700x621 on=page.jpg
2026-12-03 16:11:47 UTC  READINGS  places=7 letters=7 seen_sha256=313ed5955b6aa1482320a572a6845eeafe7136ba7c9894a453aec846db254f6a
2026-12-03 16:13:04 UTC  CROP  P23 P23_c02.jpg scan_box=187,1703,482,1847 size=700x342 on=G04
2026-12-03 16:15:19 UTC  CROP  X01 X01_c01.jpg scan_box=151,1538,282,1646 size=700x577 on=G03
2026-12-03 16:16:49 UTC  APPLY  places=7 changed=8 page_sha256=1b501cd9f027c35da5eb5f9717880fda48d9a86917b00f7d79e3a222d787822e answers_sha256=6808b2ae25be0dc2ae7b98d63e48c64426a797ce59be09c444748f247e267b10 unknown_commands=0
2026-12-03 16:16:49 UTC  DONE  all conditions hold
2026-12-03 16:24:51 UTC  DONE  all conditions hold
```
