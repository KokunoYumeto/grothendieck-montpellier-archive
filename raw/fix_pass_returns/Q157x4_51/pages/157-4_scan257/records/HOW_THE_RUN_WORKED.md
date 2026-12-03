# How the run worked: Q157x4_51_157-4_257

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_51_157-4_257

Page: cote 157-4, scan 257. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:56 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=28
2026-12-03 15:47:01 UTC  CROP  P05 P05_c01.jpg scan_box=556,628,678,710 size=700x470
2026-12-03 15:47:02 UTC  CROP  P09 P09_c01.jpg scan_box=425,938,923,1087 size=700x209
2026-12-03 15:47:02 UTC  CROP  P09 P09_c02.jpg scan_box=1040,862,1440,993 size=700x229
2026-12-03 15:47:02 UTC  CROP  P17 P17_c01.jpg scan_box=793,1715,1297,1818 size=700x143 on=M01
2026-12-03 15:47:03 UTC  CROP  P19 P19_c01.jpg scan_box=453,2013,605,2115 size=700x470 on=G03
2026-12-03 15:47:03 UTC  CROP  P20 P20_c01.jpg scan_box=889,1928,1180,2061 size=700x320 on=G03
2026-12-03 15:47:03 UTC  CROP  P23 P23_c01.jpg scan_box=683,2077,913,2155 size=700x237
2026-12-03 15:47:03 UTC  CROP  P25 P25_c01.jpg scan_box=337,2178,508,2275 size=700x397
2026-12-03 15:47:04 UTC  CROP  P26 P26_c01.jpg scan_box=1231,2072,1486,2165 size=700x255
2026-12-03 15:47:04 UTC  CROP  P27 P27_c01.jpg scan_box=741,2205,884,2276 size=700x348
2026-12-03 15:47:04 UTC  CROP  P29 P29_c01.jpg scan_box=13,462,396,873 size=652x700 on=G01
2026-12-03 15:48:58 UTC  READINGS  places=10 letters=10 seen_sha256=11b522a626cae90f57c3e0337df56439365bc6aa2058864eddce211d65a3cd26
2026-12-03 15:51:55 UTC  APPLY  places=10 changed=10 page_sha256=1bfa2749700c4e8c102ea51d657a007ba790a0febc26296a44745277ab41070b answers_sha256=6d8df35eb6dbe2815ab7b735abe28c4e52ad24325fb8204b89e692677ef6f543 unknown_commands=0
2026-12-03 15:51:55 UTC  DONE  all conditions hold
2026-12-03 16:04:14 UTC  DONE  all conditions hold
```
