# How the run worked: Q135_08_135_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_08_135_052

Page: cote 135, scan 52. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:19:44 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=4
2026-12-03 08:20:59 UTC  CROP  P02 P02_c01.jpg scan_box=322,622,449,680 size=700x320
2026-12-03 08:20:59 UTC  CROP  P02 P02_c02.jpg scan_box=596,699,784,794 size=700x354
2026-12-03 08:20:59 UTC  CROP  P03 P03_c01.jpg scan_box=721,921,879,1000 size=700x350
2026-12-03 08:20:59 UTC  CROP  P03 P03_c02.jpg scan_box=326,1236,667,1326 size=700x185
2026-12-03 08:21:00 UTC  CROP  P03 P03_c03.jpg scan_box=1261,1853,1669,1963 size=700x189
2026-12-03 08:21:00 UTC  CROP  P03 P03_c04.jpg scan_box=875,1978,1326,2062 size=700x130
2026-12-03 08:21:00 UTC  CROP  P04 P04_c01.jpg scan_box=434,2276,544,2344 size=700x433
2026-12-03 08:22:38 UTC  READINGS  places=3 letters=6 seen_sha256=75e66a93049605e46013d6b894cb732ae436555d8618472dbdce35af52148a2e
2026-12-03 08:26:13 UTC  APPLY  places=3 changed=2 page_sha256=7b33866064024c31bf9f52607b5aa9774306a19001bd36de02e551d5b3f05b6b answers_sha256=7ebc0b27230386be0b2e5d947c8dda0989a4e792bd1517dac1b802922fdcaf3e unknown_commands=0
2026-12-03 08:26:14 UTC  DONE  all conditions hold
```
