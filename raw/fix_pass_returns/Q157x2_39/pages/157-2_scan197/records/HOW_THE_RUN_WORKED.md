# How the run worked: Q157x2_39_157-2_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_39_157-2_197

Page: cote 157-2, scan 197. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:44 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 20:46:01 UTC  CROP  P01 P01_c01.jpg scan_box=752,79,957,185 size=700x362
2026-12-03 20:46:01 UTC  CROP  P03 P03_c01.jpg scan_box=220,159,354,246 size=700x454
2026-12-03 20:46:01 UTC  CROP  P06 P06_c01.jpg scan_box=1336,332,1507,431 size=700x405
2026-12-03 20:46:01 UTC  CROP  P07 P07_c01.jpg scan_box=635,495,1164,614 size=700x157
2026-12-03 20:46:01 UTC  CROP  P09 P09_c01.jpg scan_box=622,797,1042,919 size=700x203
2026-12-03 20:46:01 UTC  CROP  P09 P09_c02.jpg scan_box=1030,771,1513,916 size=700x210
2026-12-03 20:46:01 UTC  CROP  P12 P12_c01.jpg scan_box=1233,966,1595,1086 size=700x232
2026-12-03 20:46:02 UTC  CROP  P13 P13_c01.jpg scan_box=252,1134,869,1386 size=700x286
2026-12-03 20:46:02 UTC  CROP  P13 P13_c02.jpg scan_box=870,1116,1635,1234 size=700x108
2026-12-03 20:46:02 UTC  CROP  P20 P20_c01.jpg scan_box=12,1205,391,1691 size=546x700 on=G04
2026-12-03 20:46:02 UTC  CROP  P20 P20_c02.jpg scan_box=14,1447,434,1966 size=566x700 on=G04
2026-12-03 20:46:43 UTC  READINGS  places=8 letters=8 seen_sha256=8ae8247f4ceefa5ce6ceefc6bf6477fdd50a72634ea19379a34e7dc2796f7f68
2026-12-03 20:47:30 UTC  APPLY  places=8 changed=4 page_sha256=e4b43a90a72009b43b2488c269f160619247b3ba83d6e46fdc35164af5e6d8ce answers_sha256=3a3e8011fdd47fbb3d68dddbebcfe66e482a7c75af9becc7e8f9892e6dd9d7c2 unknown_commands=0
2026-12-03 20:47:30 UTC  DONE  all conditions hold
2026-12-03 20:47:40 UTC  DONE  all conditions hold
```
