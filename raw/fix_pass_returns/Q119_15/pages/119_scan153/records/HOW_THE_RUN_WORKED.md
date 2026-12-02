# How the run worked: Q119_15_119_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_15_119_153

Page: cote 119, scan 153. Written by tools/done.py from out/progress.log, 2026-12-02 19:48:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:43:14 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-02 19:44:00 UTC  CROP  P01 P01_c01.jpg scan_box=538,116,689,192 size=700x352
2026-12-02 19:44:01 UTC  CROP  P03 P03_c01.jpg scan_box=749,305,1019,410 size=700x272
2026-12-02 19:44:01 UTC  CROP  P05 P05_c01.jpg scan_box=361,514,565,591 size=700x264
2026-12-02 19:44:02 UTC  CROP  P06 P06_c01.jpg scan_box=297,553,695,729 size=700x310
2026-12-02 19:44:02 UTC  CROP  P07 P07_c01.jpg scan_box=1258,1330,1471,1426 size=700x315
2026-12-02 19:44:03 UTC  CROP  P08 P08_c01.jpg scan_box=406,1439,688,1532 size=700x231
2026-12-02 19:44:04 UTC  CROP  P09 P09_c01.jpg scan_box=791,1359,1282,1528 size=700x241
2026-12-02 19:44:04 UTC  CROP  P10 P10_c01.jpg scan_box=487,1569,718,1656 size=700x264
2026-12-02 19:44:05 UTC  CROP  P11 P11_c01.jpg scan_box=265,1665,688,1803 size=700x228
2026-12-02 19:44:06 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1974,1626,2042 size=700x158
2026-12-02 19:45:53 UTC  READINGS  places=11 letters=21 seen_sha256=b3de2b316eb1b10fa5fe1133ee9257c91a2c3315736d9651b0152a071b06a9c0
2026-12-02 19:47:29 UTC  CROP  X01 X01_c01.jpg scan_box=721,328,1028,451 size=700x280 on=G01
2026-12-02 19:48:52 UTC  APPLY  places=11 changed=7 page_sha256=4b58121efe43d6b2d00acd89948c84ffae8ef531cf814a9179f8a88a5df369c9 answers_sha256=5be30cecda8629c5a962b6dd1b10869712838b4e0b4c8c2e49f8f7e6a4d2abc5 unknown_commands=0
2026-12-02 19:48:52 UTC  DONE  all conditions hold
```
