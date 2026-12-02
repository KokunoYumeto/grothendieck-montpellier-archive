# How the run worked: Q56_04_56_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_04_56_035

Page: cote 56, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 19:39:47 UTC.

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
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:48 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=14
2026-12-02 19:33:21 UTC  CROP  P02 P02_c01.jpg scan_box=435,128,573,204 size=700x386
2026-12-02 19:33:21 UTC  CROP  P03 P03_c01.jpg scan_box=506,196,760,263 size=700x185
2026-12-02 19:33:23 UTC  CROP  P03 P03_c02.jpg scan_box=756,206,902,335 size=700x618
2026-12-02 19:33:23 UTC  CROP  P03 P03_c03.jpg scan_box=925,209,1123,287 size=700x276
2026-12-02 19:33:24 UTC  CROP  P03 P03_c04.jpg scan_box=1229,210,1483,294 size=700x231
2026-12-02 19:33:25 UTC  CROP  P06 P06_c01.jpg scan_box=251,440,669,534 size=700x157
2026-12-02 19:33:26 UTC  CROP  P10 P10_c01.jpg scan_box=242,790,323,875 size=667x700
2026-12-02 19:33:27 UTC  CROP  P11 P11_c01.jpg scan_box=1246,793,1479,866 size=700x219 on=G03
2026-12-02 19:33:28 UTC  CROP  P12 P12_c01.jpg scan_box=255,881,420,951 size=700x297
2026-12-02 19:34:12 UTC  READINGS  places=6 letters=12 seen_sha256=5c5a8c57330e8426eedb06b0393a6e3a075cf13d568a8f75227f58f2536738c5
2026-12-02 19:34:57 UTC  APPLY  places=6 changed=5 page_sha256=9dea76157181f57acd158cad8ac3684d144f121b1025caa10cc72c7cca2a1a1e answers_sha256=de2497d0f6cee76e41fd498495657f49ac851b71d0a993916e440fc0260c2b11 unknown_commands=0
2026-12-02 19:34:57 UTC  DONE  all conditions hold
2026-12-02 19:39:47 UTC  DONE  all conditions hold
```
