# How the run worked: Q157x3_03_157-3_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_03_157-3_016

Page: cote 157-3, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 18:31:53 UTC.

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
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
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
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:38 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 18:26:28 UTC  CROP  P01 P01_c01.jpg scan_box=206,133,296,195 size=700x482
2026-12-03 18:26:29 UTC  CROP  P05 P05_c01.jpg scan_box=689,1041,1038,1146 size=700x211
2026-12-03 18:26:29 UTC  CROP  P05 P05_c02.jpg scan_box=1052,996,1395,1091 size=700x194
2026-12-03 18:26:29 UTC  CROP  P06 P06_c01.jpg scan_box=1036,1101,1284,1223 size=700x344
2026-12-03 18:26:29 UTC  CROP  P08 P08_c01.jpg scan_box=1128,1123,1544,1256 size=700x224
2026-12-03 18:26:29 UTC  CROP  P11 P11_c01.jpg scan_box=933,1922,1167,2021 size=700x296
2026-12-03 18:26:29 UTC  CROP  P12 P12_c01.jpg scan_box=1481,1903,1629,1978 size=700x355 on=G05
2026-12-03 18:27:29 UTC  CROP  X01 X01_c01.jpg scan_box=705,2108,789,2157 size=700x408 on=G05
2026-12-03 18:27:59 UTC  READINGS  places=6 letters=6 seen_sha256=6e2382d4318db15cacfd46b0140775b0082eee4990d173a30b5a5200eb2a12e6
2026-12-03 18:30:13 UTC  APPLY  places=6 changed=5 page_sha256=b0136e94186809f029998ff5af3e68fe165232b369d28783bda7cd35e102b92e answers_sha256=28278856003a98920373b2478fc451c8a119624f685b6a20185b838a93bd5c6b unknown_commands=0
2026-12-03 18:30:13 UTC  DONE  all conditions hold
2026-12-03 18:31:52 UTC  DONE  all conditions hold
2026-12-03 18:31:53 UTC  DONE  all conditions hold
```
