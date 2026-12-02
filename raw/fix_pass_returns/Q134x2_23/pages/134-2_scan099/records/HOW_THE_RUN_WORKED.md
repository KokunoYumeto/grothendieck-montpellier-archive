# How the run worked: Q134x2_23_134-2_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_23_134-2_099

Page: cote 134-2, scan 99. Written by tools/done.py from out/progress.log, 2026-12-02 19:40:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:36:13 UTC  PLACES  places=7 pictures=9 his=0 placed_by_map=26
2026-12-02 19:36:54 UTC  CROP  P01 P01_c01.jpg scan_box=1163,108,1284,155 size=700x272
2026-12-02 19:36:55 UTC  CROP  P03 P03_c01.jpg scan_box=868,337,1071,392 size=700x190
2026-12-02 19:36:56 UTC  CROP  P16 P16_c01.jpg scan_box=413,1410,608,1468 size=700x208
2026-12-02 19:36:56 UTC  CROP  P22 P22_c01.jpg scan_box=387,1936,496,1999 size=700x405
2026-12-02 19:36:57 UTC  CROP  P23 P23_c01.jpg scan_box=1483,1935,1607,2002 size=700x378
2026-12-02 19:36:58 UTC  CROP  P24 P24_c01.jpg scan_box=1288,2041,1390,2120 size=700x542
2026-12-02 19:36:58 UTC  CROP  P26 P26_c01.jpg scan_box=853,2185,1199,2258 size=700x148
2026-12-02 19:36:59 UTC  CROP  X01 X01_c01.jpg scan_box=386,877,591,934 size=700x195 on=G04
2026-12-02 19:37:58 UTC  READINGS  places=7 letters=7 seen_sha256=6208d2261d072e2a0b947c844003017881e3d2f2119293fe18cec8304cf0c25c
2026-12-02 19:39:17 UTC  CROP  X01 X01_c02.jpg scan_box=1071,1465,1240,1517 size=700x215 on=G06
2026-12-02 19:40:30 UTC  APPLY  places=7 changed=5 page_sha256=48f296b271d4d037c54b8edd357541e6402e57aecac829c2ca0a4508e581e712 answers_sha256=6eb688fd13156805daf1297bc0f6132efe37de42a7e5038eacad1bef61adfdce unknown_commands=0
2026-12-02 19:40:30 UTC  DONE  all conditions hold
```
