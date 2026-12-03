# How the run worked: Q157x4_37_157-4_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_37_157-4_184

Page: cote 157-4, scan 184. Written by tools/done.py from out/progress.log, 2026-12-03 19:02:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:52:58 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-03 18:54:00 UTC  CROP  P01 P01_c01.jpg scan_box=246,104,355,204 size=700x642
2026-12-03 18:54:00 UTC  CROP  P01 P01_c02.jpg scan_box=530,81,675,189 size=700x521
2026-12-03 18:54:01 UTC  CROP  P08 P08_c01.jpg scan_box=439,526,796,620 size=700x184
2026-12-03 18:54:01 UTC  CROP  P09 P09_c01.jpg scan_box=260,542,568,662 size=700x273
2026-12-03 18:54:01 UTC  CROP  P13 P13_c01.jpg scan_box=640,1364,1171,1664 size=700x395
2026-12-03 18:54:01 UTC  CROP  P18 P18_c01.jpg scan_box=18,199,256,674 size=351x700 on=G01
2026-12-03 18:54:26 UTC  CROP  P09 P09_c02.jpg scan_box=256,622,552,706 size=700x199
2026-12-03 18:56:01 UTC  READINGS  places=5 letters=5 seen_sha256=d74f3ba0e32225cf2477f4d897916b4bfd2f635724fae9ee0ef7619f0d39eb68
2026-12-03 18:57:35 UTC  CROP  X01 X01_c01.jpg scan_box=761,68,1485,185 size=700x113 on=G01
2026-12-03 18:57:35 UTC  CROP  X02 X02_c01.jpg scan_box=605,1773,786,1891 size=700x456 on=G04
2026-12-03 19:02:16 UTC  APPLY  places=5 changed=5 page_sha256=0bccad069ee1c5b8b6fe59d5d6de0ca8cf4b93349eede1bb3c6b3dd3514c8935 answers_sha256=08f3c79d73d5f2ffffab307cf9c19fc10b234f7fbc4f5953d7b414d9e17fc378 unknown_commands=0
2026-12-03 19:02:16 UTC  DONE  all conditions hold
```
