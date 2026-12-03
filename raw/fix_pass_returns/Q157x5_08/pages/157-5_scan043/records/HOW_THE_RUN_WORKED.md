# How the run worked: Q157x5_08_157-5_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_08_157-5_043

Page: cote 157-5, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:41 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=11
2026-12-03 18:30:52 UTC  CROP  P02 P02_c01.jpg scan_box=1223,310,1640,406 size=700x161
2026-12-03 18:30:52 UTC  CROP  P03 P03_c01.jpg scan_box=658,473,749,570 size=657x700
2026-12-03 18:30:52 UTC  CROP  P04 P04_c01.jpg scan_box=1358,464,1645,571 size=700x261 on=G01
2026-12-03 18:30:52 UTC  CROP  P05 P05_c01.jpg scan_box=1012,1444,1126,1529 size=700x522 on=G03
2026-12-03 18:30:52 UTC  CROP  P09 P09_c01.jpg scan_box=420,1781,558,1880 size=700x502
2026-12-03 18:30:52 UTC  CROP  P12 P12_c01.jpg scan_box=123,63,239,164 size=700x609 on=page.jpg
2026-12-03 18:30:53 UTC  CROP  P12 P12_c02.jpg scan_box=1524,11,1652,156 size=618x700 on=page.jpg
2026-12-03 18:31:52 UTC  CROP  P04 P04_c02.jpg scan_box=572,582,717,670 size=700x425 on=G01
2026-12-03 18:32:16 UTC  READINGS  places=6 letters=6 seen_sha256=e1fede2722fc06e902f60caba0c1e4d5ca093af0bf0c0b75d493c125d6b9b48c
2026-12-03 18:36:47 UTC  APPLY  places=6 changed=6 page_sha256=f4596fd7f7b1d718b2e79ad85a0743a3ffec6e1b1cdef59211a64f854bc41777 answers_sha256=d2de8212931927dc2578bccdf0bfeb5ef12d098db513b6c3a8cbc296928ee1a2 unknown_commands=0
2026-12-03 18:36:48 UTC  DONE  all conditions hold
2026-12-03 18:37:20 UTC  DONE  all conditions hold
```
