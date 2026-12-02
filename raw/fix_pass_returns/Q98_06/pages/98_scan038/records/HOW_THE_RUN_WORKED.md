# How the run worked: Q98_06_98_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_06_98_038

Page: cote 98, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P10 (none (G02 x0.90)).

## The log

```
2026-12-02 11:30:18 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=14
2026-12-02 11:31:03 UTC  CROP  P04 P04_c01.jpg scan_box=907,216,1157,294 size=700x218
2026-12-02 11:31:03 UTC  CROP  P05 P05_c01.jpg scan_box=1167,307,1416,386 size=700x222
2026-12-02 11:31:04 UTC  CROP  P07 P07_c01.jpg scan_box=767,492,890,595 size=700x586
2026-12-02 11:31:04 UTC  CROP  P07 P07_c02.jpg scan_box=896,511,1231,597 size=700x180
2026-12-02 11:31:04 UTC  CROP  P08 P08_c01.jpg scan_box=797,625,936,723 size=700x494
2026-12-02 11:31:04 UTC  CROP  P08 P08_c02.jpg scan_box=933,630,1162,716 size=700x263
2026-12-02 11:31:04 UTC  CROP  P06 P06_c01.jpg scan_box=1466,332,1562,389 size=700x416
2026-12-02 11:31:04 UTC  CROP  P09 P09_c01.jpg scan_box=661,777,830,841 size=700x265
2026-12-02 11:31:04 UTC  CROP  P11 P11_c01.jpg scan_box=350,1096,1610,1168 size=700x40
2026-12-02 11:31:05 UTC  CROP  P12 P12_c01.jpg scan_box=982,1157,1422,1260 size=700x164
2026-12-02 11:31:05 UTC  CROP  P13 P13_c01.jpg scan_box=476,1280,694,1386 size=700x340
2026-12-02 11:31:05 UTC  CROP  P13 P13_c02.jpg scan_box=685,1288,928,1366 size=700x225
2026-12-02 11:31:05 UTC  CROP  P13 P13_c03.jpg scan_box=936,1282,1141,1376 size=700x321
2026-12-02 11:31:05 UTC  CROP  P14 P14_c01.jpg scan_box=954,1390,1089,1496 size=700x550
2026-12-02 11:31:05 UTC  CROP  P14 P14_c02.jpg scan_box=1101,1395,1292,1470 size=700x275
2026-12-02 11:32:52 UTC  READINGS  places=11 letters=22 seen_sha256=1df0374a0d9f35b464baee00680966ca99366d4daa76f6d3164744b3d7dc2f53
2026-12-02 11:34:23 UTC  CROP  P12 P12_c02.jpg scan_box=1132,1165,1366,1213 size=700x144
2026-12-02 11:36:16 UTC  APPLY  places=11 changed=4 page_sha256=fc3a89240bb8cac2487d7f820da6d70bbce62e26527564256c63337003028fa5 answers_sha256=2b709695e62175c50077d722be0454bb205d9fc7d20472187fb056790af0b0e0 unknown_commands=0
2026-12-02 11:36:17 UTC  DONE  all conditions hold
2026-12-02 12:07:50 UTC  DONE  all conditions hold
```
