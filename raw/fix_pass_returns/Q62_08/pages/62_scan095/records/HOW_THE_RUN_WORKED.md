# How the run worked: Q62_08_62_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_08_62_095

Page: cote 62, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:13 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=7
2026-12-02 13:20:43 UTC  CROP  P01 P01_c01.jpg scan_box=664,92,1210,314 size=700x285
2026-12-02 13:20:43 UTC  CROP  P02 P02_c01.jpg scan_box=696,325,1227,545 size=700x290
2026-12-02 13:20:43 UTC  CROP  P03 P03_c01.jpg scan_box=736,556,1219,755 size=700x288 on=G02
2026-12-02 13:20:43 UTC  CROP  P05 P05_c01.jpg scan_box=376,1276,805,1385 size=700x178
2026-12-02 13:20:44 UTC  CROP  P05 P05_c02.jpg scan_box=808,1074,1280,1404 size=700x489
2026-12-02 13:20:44 UTC  CROP  P05 P05_c03.jpg scan_box=1294,1166,1666,1442 size=700x519
2026-12-02 13:20:44 UTC  CROP  P07 P07_c01.jpg scan_box=348,1745,540,1833 size=700x321
2026-12-02 13:20:44 UTC  CROP  P07 P07_c02.jpg scan_box=537,1742,933,2043 size=700x532
2026-12-02 13:20:44 UTC  CROP  P07 P07_c03.jpg scan_box=928,1749,1362,2052 size=700x489
2026-12-02 13:20:45 UTC  CROP  P07 P07_c04.jpg scan_box=1361,1749,1662,2054 size=691x700
2026-12-02 13:20:45 UTC  CROP  P08 P08_c01.jpg scan_box=1327,40,1663,319 size=700x581 on=G01
2026-12-02 13:20:45 UTC  CROP  P09 P09_c01.jpg scan_box=1331,368,1664,568 size=700x420 on=G01
2026-12-02 13:20:45 UTC  CROP  P10 P10_c01.jpg scan_box=1319,587,1659,764 size=700x364 on=G02
2026-12-02 13:23:33 UTC  READINGS  places=8 letters=16 seen_sha256=14a933bc86c1b216fc25cde6e8678bd77b5e734376fcc5ae89a49c61db9a6465
2026-12-02 13:24:03 UTC  CROP  P01 P01_c02.jpg scan_box=689,170,819,242 size=700x388
2026-12-02 13:24:03 UTC  CROP  P05 P05_c04.jpg scan_box=653,1286,739,1382 size=627x700
2026-12-02 13:28:09 UTC  APPLY  places=8 changed=4 page_sha256=f462e97dd5543de5cdc9470cb31ef20c7dca552cd1bc593620f9a603b165d543 answers_sha256=d2e9a70f53f3221d12276b693b81733664cfbec025aa8c2320083e29e6e203e4 unknown_commands=0
2026-12-02 13:28:09 UTC  DONE  all conditions hold
2026-12-02 13:31:39 UTC  DONE  all conditions hold
```
