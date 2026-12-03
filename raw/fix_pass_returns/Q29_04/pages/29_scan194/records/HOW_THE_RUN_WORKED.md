# How the run worked: Q29_04_29_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_04_29_194

Page: cote 29, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 12:56:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:49:53 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-03 12:50:26 UTC  CROP  P01 P01_c01.jpg scan_box=790,63,1126,158 size=700x198
2026-12-03 12:50:26 UTC  CROP  P02 P02_c01.jpg scan_box=413,330,792,499 size=700x312
2026-12-03 12:50:26 UTC  CROP  P02 P02_c02.jpg scan_box=976,422,1337,495 size=700x142
2026-12-03 12:50:26 UTC  CROP  P02 P02_c03.jpg scan_box=256,580,575,645 size=700x143
2026-12-03 12:50:26 UTC  CROP  P02 P02_c04.jpg scan_box=1201,745,1440,842 size=700x284
2026-12-03 12:52:06 UTC  READINGS  places=2 letters=4 seen_sha256=3955de64e98483be4902c0922f2bcbdac226e322171543ef005cf749b4426a99
2026-12-03 12:56:05 UTC  APPLY  places=2 changed=1 page_sha256=b1ee7221bf4142b339433bffe57256915071c37392a473c5ffea0b781f6d254f answers_sha256=a0ff3df2f4cb3995c424501cba2bf366ed84ae26d637309650acf4d9614ba9e7 unknown_commands=0
2026-12-03 12:56:05 UTC  DONE  all conditions hold
```
