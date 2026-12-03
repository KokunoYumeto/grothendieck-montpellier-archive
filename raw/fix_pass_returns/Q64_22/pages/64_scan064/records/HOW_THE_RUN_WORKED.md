# How the run worked: Q64_22_64_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_22_64_064

Page: cote 64, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:16 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:43:05 UTC  CROP  P02 P02_c01.jpg scan_box=322,269,640,377 size=700x238
2026-12-03 15:43:05 UTC  CROP  P02 P02_c02.jpg scan_box=331,379,650,549 size=700x373
2026-12-03 15:43:06 UTC  CROP  P03 P03_c01.jpg scan_box=1205,781,1605,898 size=700x205
2026-12-03 15:43:06 UTC  CROP  P03 P03_c02.jpg scan_box=332,703,767,927 size=700x360
2026-12-03 15:43:06 UTC  CROP  P04 P04_c01.jpg scan_box=480,1035,924,1227 size=700x303
2026-12-03 15:43:06 UTC  CROP  P04 P04_c02.jpg scan_box=1099,1023,1639,1142 size=700x154
2026-12-03 15:43:06 UTC  CROP  P08 P08_c01.jpg scan_box=1210,1627,1435,1731 size=700x324
2026-12-03 15:43:07 UTC  CROP  P11 P11_c01.jpg scan_box=421,1830,987,1989 size=700x197
2026-12-03 15:43:07 UTC  CROP  P11 P11_c02.jpg scan_box=1172,1834,1438,1970 size=700x358
2026-12-03 15:43:07 UTC  CROP  P11 P11_c03.jpg scan_box=1388,1824,1632,1961 size=700x393
2026-12-03 15:43:08 UTC  CROP  P12 P12_c01.jpg scan_box=579,1987,1016,2146 size=700x255 on=G04
2026-12-03 15:43:08 UTC  CROP  P12 P12_c02.jpg scan_box=1011,1955,1642,2082 size=700x141
2026-12-03 15:43:08 UTC  CROP  P12 P12_c03.jpg scan_box=1056,2096,1420,2202 size=700x204
2026-12-03 15:44:21 UTC  READINGS  places=6 letters=12 seen_sha256=22034adce0814d9ee554c173356aae3c56866d264ac2bf8079799d0a33651ca1
2026-12-03 15:45:26 UTC  APPLY  places=6 changed=2 page_sha256=a1242cfaf629c3bb5a1d5e2556f532f2b747807b0e94ae76eb8bc1ef3cc83a60 answers_sha256=acf80b55918fdeafb37ef0bed00dc89ad330993e731ef4e2c024ea4a86f8faa7 unknown_commands=0
2026-12-03 15:45:26 UTC  DONE  all conditions hold
2026-12-03 15:49:47 UTC  DONE  all conditions hold
```
