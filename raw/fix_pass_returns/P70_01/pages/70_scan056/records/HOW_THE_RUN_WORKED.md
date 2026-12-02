# How the run worked: P70_01_70_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_01_70_056

Page: cote 70, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:59 UTC.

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
| a letter | 2 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: X01 (none (G01 x0.84)).

## The log

```
2026-12-02 08:02:50 UTC  PLACES  places=11 pictures=2 his=0 placed_by_map=11
2026-12-02 08:04:13 UTC  CROP  P01 P01_c01.jpg scan_box=697,56,866,153 size=700x402
2026-12-02 08:04:13 UTC  CROP  P03 P03_c01.jpg scan_box=1270,100,1557,165 size=700x159
2026-12-02 08:04:14 UTC  CROP  P04 P04_c01.jpg scan_box=318,141,509,223 size=700x301
2026-12-02 08:04:14 UTC  CROP  P05 P05_c01.jpg scan_box=1020,132,1289,197 size=700x169
2026-12-02 08:04:14 UTC  CROP  P05 P05_c02.jpg scan_box=1284,139,1526,204 size=700x188
2026-12-02 08:04:14 UTC  CROP  P06 P06_c01.jpg scan_box=477,207,683,304 size=700x330
2026-12-02 08:04:14 UTC  CROP  P06 P06_c02.jpg scan_box=404,306,636,452 size=700x441
2026-12-02 08:04:14 UTC  CROP  P06 P06_c03.jpg scan_box=799,297,941,390 size=700x458
2026-12-02 08:04:14 UTC  CROP  P07 P07_c01.jpg scan_box=283,514,645,607 size=700x180
2026-12-02 08:04:15 UTC  CROP  P08 P08_c01.jpg scan_box=1492,532,1600,637 size=700x681
2026-12-02 08:04:15 UTC  CROP  P10 P10_c01.jpg scan_box=890,624,1082,746 size=700x445
2026-12-02 08:04:15 UTC  CROP  P11 P11_c01.jpg scan_box=539,766,696,844 size=700x348
2026-12-02 08:04:15 UTC  CROP  P11 P11_c02.jpg scan_box=888,832,1180,906 size=700x177
2026-12-02 08:04:15 UTC  CROP  P11 P11_c03.jpg scan_box=1294,826,1601,916 size=700x205
2026-12-02 08:04:15 UTC  CROP  P11 P11_c04.jpg scan_box=1295,915,1579,1043 size=700x315
2026-12-02 08:05:48 UTC  READINGS  places=11 letters=20 seen_sha256=0a797b09387fd8f4c7b9eb4a40a3d08c0d3eec79d70a203c9fa1465855b9e1f5
2026-12-02 08:10:23 UTC  APPLY  places=11 changed=10 page_sha256=b48740e1394504109fa218c6212db0c5f726d6d2007fa87140828ce7de6fac1b answers_sha256=bd8a05650d38b1baf64550ead8626b76d5e9ab09f13d3d1243c2521179e3d202 unknown_commands=0
2026-12-02 08:10:23 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:12:13 UTC  CROP  P02 P02_c01.jpg scan_box=877,73,961,146 size=700x608
2026-12-02 08:13:23 UTC  APPLY  places=11 changed=10 page_sha256=b48740e1394504109fa218c6212db0c5f726d6d2007fa87140828ce7de6fac1b answers_sha256=2e48edc4f715559cf27429966a8c048315ee212c628f0c5f44649e469bd2d723 unknown_commands=0
2026-12-02 08:13:23 UTC  DONE  all conditions hold
2026-12-02 08:31:59 UTC  DONE  all conditions hold
```
