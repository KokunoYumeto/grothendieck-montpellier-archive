# How the run worked: Q44_02_44_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q44_02_44_009

Page: cote 44, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:26 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=14
2026-12-02 19:39:33 UTC  CROP  P03 P03_c01.jpg scan_box=708,653,775,711 size=700x606
2026-12-02 19:39:33 UTC  CROP  P03 P03_c02.jpg scan_box=770,647,835,703 size=700x603
2026-12-02 19:39:34 UTC  CROP  P03 P03_c03.jpg scan_box=851,651,973,707 size=700x321
2026-12-02 19:39:35 UTC  CROP  P05 P05_c01.jpg scan_box=652,1134,731,1201 size=700x594
2026-12-02 19:39:35 UTC  CROP  P11 P11_c01.jpg scan_box=755,1557,826,1621 size=700x631
2026-12-02 19:39:36 UTC  CROP  P14 P14_c01.jpg scan_box=602,1701,708,1763 size=700x409
2026-12-02 19:39:53 UTC  READINGS  places=6 letters=12 seen_sha256=1cb2e8f1fc86afa4d4983836c9453c7a4200dbed544ed8b5f784b8ede31855e7
2026-12-02 19:40:58 UTC  CROP  X01 X01_c01.jpg scan_box=681,501,869,574 size=700x272 on=page.jpg
2026-12-02 19:40:58 UTC  CROP  X02 X02_c01.jpg scan_box=1467,1298,1596,1339 size=700x222 on=G06
2026-12-02 19:42:24 UTC  APPLY  places=6 changed=2 page_sha256=d6003730fa7dc24fac806b27542dd6fce5623c9f43697a1e912d5c942db6ab33 answers_sha256=bb3fa7e3c0d269aa3705f752207ec24aa2032a47c02dfcb160e17b3f85cd1042 unknown_commands=0
2026-12-02 19:42:24 UTC  DONE  all conditions hold
2026-12-02 19:42:51 UTC  DONE  all conditions hold
```
