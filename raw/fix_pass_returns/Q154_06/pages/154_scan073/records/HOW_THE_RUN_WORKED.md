# How the run worked: Q154_06_154_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_06_154_073

Page: cote 154, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:39 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=6
2026-12-02 11:43:53 UTC  CROP  P01 P01_c01.jpg scan_box=935,1241,1052,1296 size=700x329 on=G01
2026-12-02 11:43:54 UTC  CROP  P02 P02_c01.jpg scan_box=2361,1874,2746,1949 size=700x136 on=G02
2026-12-02 11:43:54 UTC  CROP  P02 P02_c02.jpg scan_box=2188,1873,2347,1969 size=700x423 on=G02
2026-12-02 11:43:55 UTC  CROP  P02 P02_c03.jpg scan_box=1476,1889,1640,1962 size=700x312 on=G02
2026-12-02 11:43:55 UTC  CROP  P04 P04_c01.jpg scan_box=1463,1815,1633,1894 size=700x325 on=G02
2026-12-02 11:43:56 UTC  CROP  P06 P06_c01.jpg scan_box=2280,1707,2793,1801 size=700x128 on=page.jpg
2026-12-02 11:43:56 UTC  CROP  P01 P01_c02.jpg scan_box=601,1307,1104,1453 size=700x203 on=page.jpg
2026-12-02 11:44:42 UTC  CROP  P06 P06_c02.jpg scan_box=2124,1696,2430,1790 size=700x215 on=page.jpg
2026-12-02 11:45:02 UTC  READINGS  places=4 letters=8 seen_sha256=3ed2f19112e90f4b2d999e6cc943834264cd4fedad694b755eaed4181d209a6e
2026-12-02 11:46:03 UTC  APPLY  places=4 changed=0 page_sha256=60b3c76890ce33e33b0dab611f7782d91dd5ba3e98191c3c03c14bfd3b667318 answers_sha256=6d7f78b1ad3a79a00dd0ff900ac126957e024e2a48112caaee81af1ac5fa9225 unknown_commands=0
2026-12-02 11:46:04 UTC  DONE  all conditions hold
2026-12-02 12:11:15 UTC  DONE  all conditions hold
```
