# How the run worked: Q10s_11_10_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_11_10_154

Page: cote 10, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:42 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-02 15:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=526,251,1180,386 size=700x144
2026-12-02 15:50:37 UTC  CROP  P02 P02_c01.jpg scan_box=1221,377,1469,469 size=700x260
2026-12-02 15:50:37 UTC  CROP  P04 P04_c01.jpg scan_box=657,640,1186,761 size=700x160
2026-12-02 15:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=1032,1207,1501,1348 size=700x210
2026-12-02 15:50:37 UTC  CROP  P06 P06_c01.jpg scan_box=697,1496,830,1588 size=700x484
2026-12-02 15:50:37 UTC  CROP  P06 P06_c02.jpg scan_box=1056,1478,1641,1578 size=700x120
2026-12-02 15:50:38 UTC  CROP  X01 X01_c01.jpg scan_box=849,1589,1195,1669 size=700x162 on=G04
2026-12-02 15:50:38 UTC  CROP  P06 P06_c03.jpg scan_box=1036,1870,1502,2016 size=700x219
2026-12-02 15:50:38 UTC  CROP  P08 P08_c01.jpg scan_box=26,2019,170,2133 size=700x554 on=page.jpg
2026-12-02 15:52:05 UTC  READINGS  places=6 letters=7 seen_sha256=d9a24724e2c2976bc2a262fbb81448be299e520c7f02134ec48f4778589b9053
2026-12-02 15:53:48 UTC  APPLY  places=6 changed=5 page_sha256=e027a4ee17ac94a5905b03daf261476bcc2b62c783dbe66a53afe855a0a18c44 answers_sha256=04d8362579e3523f754aecb93cc6f2cff4579c9c579e0cbe8004364deb3d2bba unknown_commands=0
2026-12-02 15:53:48 UTC  DONE  all conditions hold
```
