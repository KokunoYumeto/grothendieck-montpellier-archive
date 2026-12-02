# How the run worked: Q126_02_126_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_02_126_008

Page: cote 126, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:30:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:45 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-02 12:06:30 UTC  CROP  P01 P01_c01.jpg scan_box=334,69,427,143 size=700x557
2026-12-02 12:06:30 UTC  CROP  P03 P03_c01.jpg scan_box=948,85,1243,152 size=700x159
2026-12-02 12:06:30 UTC  CROP  P04 P04_c01.jpg scan_box=627,155,944,252 size=700x214
2026-12-02 12:06:30 UTC  CROP  P05 P05_c01.jpg scan_box=360,497,489,577 size=700x434
2026-12-02 12:06:30 UTC  CROP  P06 P06_c01.jpg scan_box=1188,490,1258,569 size=620x700
2026-12-02 12:06:31 UTC  CROP  P07 P07_c01.jpg scan_box=619,724,883,952 size=700x605
2026-12-02 12:06:31 UTC  CROP  P07 P07_c02.jpg scan_box=827,721,1145,958 size=700x522
2026-12-02 12:06:31 UTC  CROP  P08 P08_c01.jpg scan_box=652,974,980,1077 size=700x220
2026-12-02 12:06:31 UTC  CROP  P10 P10_c01.jpg scan_box=1488,1141,1655,1244 size=700x432
2026-12-02 12:06:31 UTC  CROP  P11 P11_c01.jpg scan_box=706,1381,1039,1462 size=700x170
2026-12-02 12:06:31 UTC  CROP  P11 P11_c02.jpg scan_box=1033,1372,1382,1454 size=700x164
2026-12-02 12:06:32 UTC  CROP  P14 P14_c01.jpg scan_box=1144,1666,1431,1744 size=700x190
2026-12-02 12:07:12 UTC  READINGS  places=8 letters=16 seen_sha256=0e3329fb877ab2f5d88d69e057ace411712709813535a0da5ad34084a87175e9
2026-12-02 12:07:53 UTC  CROP  P11 P11_c03.jpg scan_box=1195,1378,1332,1448 size=700x358
2026-12-02 12:08:40 UTC  APPLY  places=8 changed=5 page_sha256=bcce0ee5dfb95e3869494ae6c6e3a485bbcb3901f87981ddf5aac0d320fd8e59 answers_sha256=c2fddd018a415d7fbd88c07f75c04538310cd8514af99cdb9361a2aed4b034f5 unknown_commands=0
2026-12-02 12:08:40 UTC  DONE  all conditions hold
2026-12-02 12:30:49 UTC  DONE  all conditions hold
```
