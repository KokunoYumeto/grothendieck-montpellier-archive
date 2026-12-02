# How the run worked: Q13s_01_13_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13s_01_13_009

Page: cote 13, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:38 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=19
2026-12-02 15:44:47 UTC  CROP  P03 P03_c01.jpg scan_box=202,486,420,563 size=700x247
2026-12-02 15:44:48 UTC  CROP  P04 P04_c01.jpg scan_box=25,486,329,670 size=700x424
2026-12-02 15:44:48 UTC  CROP  P06 P06_c01.jpg scan_box=537,518,967,588 size=700x114
2026-12-02 15:44:49 UTC  CROP  P06 P06_c02.jpg scan_box=1148,514,1666,661 size=700x199
2026-12-02 15:44:49 UTC  CROP  P07 P07_c01.jpg scan_box=221,548,547,635 size=700x187
2026-12-02 15:44:50 UTC  CROP  P10 P10_c01.jpg scan_box=666,1119,1000,1228 size=700x228
2026-12-02 15:44:50 UTC  CROP  P12 P12_c01.jpg scan_box=642,1224,797,1316 size=700x415
2026-12-02 15:44:51 UTC  CROP  P13 P13_c01.jpg scan_box=628,1627,886,1718 size=700x247
2026-12-02 15:44:51 UTC  CROP  P15 P15_c01.jpg scan_box=336,1838,566,1904 size=700x201
2026-12-02 15:44:51 UTC  CROP  P17 P17_c01.jpg scan_box=648,1968,900,2050 size=700x228
2026-12-02 15:44:52 UTC  CROP  P17 P17_c02.jpg scan_box=1390,1968,1645,2037 size=700x189
2026-12-02 15:44:52 UTC  CROP  P20 P20_c01.jpg scan_box=1276,640,1670,837 size=700x350 on=G01
2026-12-02 15:45:44 UTC  CROP  P04 P04_c02.jpg scan_box=22,429,359,528 size=700x206
2026-12-02 15:45:44 UTC  CROP  X01 X01_c01.jpg scan_box=318,1972,893,2068 size=700x117 on=G03
2026-12-02 15:46:42 UTC  READINGS  places=10 letters=11 seen_sha256=b54950dab876db817cc3e380cce0dc2a19da5e02216b7c07b91aeb630e69e7cd
2026-12-02 15:49:28 UTC  APPLY  places=10 changed=8 page_sha256=453bc183569cf88d595716d867b7ce044cd8bd917dc7038ae0c500ce1efe8330 answers_sha256=b3a9200b9a856c569049c91dbb49da1011bb2bc3af91fb30b067f5e811fbfb36 unknown_commands=0
2026-12-02 15:49:28 UTC  DONE  all conditions hold
```
