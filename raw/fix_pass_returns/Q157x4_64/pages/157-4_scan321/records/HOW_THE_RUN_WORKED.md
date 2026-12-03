# How the run worked: Q157x4_64_157-4_321

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_64_157-4_321

Page: cote 157-4, scan 321. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:17 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=21
2026-12-03 15:54:15 UTC  CROP  P04 P04_c01.jpg scan_box=1442,122,1536,227 size=627x700
2026-12-03 15:54:15 UTC  CROP  P05 P05_c01.jpg scan_box=1012,237,1174,349 size=700x484
2026-12-03 15:54:15 UTC  CROP  P10 P10_c01.jpg scan_box=1204,747,1647,871 size=700x196
2026-12-03 15:54:15 UTC  CROP  P10 P10_c02.jpg scan_box=1518,758,1640,846 size=700x505
2026-12-03 15:54:15 UTC  CROP  P11 P11_c01.jpg scan_box=262,1049,475,1162 size=700x371
2026-12-03 15:54:16 UTC  CROP  P12 P12_c01.jpg scan_box=578,1143,665,1236 size=655x700
2026-12-03 15:54:16 UTC  CROP  P13 P13_c01.jpg scan_box=1447,1029,1554,1133 size=700x680
2026-12-03 15:54:16 UTC  CROP  P14 P14_c01.jpg scan_box=260,1523,461,1648 size=700x435
2026-12-03 15:54:16 UTC  CROP  P14 P14_c02.jpg scan_box=946,1422,1124,1536 size=700x448
2026-12-03 15:54:17 UTC  CROP  P14 P14_c03.jpg scan_box=1493,1372,1668,1504 size=700x528
2026-12-03 15:54:17 UTC  CROP  P15 P15_c01.jpg scan_box=884,1707,1042,1808 size=700x447
2026-12-03 15:54:17 UTC  CROP  P19 P19_c01.jpg scan_box=1403,1868,1604,1963 size=700x331
2026-12-03 15:54:17 UTC  CROP  P20 P20_c01.jpg scan_box=1246,2055,1490,2153 size=700x281
2026-12-03 15:55:14 UTC  READINGS  places=10 letters=10 seen_sha256=6862219ba9907ba19488ebd9344d8aad45a4e2c2b512088d7440b1186f8b7887
2026-12-03 15:56:17 UTC  CROP  P10 P10_c03.jpg scan_box=1026,810,1186,893 size=700x363
2026-12-03 15:57:47 UTC  APPLY  places=10 changed=7 page_sha256=27a001ba9b9ef7249e8e0a2a47e8d28eb818b01847a541efb7a81ea907ba3660 answers_sha256=f5a8faaaf53a19483eebcc46953e87eea904d9c003837b37cb9d95914769e908 unknown_commands=0
2026-12-03 15:57:48 UTC  DONE  all conditions hold
```
