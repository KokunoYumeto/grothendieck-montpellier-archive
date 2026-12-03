# How the run worked: Q157x4_32_157-4_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_32_157-4_159

Page: cote 157-4, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 18:54:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

5 places listed.

| by choice | places |
|---|---|
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:44:55 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=18
2026-12-03 18:45:48 UTC  CROP  P10 P10_c01.jpg scan_box=701,1366,843,1442 size=700x375
2026-12-03 18:45:48 UTC  CROP  P11 P11_c01.jpg scan_box=771,1449,924,1513 size=700x293
2026-12-03 18:45:49 UTC  CROP  P11 P11_c02.jpg scan_box=1056,1413,1268,1496 size=700x274
2026-12-03 18:45:49 UTC  CROP  P12 P12_c01.jpg scan_box=658,1528,940,1596 size=700x169
2026-12-03 18:45:49 UTC  CROP  P13 P13_c01.jpg scan_box=378,1596,648,1689 size=700x241
2026-12-03 18:45:49 UTC  CROP  P17 P17_c01.jpg scan_box=575,1898,1070,2001 size=700x146
2026-12-03 18:46:23 UTC  CROP  P12 P12_c02.jpg scan_box=296,1615,385,1696 size=700x637
2026-12-03 18:46:49 UTC  READINGS  places=5 letters=5 seen_sha256=58970d7bf3388e08b8d272450ab3cae7a1a902b6ca22040a16a5b45ab99a768f
2026-12-03 18:48:53 UTC  CROP-REFUSED  P17 used=7 cap=7
2026-12-03 18:49:41 UTC  APPLY  places=5 changed=3 page_sha256=c1c6a9eb0b0d5f110327f675ac8c0aaa589b5ca7a85d7ee8f2791b2b2ffa9ae7 answers_sha256=79e3e5c4e463951598cacdb343e36876f334a75159264e9f21bb6d365e79c441 unknown_commands=0
2026-12-03 18:49:41 UTC  DONE  all conditions hold
2026-12-03 18:53:55 UTC  CROP  X01 X01_c01.jpg scan_box=310,1678,384,1733 size=700x520 on=G04
2026-12-03 18:53:55 UTC  CROP  X02 X02_c01.jpg scan_box=1041,2208,1131,2270 size=700x482 on=G04
2026-12-03 18:54:42 UTC  APPLY  places=5 changed=5 page_sha256=f1db536479dddb8918afbcd465a7dd19cc3983d47ccc05ea3a1e00c32d1b8faf answers_sha256=1b167b9541cf5e570eb4524fe7d7598b8108cb635e738f213d84258c56ece626 unknown_commands=0
2026-12-03 18:54:42 UTC  DONE  all conditions hold
```
