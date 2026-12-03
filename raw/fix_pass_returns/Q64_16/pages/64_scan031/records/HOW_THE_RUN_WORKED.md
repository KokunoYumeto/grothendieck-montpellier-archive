# How the run worked: Q64_16_64_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_16_64_031

Page: cote 64, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 16:54:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:32:03 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=6
2026-12-03 16:33:00 UTC  CROP  P01 P01_c01.jpg scan_box=672,59,978,270 size=700x483
2026-12-03 16:33:00 UTC  CROP  P01 P01_c02.jpg scan_box=1035,335,1270,431 size=700x286
2026-12-03 16:33:00 UTC  CROP  P03 P03_c01.jpg scan_box=489,1051,931,1165 size=700x181
2026-12-03 16:33:00 UTC  CROP  P03 P03_c02.jpg scan_box=1049,1067,1263,1255 size=700x615
2026-12-03 16:33:01 UTC  CROP  P04 P04_c01.jpg scan_box=719,1414,1445,1514 size=700x96
2026-12-03 16:33:01 UTC  CROP  P06 P06_c01.jpg scan_box=504,1864,613,1968 size=700x668
2026-12-03 16:33:01 UTC  CROP  P08 P08_c01.jpg scan_box=26,1192,389,1293 size=700x195 on=G02
2026-12-03 16:33:01 UTC  CROP  P08 P08_c02.jpg scan_box=30,1281,417,1464 size=700x331 on=G02
2026-12-03 16:33:01 UTC  CROP  P08 P08_c03.jpg scan_box=439,1221,823,1376 size=700x283 on=G02
2026-12-03 16:35:17 UTC  READINGS  places=5 letters=10 seen_sha256=dba09d92f9b19ef6ed4f107d703d754c13f8db235e170b040958661339d173fd
2026-12-03 16:42:55 UTC  APPLY  places=5 changed=5 page_sha256=ce6db7891978898948af8d37ffb8f080482225d704ac7e6dd76d4b55a6e3273b answers_sha256=81d439b6b7041dcd3858d884a1fdd88cf6e25323df653462db38238c801c529d unknown_commands=0
2026-12-03 16:42:56 UTC  DONE  all conditions hold
2026-12-03 16:54:31 UTC  DONE  all conditions hold
```
