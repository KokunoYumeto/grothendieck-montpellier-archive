# How the run worked: Q134x2_28_134-2_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_28_134-2_074

Page: cote 134-2, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:35 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=19
2026-12-03 18:14:00 UTC  CROP  P04 P04_c01.jpg scan_box=1322,531,1449,590 size=700x325
2026-12-03 18:14:01 UTC  CROP  P09 P09_c01.jpg scan_box=1328,913,1583,986 size=700x200
2026-12-03 18:14:01 UTC  CROP  P10 P10_c01.jpg scan_box=1199,1001,1267,1053 size=700x535
2026-12-03 18:14:01 UTC  CROP  P11 P11_c01.jpg scan_box=1074,1504,1168,1582 size=700x581
2026-12-03 18:14:01 UTC  CROP  P16 P16_c01.jpg scan_box=1108,2012,1166,2055 size=700x519
2026-12-03 18:14:01 UTC  CROP  P19 P19_c01.jpg scan_box=1346,2001,1432,2060 size=700x480
2026-12-03 18:14:01 UTC  CROP  P01 P01_c01.jpg scan_box=888,211,992,299 size=700x592 on=page.jpg
2026-12-03 18:14:32 UTC  READINGS  places=7 letters=13 seen_sha256=898bfb16c828ec67d51a6cb3b92e297bd92c7b6a1d63fb912f66cf509d675da1
2026-12-03 18:15:00 UTC  CROP  P14 P14_c01.jpg scan_box=389,1978,765,2059 size=700x151 on=G06
2026-12-03 18:15:00 UTC  CROP  P11 P11_c02.jpg scan_box=792,119,908,191 size=700x434 on=page.jpg
2026-12-03 18:15:57 UTC  APPLY  places=7 changed=1 page_sha256=ed4615a9be133efe99551a17cc6dd7a2028f50de92c18132e03db409b5bd1443 answers_sha256=1cf9608f34dcbad68d5b3c148a08c4192205243455bab74fcb91bef93b1b3e19 unknown_commands=0
2026-12-03 18:15:57 UTC  DONE  all conditions hold
2026-12-03 18:23:37 UTC  DONE  all conditions hold
```
