# How the run worked: Q157x3_63_157-3_316

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_63_157-3_316

Page: cote 157-3, scan 316. Written by tools/done.py from out/progress.log, 2026-12-03 18:35:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:34 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-03 18:26:24 UTC  CROP  P02 P02_c01.jpg scan_box=619,262,861,365 size=700x298
2026-12-03 18:26:24 UTC  CROP  P04 P04_c01.jpg scan_box=563,452,676,538 size=700x533
2026-12-03 18:26:24 UTC  CROP  P05 P05_c01.jpg scan_box=1074,445,1233,524 size=700x348
2026-12-03 18:26:24 UTC  CROP  P06 P06_c01.jpg scan_box=240,525,519,684 size=700x399
2026-12-03 18:26:24 UTC  CROP  P08 P08_c01.jpg scan_box=196,676,688,793 size=700x166 on=page.jpg
2026-12-03 18:26:25 UTC  CROP  P10 P10_c01.jpg scan_box=553,1490,1039,1823 size=700x480
2026-12-03 18:26:25 UTC  CROP  P10 P10_c02.jpg scan_box=548,1681,1055,2017 size=700x464
2026-12-03 18:26:25 UTC  CROP  P11 P11_c01.jpg scan_box=426,2046,506,2116 size=700x612
2026-12-03 18:26:25 UTC  CROP  P13 P13_c01.jpg scan_box=899,2060,1170,2183 size=700x318
2026-12-03 18:26:25 UTC  CROP  P15 P15_c01.jpg scan_box=140,104,780,717 size=700x670 on=page.jpg
2026-12-03 18:26:25 UTC  CROP  P15 P15_c02.jpg scan_box=8,908,444,1557 size=470x700 on=page.jpg
2026-12-03 18:28:32 UTC  CROP  P15 P15_c03.jpg scan_box=16,348,616,961 size=685x700 on=page.jpg
2026-12-03 18:29:16 UTC  READINGS  places=9 letters=9 seen_sha256=9b3aec25c9ccd52da6b6a29944aca61237db1bba434cff8b5da8ae23c9df4518
2026-12-03 18:35:16 UTC  APPLY  places=9 changed=8 page_sha256=5ba2547bd5c70d3f2e1a8cebd87475b231a942b964e599f5cadc2f054b99230d answers_sha256=e061b96a654323a4c4c1b2fcf18bf3122185f24d2d3a66455ae2898f1d1b95c8 unknown_commands=0
2026-12-03 18:35:16 UTC  DONE  all conditions hold
```
