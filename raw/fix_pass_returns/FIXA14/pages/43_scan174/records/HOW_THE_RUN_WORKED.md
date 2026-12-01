# How the run worked: FIXA14_43_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA14_43_174

Page: cote 43, scan 174. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:53 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-01 11:09:07 UTC  CROP  P01 P01_c01.jpg scan_box=177,56,286,146 size=700x578
2026-12-01 11:09:08 UTC  CROP  P01 P01_c02.jpg scan_box=456,78,549,158 size=700x602
2026-12-01 11:09:08 UTC  CROP  P01 P01_c03.jpg scan_box=642,65,788,156 size=700x436
2026-12-01 11:09:17 UTC  READINGS  places=1 letters=2 seen_sha256=e5143d0b2417ff402454bc41260338f76a1762f129f295daf2752a0d8fb58db5
2026-12-01 11:09:34 UTC  APPLY  places=1 changed=1 page_sha256=e72ff3d86f60d51264e35adf07c7a6127e1f9741a7a1bc2a980d28fac2653879 answers_sha256=3aaa57f29bc84b25fe132b70e305cae5c3db7f59d510191e02f9a50abaf6cdab unknown_commands=0
2026-12-01 11:09:34 UTC  DONE  all conditions hold
2026-12-01 11:19:21 UTC  DONE  all conditions hold
```
