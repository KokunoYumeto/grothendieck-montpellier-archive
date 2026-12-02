# How the run worked: Q142s_11_142_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_11_142_082

Page: cote 142, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:21 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=11
2026-12-02 16:03:16 UTC  CROP  P07 P07_c01.jpg scan_box=985,1520,1264,1620 size=700x251
2026-12-02 16:03:16 UTC  CROP  P08 P08_c01.jpg scan_box=904,1653,1060,1724 size=700x319
2026-12-02 16:03:17 UTC  CROP  P14 P14_c01.jpg scan_box=28,1948,593,2349 size=700x497 on=G04
2026-12-02 16:03:17 UTC  CROP  P14 P14_c02.jpg scan_box=391,1731,908,2122 size=700x529 on=G04
2026-12-02 16:03:17 UTC  CROP  X03 X03_c01.jpg scan_box=576,1761,848,1897 size=700x350 on=G04
2026-12-02 16:03:17 UTC  CROP  X01 X01_c01.jpg scan_box=612,1559,791,1644 size=700x332 on=G03
2026-12-02 16:03:17 UTC  CROP  X02 X02_c01.jpg scan_box=1046,2166,1235,2252 size=700x319 on=G04
2026-12-02 16:04:22 UTC  READINGS  places=4 letters=5 seen_sha256=752b26a3159b57227f1f07ce1fc271d7ecd37e03bcca09b811254121d2d5899b
2026-12-02 16:24:07 UTC  CROP  P09 P09_c01.jpg scan_box=289,1852,433,1929 size=700x374 on=G04
2026-12-02 16:25:30 UTC  APPLY  places=4 changed=4 page_sha256=11df6670d911fe3e4436643c71f91e5f1bf085eb0cda81134c2e825e37c0951d answers_sha256=8cddb77cff2dda1d7ec0097ad2b567549274b3b61b358b0a9756475c28bf81c3 unknown_commands=0
2026-12-02 16:25:30 UTC  DONE  all conditions hold
2026-12-02 16:28:36 UTC  DONE  all conditions hold
```
