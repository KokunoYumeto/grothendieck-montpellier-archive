# How the run worked: Q157x5_47_157-5_236

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_47_157-5_236

Page: cote 157-5, scan 236. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:42 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=21
2026-12-03 15:32:12 UTC  CROP  P05 P05_c01.jpg scan_box=1435,282,1520,351 size=700x568
2026-12-03 15:32:12 UTC  CROP  P08 P08_c01.jpg scan_box=714,559,1315,676 size=700x136
2026-12-03 15:32:13 UTC  CROP  P10 P10_c01.jpg scan_box=567,738,738,864 size=700x516
2026-12-03 15:32:13 UTC  CROP  P11 P11_c01.jpg scan_box=1157,710,1315,810 size=700x443
2026-12-03 15:32:13 UTC  CROP  P18 P18_c01.jpg scan_box=482,1795,932,1936 size=700x219 on=G03
2026-12-03 15:32:13 UTC  CROP  P19 P19_c01.jpg scan_box=1121,1729,1349,1815 size=700x264 on=G03
2026-12-03 15:33:22 UTC  CROP  P18 P18_c02.jpg scan_box=275,1868,480,2001 size=700x454 on=page.jpg
2026-12-03 15:33:22 UTC  CROP  P21 P21_c01.jpg scan_box=683,2076,1019,2188 size=700x233 on=page.jpg
2026-12-03 15:33:50 UTC  READINGS  places=6 letters=6 seen_sha256=b950a024a7c6be10680d6f466dd82f459260012992e10828aba9c45d8a803796
2026-12-03 15:35:53 UTC  CROP  X01 X01_c01.jpg scan_box=524,931,763,1035 size=700x305 on=G02
2026-12-03 15:36:54 UTC  APPLY  places=6 changed=7 page_sha256=7de3bc390613aef9d0ed12f9a941b4acbfcab1d1e2fd3261c288779105d53d1d answers_sha256=ad7d6bc2f1ddcf3093c72f5b98c1486bd7a10147e26179a56550e1f911f85157 unknown_commands=0
2026-12-03 15:36:54 UTC  DONE  all conditions hold
```
