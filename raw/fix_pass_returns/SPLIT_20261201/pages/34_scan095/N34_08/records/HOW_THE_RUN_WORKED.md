# How the run worked: N34_08_34_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_095

Page: cote 34, scan 95. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:02:35 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=4
2026-12-01 18:03:12 UTC  CROP  P01 P01_c01.jpg scan_box=193,37,394,122 size=700x296
2026-12-01 18:03:12 UTC  CROP  P01 P01_c02.jpg scan_box=504,26,753,135 size=700x306
2026-12-01 18:03:13 UTC  CROP  P01 P01_c03.jpg scan_box=880,33,1181,139 size=700x247
2026-12-01 18:03:13 UTC  CROP  P01 P01_c04.jpg scan_box=1175,38,1454,161 size=700x309
2026-12-01 18:03:13 UTC  CROP  P04 P04_c01.jpg scan_box=512,519,932,645 size=700x210
2026-12-01 18:03:14 UTC  CROP  P04 P04_c02.jpg scan_box=931,512,1305,650 size=700x258
2026-12-01 18:03:14 UTC  CROP  P05 P05_c01.jpg scan_box=527,654,1088,810 size=700x195 on=page.jpg
2026-12-01 18:03:36 UTC  READINGS  places=3 letters=5 seen_sha256=cd4a2a45abcedd0a29e1d22c1eddf389cf6cfb3128b9308c7f30ed736fcaba54
2026-12-01 18:05:22 UTC  APPLY  places=3 changed=2 page_sha256=c289d7076d572c5d0cfe09a216948f23f67e04c489475c3f4e10c5983042eea6 answers_sha256=0dd3368069e9eb6986a096a044e2dc8db53eeb58bfc0318b6e6d0fdc33bb5261 unknown_commands=0
2026-12-01 18:05:22 UTC  DONE  all conditions hold
2026-12-01 18:06:59 UTC  DONE  all conditions hold
```
