# How the run worked: Q157x1_27_157-1_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_27_157-1_136

Page: cote 157-1, scan 136. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:42:21 UTC  PLACES  places=5 pictures=10 his=0 placed_by_map=24
2026-12-03 20:42:32 UTC  CROP  P03 P03_c01.jpg scan_box=383,512,513,572 size=700x323
2026-12-03 20:42:32 UTC  CROP  P04 P04_c01.jpg scan_box=537,609,751,680 size=700x232
2026-12-03 20:42:32 UTC  CROP  P17 P17_c01.jpg scan_box=863,1786,1039,1862 size=700x302
2026-12-03 20:42:33 UTC  CROP  P18 P18_c01.jpg scan_box=887,1793,1023,1859 size=700x340
2026-12-03 20:42:33 UTC  CROP  P25 P25_c01.jpg scan_box=203,2173,790,2317 size=700x172 on=page.jpg
2026-12-03 20:42:33 UTC  CROP  P25 P25_c02.jpg scan_box=765,2173,1288,2317 size=700x193 on=page.jpg
2026-12-03 20:42:33 UTC  CROP  P25 P25_c03.jpg scan_box=1208,2173,1643,2317 size=700x232 on=page.jpg
2026-12-03 20:42:44 UTC  READINGS  places=5 letters=5 seen_sha256=17a3fe249f7abde548e968c792b0af1202ca35424e8f0f17b901bbfffc1823f6
2026-12-03 20:42:50 UTC  CROP-REFUSED  P25 used=7 cap=7
2026-12-03 20:43:07 UTC  APPLY  places=5 changed=4 page_sha256=edf586b614a83e878892b0673a0dcb7f62d7d946737c645457499b3634fe0a97 answers_sha256=6c97ad3f6be4fc9552ac44b1efd63386a481e3b7bad75db2fa5ad14eb7f85cd7 unknown_commands=0
2026-12-03 20:43:07 UTC  DONE  all conditions hold
2026-12-03 20:45:43 UTC  DONE  all conditions hold
2026-12-03 20:47:31 UTC  DONE  all conditions hold
```
