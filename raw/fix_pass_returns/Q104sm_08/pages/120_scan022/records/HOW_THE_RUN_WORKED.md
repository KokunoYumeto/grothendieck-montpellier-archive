# How the run worked: Q104sm_08_120_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q104sm_08_120_022

Page: cote 120, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:56 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-02 15:58:49 UTC  CROP  P01 P01_c01.jpg scan_box=299,65,501,165 size=700x347
2026-12-02 15:58:50 UTC  CROP  P08 P08_c01.jpg scan_box=911,1846,1176,1941 size=700x251
2026-12-02 15:58:50 UTC  CROP  P09 P09_c01.jpg scan_box=1220,1842,1446,1942 size=700x310
2026-12-02 15:58:51 UTC  CROP  P10 P10_c01.jpg scan_box=934,1978,1400,2065 size=700x131
2026-12-02 15:58:51 UTC  CROP  P11 P11_c01.jpg scan_box=1087,2087,1455,2171 size=700x160
2026-12-02 15:58:52 UTC  CROP  P12 P12_c01.jpg scan_box=402,2189,608,2278 size=700x302
2026-12-02 15:58:52 UTC  CROP  P13 P13_c01.jpg scan_box=1035,912,1663,1084 size=700x192 on=page.jpg
2026-12-02 15:58:53 UTC  CROP  P13 P13_c02.jpg scan_box=1011,1056,1671,1184 size=700x136 on=page.jpg
2026-12-02 16:00:31 UTC  CROP  P13 P13_c03.jpg scan_box=1027,1092,1387,1148 size=700x109 on=page.jpg
2026-12-02 16:01:00 UTC  READINGS  places=7 letters=12 seen_sha256=f99e00229eb06c976bfbb5891402119bb1c98a3f7992fff9a50e11aa32f6ac74
2026-12-02 16:02:01 UTC  CROP  X01 X01_c01.jpg scan_box=1210,1998,1281,2056 size=700x572 on=G04
2026-12-02 16:03:05 UTC  APPLY  places=7 changed=4 page_sha256=88272f0a3794ff77aa5cfe7a7417d5ab8ed19eb210bbde42ffd954c14380498e answers_sha256=86fc0075451a0f1b5a0f3b3199136fad38f3f5d4b659d2074621e2abca71c5e1 unknown_commands=0
2026-12-02 16:03:05 UTC  DONE  all conditions hold
```
