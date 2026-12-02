# How the run worked: Q10s_01_10_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_01_10_019

Page: cote 10, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:42 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-02 16:22:53 UTC  CROP  P01 P01_c01.jpg scan_box=828,108,1032,188 size=700x275
2026-12-02 16:22:53 UTC  CROP  P03 P03_c01.jpg scan_box=349,511,696,606 size=700x192
2026-12-02 16:22:53 UTC  CROP  P03 P03_c02.jpg scan_box=688,488,1070,586 size=700x180
2026-12-02 16:22:53 UTC  CROP  P04 P04_c01.jpg scan_box=749,721,929,828 size=700x416
2026-12-02 16:22:54 UTC  CROP  P05 P05_c01.jpg scan_box=1315,933,1671,1034 size=700x199
2026-12-02 16:22:54 UTC  CROP  P08 P08_c01.jpg scan_box=1260,7,1665,152 size=700x251 on=page.jpg
2026-12-02 16:22:54 UTC  CROP  P11 P11_c01.jpg scan_box=65,985,446,1100 size=700x211 on=G03
2026-12-02 16:22:54 UTC  CROP  P12 P12_c01.jpg scan_box=7,670,491,990 size=700x463 on=page.jpg
2026-12-02 16:22:54 UTC  CROP  X01 X01_c01.jpg scan_box=1246,1180,1397,1267 size=700x403 on=G03
2026-12-02 16:23:57 UTC  READINGS  places=7 letters=9 seen_sha256=aeaca4ef30e6ea8f69758a12b04b2717beb44b11ff76e840e54c7e8e531ff91e
2026-12-02 16:25:07 UTC  CROP  X02 X02_c01.jpg scan_box=1014,938,1264,1042 size=700x291 on=G03
2026-12-02 16:25:07 UTC  CROP  X03 X03_c01.jpg scan_box=1370,1167,1673,1269 size=700x236 on=G03
2026-12-02 16:26:30 UTC  APPLY  places=7 changed=4 page_sha256=94c67a427cdd9e67f150415083affade20e53fc54a93c586f8b1a6fd31c5e42b answers_sha256=b18e1d69b53ebc8f986c2842ca8570c93c844ee15f54a8dd171b1a527365b771 unknown_commands=0
2026-12-02 16:26:30 UTC  DONE  all conditions hold
2026-12-02 16:27:30 UTC  DONE  all conditions hold
```
