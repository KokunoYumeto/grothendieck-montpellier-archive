# How the run worked: Q157x4_34_157-4_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_34_157-4_172

Page: cote 157-4, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X01 (none (G01 x0.81)).

## The log

```
2026-12-03 17:29:48 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=31
2026-12-03 17:33:15 UTC  CROP  P02 P02_c01.jpg scan_box=1261,54,1414,138 size=700x384
2026-12-03 17:33:15 UTC  CROP  P20 P20_c01.jpg scan_box=400,1487,580,1588 size=700x393
2026-12-03 17:33:15 UTC  CROP  P25 P25_c01.jpg scan_box=748,1773,999,1874 size=700x282
2026-12-03 17:33:15 UTC  CROP  P27 P27_c01.jpg scan_box=286,2020,391,2099 size=700x527 on=G05
2026-12-03 17:33:16 UTC  CROP  P28 P28_c01.jpg scan_box=1026,1953,1661,2092 size=700x153
2026-12-03 17:33:16 UTC  CROP  P32 P32_c01.jpg scan_box=11,46,420,595 size=521x700 on=G02
2026-12-03 17:33:16 UTC  CROP  P32 P32_c02.jpg scan_box=11,431,474,997 size=573x700 on=G02
2026-12-03 17:33:16 UTC  CROP  P33 P33_c01.jpg scan_box=19,988,287,1607 size=303x700 on=page.jpg
2026-12-03 17:33:17 UTC  CROP  P33 P33_c02.jpg scan_box=19,1546,283,2177 size=293x700 on=page.jpg
2026-12-03 17:33:17 UTC  CROP  P34 P34_c01.jpg scan_box=322,1768,775,2179 size=700x635
2026-12-03 17:35:06 UTC  READINGS  places=8 letters=8 seen_sha256=6d9681a92e9bbd4c8fb7aa014c57ffa5c2951d91d8b1b5c589530b9ca7284c89
2026-12-03 17:40:01 UTC  APPLY  places=8 changed=7 page_sha256=d8d4af04934c8cdd680ab70ffdb3bf48c59fbbc4c202857442181771e92b104a answers_sha256=4d03aa362cdaf5b6170bb8d74351830a9c3f75e8796ffb6c75e0d168ecfdcea5 unknown_commands=0
2026-12-03 17:40:01 UTC  DONE  all conditions hold
```
