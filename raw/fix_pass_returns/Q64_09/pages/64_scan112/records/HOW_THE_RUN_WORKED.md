# How the run worked: Q64_09_64_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_09_64_112

Page: cote 64, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:13 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=24
2026-12-02 12:27:31 UTC  CROP  P01 P01_c01.jpg scan_box=383,186,488,264 size=700x520
2026-12-02 12:27:32 UTC  CROP  P06 P06_c01.jpg scan_box=807,510,1003,582 size=700x257
2026-12-02 12:27:32 UTC  CROP  P06 P06_c02.jpg scan_box=828,583,1022,667 size=700x303
2026-12-02 12:27:32 UTC  CROP  P09 P09_c01.jpg scan_box=573,888,710,970 size=700x419
2026-12-02 12:27:32 UTC  CROP  P15 P15_c01.jpg scan_box=234,1397,369,1509 size=700x581
2026-12-02 12:27:32 UTC  CROP  P17 P17_c01.jpg scan_box=243,1517,438,1638 size=700x434
2026-12-02 12:27:33 UTC  CROP  P19 P19_c01.jpg scan_box=527,1679,646,1768 size=700x524
2026-12-02 12:27:33 UTC  CROP  P22 P22_c01.jpg scan_box=1469,1830,1576,1910 size=700x523
2026-12-02 12:27:33 UTC  CROP  P24 P24_c01.jpg scan_box=807,2245,1007,2316 size=700x248
2026-12-02 12:27:33 UTC  CROP  X01 X01_c01.jpg scan_box=1450,1077,1658,1172 size=700x320 on=G02
2026-12-02 12:29:06 UTC  CROP  P24 P24_c02.jpg scan_box=1173,2227,1296,2313 size=700x489
2026-12-02 12:29:49 UTC  READINGS  places=8 letters=16 seen_sha256=39ffdd8c630a8345944e332fe2316c6c0a772a30b8e7d6004dd817b27be53013
2026-12-02 12:32:13 UTC  CROP  X02 X02_c01.jpg scan_box=943,1569,996,1641 size=515x700 on=G03
2026-12-02 12:33:51 UTC  APPLY  places=8 changed=6 page_sha256=da240f2bc0a1e0c9e613a227367dfb5cb7496ab21f4906940819da161c09d750 answers_sha256=95eeded22c89744d6af9c7fea827a58aa401a11df064fe621b8e50a1617c6564 unknown_commands=0
2026-12-02 12:33:51 UTC  DONE  all conditions hold
2026-12-02 13:15:34 UTC  DONE  all conditions hold
```
