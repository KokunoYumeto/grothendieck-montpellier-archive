# How the run worked: P70_06_70_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_06_70_090

Page: cote 70, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 08:06:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:00:27 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=6
2026-12-02 08:00:59 UTC  CROP  P01 P01_c01.jpg scan_box=973,1584,1045,1640 size=700x544
2026-12-02 08:00:59 UTC  CROP  P01 P01_c02.jpg scan_box=1287,1566,1389,1627 size=700x419
2026-12-02 08:00:59 UTC  CROP  P02 P02_c01.jpg scan_box=1264,1689,1356,1747 size=700x441
2026-12-02 08:01:00 UTC  CROP  P02 P02_c02.jpg scan_box=1209,1743,1355,1800 size=700x273
2026-12-02 08:01:00 UTC  CROP  P04 P04_c01.jpg scan_box=1087,1889,1256,1952 size=700x261
2026-12-02 08:01:00 UTC  CROP  P04 P04_c02.jpg scan_box=1394,1869,1496,1935 size=700x453
2026-12-02 08:01:00 UTC  CROP  P04 P04_c03.jpg scan_box=1516,1873,1611,1936 size=700x464
2026-12-02 08:01:34 UTC  READINGS  places=3 letters=5 seen_sha256=d67b10289875aaf9e6ad8c4c906e244ee1b7a49298943fae7487c328d70e4565
2026-12-02 08:02:03 UTC  CROP  P04 P04_c04.jpg scan_box=882,1973,1022,2026 size=700x265
2026-12-02 08:03:27 UTC  APPLY  places=3 changed=2 page_sha256=9a4acbd49ff9cbe14aa0de845e90152360610bf2e18129c881f57a715de5892d answers_sha256=28cbacbad62e345e1aaa16718e135d24297eac8c8a4f31c293971d440b521d08 unknown_commands=0
2026-12-02 08:03:27 UTC  DONE  all conditions hold
2026-12-02 08:06:08 UTC  DONE  all conditions hold
```
