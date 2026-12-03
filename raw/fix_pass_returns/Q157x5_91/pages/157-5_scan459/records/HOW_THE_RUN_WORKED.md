# How the run worked: Q157x5_91_157-5_459

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_91_157-5_459

Page: cote 157-5, scan 459. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:06 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=21
2026-12-03 15:23:13 UTC  CROP  P01 P01_c01.jpg scan_box=293,112,670,204 size=700x171
2026-12-03 15:23:14 UTC  CROP  P03 P03_c01.jpg scan_box=533,253,751,375 size=700x392
2026-12-03 15:23:14 UTC  CROP  P05 P05_c01.jpg scan_box=360,553,531,662 size=700x446
2026-12-03 15:23:15 UTC  CROP  P14 P14_c01.jpg scan_box=1454,1346,1622,1477 size=700x546
2026-12-03 15:23:15 UTC  CROP  P15 P15_c01.jpg scan_box=791,1531,1028,1655 size=700x366
2026-12-03 15:23:15 UTC  CROP  P20 P20_c01.jpg scan_box=566,2062,864,2167 size=700x247
2026-12-03 15:23:15 UTC  CROP  P21 P21_c01.jpg scan_box=1499,2181,1670,2330 size=700x610
2026-12-03 15:23:59 UTC  READINGS  places=7 letters=7 seen_sha256=375fad6c3ca9b26b0918b9bcc1953ba6c27f35b4a7ac1b448f9fff936a8d7f35
2026-12-03 15:25:45 UTC  CROP  X01 X01_c01.jpg scan_box=732,1866,984,1973 size=700x297 on=G03
2026-12-03 15:26:44 UTC  APPLY  places=7 changed=5 page_sha256=419d81967450cea47f25e52c34fa6c56bb865b651ef56d499d54b1888b8019fa answers_sha256=f9e872807776a1937392190af7533be922f140b0f5f8cf3c1798ca42d6236eb0 unknown_commands=0
2026-12-03 15:26:45 UTC  DONE  all conditions hold
2026-12-03 15:28:32 UTC  DONE  all conditions hold
```
