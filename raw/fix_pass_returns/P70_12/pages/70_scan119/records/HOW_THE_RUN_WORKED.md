# How the run worked: P70_12_70_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_12_70_119

Page: cote 70, scan 119. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: P02 (none (G01 x0.97)), X02 (none (G01 x0.97)), X03 (none (G01 x0.97)), X04 (none (G01 x0.97)), P12 (none (G02 x1.00)), X06 (none (G03 x0.89)).

## The log

```
2026-12-02 08:04:40 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=19
2026-12-02 08:06:26 UTC  CROP  P01 P01_c01.jpg scan_box=306,62,571,147 size=700x225
2026-12-02 08:06:26 UTC  CROP  P03 P03_c01.jpg scan_box=309,145,716,232 size=700x150
2026-12-02 08:06:26 UTC  CROP  P04 P04_c01.jpg scan_box=885,120,1233,237 size=700x235
2026-12-02 08:06:26 UTC  CROP  P05 P05_c01.jpg scan_box=1434,140,1500,225 size=544x700
2026-12-02 08:06:26 UTC  CROP  P06 P06_c01.jpg scan_box=324,239,569,311 size=700x206
2026-12-02 08:06:27 UTC  CROP  P07 P07_c01.jpg scan_box=865,240,1237,318 size=700x147
2026-12-02 08:06:27 UTC  CROP  P08 P08_c01.jpg scan_box=1480,226,1653,316 size=700x364
2026-12-02 08:06:27 UTC  CROP  P09 P09_c01.jpg scan_box=1067,344,1266,418 size=700x260
2026-12-02 08:06:27 UTC  CROP  P11 P11_c01.jpg scan_box=1241,722,1430,816 size=700x348
2026-12-02 08:06:27 UTC  CROP  P13 P13_c01.jpg scan_box=500,1207,845,1297 size=700x183
2026-12-02 08:06:27 UTC  CROP  P14 P14_c01.jpg scan_box=258,1313,706,1414 size=700x158
2026-12-02 08:06:27 UTC  CROP  P16 P16_c01.jpg scan_box=596,1755,997,1858 size=700x180
2026-12-02 08:06:28 UTC  CROP  P17 P17_c01.jpg scan_box=549,1978,727,2067 size=700x350
2026-12-02 08:06:28 UTC  CROP  P17 P17_c02.jpg scan_box=1000,1927,1345,2167 size=700x487
2026-12-02 08:06:28 UTC  CROP  P18 P18_c01.jpg scan_box=641,2190,752,2266 size=700x479
2026-12-02 08:08:29 UTC  READINGS  places=14 letters=28 seen_sha256=3a6721382f2863707d340ba790700534a3448eadb5b3d62e57bb784dd8e2baca
2026-12-02 08:09:38 UTC  CROP  P17 P17_c03.jpg scan_box=1124,2073,1347,2165 size=700x289
2026-12-02 08:11:37 UTC  APPLY  places=14 changed=13 page_sha256=e8b989ffbc2e75264652d0444791dcde5a7a9d6899e7e853e50986155352969a answers_sha256=d9c795ddc42d869e0140439f38d856d919156e129c42baa106fa31b805b407b3 unknown_commands=0
2026-12-02 08:11:37 UTC  DONE  all conditions hold
2026-12-02 08:29:30 UTC  DONE  all conditions hold
2026-12-02 08:32:29 UTC  DONE  all conditions hold
```
