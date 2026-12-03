# How the run worked: Q157x2_03_157-2_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_03_157-2_016

Page: cote 157-2, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 18:56:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:51:06 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=21
2026-12-03 18:51:56 UTC  CROP  P07 P07_c01.jpg scan_box=941,1043,1333,1133 size=700x161
2026-12-03 18:51:56 UTC  CROP  P15 P15_c01.jpg scan_box=401,1651,623,1736 size=700x268
2026-12-03 18:51:57 UTC  CROP  P16 P16_c01.jpg scan_box=1190,1597,1298,1679 size=700x531
2026-12-03 18:51:57 UTC  CROP  P20 P20_c01.jpg scan_box=279,1863,788,2058 size=700x268
2026-12-03 18:51:57 UTC  CROP  P20 P20_c02.jpg scan_box=781,1851,1333,2060 size=700x265
2026-12-03 18:51:57 UTC  CROP  P20 P20_c03.jpg scan_box=1270,1864,1665,1985 size=700x214
2026-12-03 18:52:47 UTC  READINGS  places=4 letters=4 seen_sha256=10d1ff605ed1117c61225568825e9e83587f54c5817fbd70765e56d82f296247
2026-12-03 18:54:01 UTC  CROP  P01 P01_c01.jpg scan_box=840,165,952,248 size=700x519
2026-12-03 18:54:01 UTC  CROP  P02 P02_c01.jpg scan_box=720,253,1019,337 size=700x197
2026-12-03 18:54:39 UTC  APPLY  places=4 changed=4 page_sha256=d01d3a59bb9c1770232aefeafeaa90f4d7c2d973721779e29fe7c99cd8527fc8 answers_sha256=eb66d1ce0aa2eff283d82099360d8fd935dbef695bde6949e8ae1f053603d666 unknown_commands=0
2026-12-03 18:54:39 UTC  DONE  all conditions hold
2026-12-03 18:56:51 UTC  DONE  all conditions hold
```
