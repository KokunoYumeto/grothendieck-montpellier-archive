# How the run worked: Q63_02_63_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_02_63_071

Page: cote 63, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:39 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=6
2026-12-02 13:18:19 UTC  CROP  P01 P01_c01.jpg scan_box=312,154,731,262 size=700x180
2026-12-02 13:18:19 UTC  CROP  P02 P02_c01.jpg scan_box=953,428,1348,675 size=700x438
2026-12-02 13:18:19 UTC  CROP  P02 P02_c02.jpg scan_box=895,938,1282,1102 size=700x297 on=G03
2026-12-02 13:18:19 UTC  CROP  P03 P03_c01.jpg scan_box=134,1147,469,1301 size=700x322 on=G04
2026-12-02 13:18:20 UTC  CROP  P04 P04_c01.jpg scan_box=1323,1348,1685,1501 size=700x296
2026-12-02 13:18:20 UTC  CROP  P04 P04_c02.jpg scan_box=130,1401,702,1562 size=700x197
2026-12-02 13:18:20 UTC  CROP  P05 P05_c01.jpg scan_box=982,1543,1615,1675 size=700x146 on=G05
2026-12-02 13:18:20 UTC  CROP  P06 P06_c01.jpg scan_box=49,1871,475,2035 size=700x269
2026-12-02 13:20:25 UTC  READINGS  places=6 letters=12 seen_sha256=afb19578312ef7ee85462caf6ff6b10cbf5c7373190e7c718401535669dbd34d
2026-12-02 13:22:25 UTC  APPLY  places=6 changed=3 page_sha256=d979f372363ae443d01ef8c1c0da70260f0678d3bfae5ec7b7933688cf1f651b answers_sha256=4ae8b021f8bdb3a7e28e6b4b8a37c288a69eeda7be3ba51f5325863c34390382 unknown_commands=0
2026-12-02 13:22:26 UTC  DONE  all conditions hold
2026-12-02 13:46:45 UTC  DONE  all conditions hold
```
