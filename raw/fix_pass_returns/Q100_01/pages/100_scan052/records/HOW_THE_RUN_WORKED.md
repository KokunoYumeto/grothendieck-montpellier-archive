# How the run worked: Q100_01_100_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_01_100_052

Page: cote 100, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P13 (none (G04 x0.88)).

## The log

```
2026-12-02 13:00:49 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=20
2026-12-02 13:03:51 UTC  CROP  P01 P01_c01.jpg scan_box=1256,222,1597,274 size=700x107
2026-12-02 13:03:51 UTC  CROP  P02 P02_c01.jpg scan_box=279,254,480,320 size=700x230
2026-12-02 13:03:51 UTC  CROP  P03 P03_c01.jpg scan_box=1165,246,1584,327 size=700x135
2026-12-02 13:03:52 UTC  CROP  P04 P04_c01.jpg scan_box=716,333,898,394 size=700x235
2026-12-02 13:03:52 UTC  CROP  P05 P05_c01.jpg scan_box=478,495,815,564 size=700x143
2026-12-02 13:03:52 UTC  CROP  P05 P05_c02.jpg scan_box=1175,466,1668,553 size=700x124
2026-12-02 13:03:53 UTC  CROP  P05 P05_c03.jpg scan_box=874,541,1571,606 size=700x65
2026-12-02 13:03:53 UTC  CROP  P06 P06_c01.jpg scan_box=454,791,884,886 size=700x155
2026-12-02 13:03:54 UTC  CROP  P09 P09_c01.jpg scan_box=1222,1031,1402,1110 size=700x307
2026-12-02 13:03:54 UTC  CROP  P10 P10_c01.jpg scan_box=554,1141,796,1217 size=700x220
2026-12-02 13:03:54 UTC  CROP  P11 P11_c01.jpg scan_box=230,1331,445,1419 size=700x287
2026-12-02 13:03:55 UTC  CROP  P12 P12_c01.jpg scan_box=759,1294,1173,1379 size=700x144
2026-12-02 13:03:55 UTC  CROP  P14 P14_c01.jpg scan_box=1530,1465,1614,1531 size=700x550
2026-12-02 13:03:55 UTC  CROP  P16 P16_c01.jpg scan_box=1014,1650,1176,1739 size=700x385
2026-12-02 13:03:56 UTC  CROP  P19 P19_c01.jpg scan_box=625,1837,868,1913 size=700x219
2026-12-02 13:03:56 UTC  CROP  P20 P20_c01.jpg scan_box=621,1958,1036,2071 size=700x191
2026-12-02 13:03:56 UTC  CROP  P20 P20_c02.jpg scan_box=1026,1926,1622,2061 size=700x159
2026-12-02 13:05:53 UTC  READINGS  places=17 letters=32 seen_sha256=6b2a2541a0e69aca4fd222a57cde7bd239e2b0f0b113b7dbefb2ae3b6c7e2cd3
2026-12-02 13:08:41 UTC  CROP  P03 P03_c02.jpg scan_box=1253,470,1628,577 size=700x200 on=G02
2026-12-02 13:08:41 UTC  CROP  P08 P08_c01.jpg scan_box=225,1057,321,1143 size=700x627
2026-12-02 13:12:00 UTC  CROP  X01 X01_c01.jpg scan_box=722,879,1045,970 size=700x197 on=G03
2026-12-02 13:14:31 UTC  APPLY  places=17 changed=11 page_sha256=47577732cd9c7769c24e6ddfa82c919abbf95d5717a73e50b73d365c7449d993 answers_sha256=e49ca957d084f4c192e56e252216cb145c4913454f7eefa5cafe67c878edf851 unknown_commands=0
2026-12-02 13:14:31 UTC  DONE  all conditions hold
2026-12-02 13:18:12 UTC  APPLY  places=17 changed=11 page_sha256=47577732cd9c7769c24e6ddfa82c919abbf95d5717a73e50b73d365c7449d993 answers_sha256=3978da9f3b5d8c9dfa67ad8783002354a396d825dfd081203a0c1c4232dc31fc unknown_commands=0
2026-12-02 13:18:12 UTC  DONE  all conditions hold
2026-12-02 13:18:41 UTC  DONE  all conditions hold
```
