# How the run worked: Q45_08_45_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_08_45_059

Page: cote 45, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 20:51:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:49:41 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=3
2026-12-03 20:49:58 UTC  CROP  P01 P01_c01.jpg scan_box=275,66,727,150 size=700x130
2026-12-03 20:49:58 UTC  CROP  P02 P02_c01.jpg scan_box=377,850,1070,1047 size=700x199
2026-12-03 20:49:59 UTC  CROP  P03 P03_c01.jpg scan_box=346,1270,991,1398 size=700x139
2026-12-03 20:49:59 UTC  CROP  P03 P03_c02.jpg scan_box=1201,1460,1687,1881 size=700x606 on=page.jpg
2026-12-03 20:49:59 UTC  CROP  P04 P04_c01.jpg scan_box=15,187,256,348 size=700x468 on=page.jpg
2026-12-03 20:49:59 UTC  CROP  P06 P06_c01.jpg scan_box=0,776,333,1365 size=396x700 on=page.jpg
2026-12-03 20:49:59 UTC  CROP  P02 P02_c02.jpg scan_box=295,496,956,600 size=700x110
2026-12-03 20:50:16 UTC  READINGS  places=5 letters=10 seen_sha256=9d6dae27cc89ee580a6ca678d8c033fccdaad44a1dc39a4b65c3a9c188e5f61e
2026-12-03 20:51:16 UTC  APPLY  places=5 changed=3 page_sha256=e71be6dd088805dce7ca7a3be13d0197b7d0cca66a0de705568c68535c1150fc answers_sha256=db80685fbcc172bff7943ef6ed31177f4c0a28da5f61840841ad1b38e00cd4bf unknown_commands=0
2026-12-03 20:51:16 UTC  DONE  all conditions hold
2026-12-03 20:51:50 UTC  DONE  all conditions hold
```
