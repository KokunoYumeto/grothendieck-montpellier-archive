# How the run worked: Q157x2_33_157-2_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_33_157-2_167

Page: cote 157-2, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 18:54:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:49:49 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 18:50:33 UTC  CROP  P01 P01_c01.jpg scan_box=1533,65,1631,161 size=700x686
2026-12-03 18:50:33 UTC  CROP  P04 P04_c01.jpg scan_box=802,445,1187,551 size=700x193
2026-12-03 18:50:33 UTC  CROP  P05 P05_c01.jpg scan_box=1371,418,1667,505 size=700x206
2026-12-03 18:50:34 UTC  CROP  P05 P05_c02.jpg scan_box=278,543,718,686 size=700x228
2026-12-03 18:50:34 UTC  CROP  P07 P07_c01.jpg scan_box=466,693,787,783 size=700x196
2026-12-03 18:50:34 UTC  CROP  P10 P10_c01.jpg scan_box=671,1350,967,1442 size=700x218
2026-12-03 18:50:34 UTC  CROP  P11 P11_c01.jpg scan_box=461,1741,653,1813 size=700x262
2026-12-03 18:50:34 UTC  CROP  P12 P12_c01.jpg scan_box=270,1939,388,2037 size=700x581
2026-12-03 18:50:35 UTC  CROP  P12 P12_c02.jpg scan_box=639,1921,1037,2024 size=700x181
2026-12-03 18:51:47 UTC  READINGS  places=7 letters=7 seen_sha256=3467333bd02d5d91c9e6dd41591a07489196f6d069bf4ee9700c07261da0ca44
2026-12-03 18:53:42 UTC  APPLY  places=7 changed=6 page_sha256=e703103cb115e52b50e487775a3572063ce87dc40af0126912dce577c2416123 answers_sha256=fbcfc8a3ac3c1e05e5ced29748766f5673646d59aa2b2f029988c5f95e8ebf8d unknown_commands=0
2026-12-03 18:53:42 UTC  DONE  all conditions hold
2026-12-03 18:54:02 UTC  DONE  all conditions hold
```
