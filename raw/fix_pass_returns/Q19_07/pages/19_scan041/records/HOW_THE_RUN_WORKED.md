# How the run worked: Q19_07_19_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_07_19_041

Page: cote 19, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:08 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=3
2026-12-02 12:33:23 UTC  CROP  P01 P01_c01.jpg scan_box=390,222,480,329 size=589x700
2026-12-02 12:33:23 UTC  CROP  P01 P01_c02.jpg scan_box=1343,245,1609,346 size=700x266
2026-12-02 12:33:23 UTC  CROP  P02 P02_c01.jpg scan_box=620,518,870,611 size=700x260
2026-12-02 12:33:23 UTC  CROP  P02 P02_c02.jpg scan_box=1106,521,1332,627 size=700x328
2026-12-02 12:33:23 UTC  CROP  P02 P02_c03.jpg scan_box=492,616,857,775 size=700x305
2026-12-02 12:33:24 UTC  CROP  P03 P03_c01.jpg scan_box=49,637,354,820 size=700x420
2026-12-02 12:33:24 UTC  CROP  P04 P04_c01.jpg scan_box=7,600,356,838 size=700x477 on=page.jpg
2026-12-02 12:34:43 UTC  READINGS  places=4 letters=8 seen_sha256=9cceae0d85e526060274c2f8b22c2d2a5ef4cb69eb7bd9de7195d4ef2eab0163
2026-12-02 12:40:26 UTC  APPLY  places=4 changed=3 page_sha256=3a8f5905b37d99079ab24ce94af60037c1cb4e5d026e39a2d4598237763fe3f6 answers_sha256=64bb9071799ef5a87f41e76e15c17d8a0bf64b09a141d9f782ab97ac7c70ecfe unknown_commands=0
2026-12-02 12:40:27 UTC  DONE  all conditions hold
2026-12-02 12:45:38 UTC  DONE  all conditions hold
```
