# How the run worked: Q60_06_60_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_06_60_033

Page: cote 60, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 13:48:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:22 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=17
2026-12-02 13:10:34 UTC  CROP  P02 P02_c01.jpg scan_box=592,193,781,270 size=700x285
2026-12-02 13:10:34 UTC  CROP  P04 P04_c01.jpg scan_box=876,257,1034,317 size=700x266
2026-12-02 13:10:34 UTC  CROP  P05 P05_c01.jpg scan_box=214,357,316,449 size=700x631
2026-12-02 13:10:34 UTC  CROP  P07 P07_c01.jpg scan_box=631,346,772,404 size=700x288
2026-12-02 13:10:34 UTC  CROP  P08 P08_c01.jpg scan_box=1028,339,1266,420 size=700x238
2026-12-02 13:10:34 UTC  CROP  P09 P09_c01.jpg scan_box=710,662,1016,757 size=700x217
2026-12-02 13:10:35 UTC  CROP  P10 P10_c01.jpg scan_box=1256,652,1493,750 size=700x289
2026-12-02 13:10:35 UTC  CROP  P11 P11_c01.jpg scan_box=594,861,858,967 size=700x281
2026-12-02 13:10:35 UTC  CROP  P12 P12_c01.jpg scan_box=207,999,610,1082 size=700x144
2026-12-02 13:10:35 UTC  CROP  P13 P13_c01.jpg scan_box=306,1079,786,1196 size=700x171 on=G02
2026-12-02 13:10:35 UTC  CROP  P14 P14_c01.jpg scan_box=248,1257,460,1372 size=700x380
2026-12-02 13:10:35 UTC  CROP  P14 P14_c02.jpg scan_box=683,1202,873,1317 size=700x424
2026-12-02 13:10:35 UTC  CROP  P15 P15_c01.jpg scan_box=761,1393,1229,1551 size=700x236
2026-12-02 13:10:36 UTC  CROP  P16 P16_c01.jpg scan_box=607,1703,931,1825 size=700x264
2026-12-02 13:10:36 UTC  CROP  P16 P16_c02.jpg scan_box=1201,1691,1621,1807 size=700x193
2026-12-02 13:10:36 UTC  CROP  P17 P17_c01.jpg scan_box=833,1873,1103,1973 size=700x259
2026-12-02 13:10:36 UTC  CROP  P17 P17_c02.jpg scan_box=1365,1918,1594,2016 size=700x300
2026-12-02 13:13:09 UTC  READINGS  places=14 letters=27 seen_sha256=efb2df10a734ff7e37f3b5b88e576dc3c2a1683d388c10224f073986a8579223
2026-12-02 13:14:36 UTC  CROP  P17 P17_c03.jpg scan_box=1383,1836,1677,2054 size=700x519 on=page.jpg
2026-12-02 13:15:56 UTC  APPLY  places=14 changed=13 page_sha256=0065fcb04df72aca75b604e487120b169268568aac8ebff1dad6dcadf9bf9500 answers_sha256=79540d6bcd7c7eb3fb8a2715f3e0fb8f46b79603ad350550bb824fa113119fdb unknown_commands=0
2026-12-02 13:15:56 UTC  DONE  all conditions hold
2026-12-02 13:48:15 UTC  DONE  all conditions hold
```
