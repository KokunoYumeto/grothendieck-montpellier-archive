# How the run worked: Q31_08_31_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_08_31_095

Page: cote 31, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:04 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-02 08:45:13 UTC  CROP  P02 P02_c01.jpg scan_box=1202,135,1346,214 size=700x384
2026-12-02 08:45:13 UTC  CROP  P03 P03_c01.jpg scan_box=239,207,615,328 size=700x225
2026-12-02 08:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=240,365,354,452 size=700x534
2026-12-02 08:45:14 UTC  CROP  P05 P05_c01.jpg scan_box=1196,349,1286,443 size=670x700
2026-12-02 08:45:14 UTC  CROP  P06 P06_c01.jpg scan_box=286,480,425,566 size=700x433
2026-12-02 08:45:14 UTC  CROP  P08 P08_c01.jpg scan_box=938,476,1097,548 size=700x317
2026-12-02 08:45:14 UTC  CROP  P09 P09_c01.jpg scan_box=289,582,563,663 size=700x207
2026-12-02 08:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=677,588,790,669 size=700x502
2026-12-02 08:45:15 UTC  CROP  P11 P11_c01.jpg scan_box=787,583,1001,667 size=700x275
2026-12-02 08:45:15 UTC  CROP  P12 P12_c01.jpg scan_box=592,687,937,783 size=700x195
2026-12-02 08:45:15 UTC  CROP  P13 P13_c01.jpg scan_box=1305,931,1506,1001 size=700x244
2026-12-02 08:45:16 UTC  CROP  P14 P14_c01.jpg scan_box=1363,1376,1607,1468 size=700x264
2026-12-02 08:45:16 UTC  CROP  P15 P15_c01.jpg scan_box=1383,1465,1641,1545 size=700x217
2026-12-02 08:45:16 UTC  CROP  P16 P16_c01.jpg scan_box=297,1749,408,1857 size=700x681
2026-12-02 08:45:16 UTC  CROP  P17 P17_c01.jpg scan_box=548,1751,673,1851 size=700x560
2026-12-02 08:45:17 UTC  CROP  P18 P18_c01.jpg scan_box=975,1733,1582,1832 size=700x114
2026-12-02 08:45:17 UTC  CROP  P19 P19_c01.jpg scan_box=1101,1835,1221,1925 size=700x525
2026-12-02 08:45:17 UTC  CROP  P20 P20_c01.jpg scan_box=314,1958,481,2033 size=700x314
2026-12-02 08:45:17 UTC  CROP  P21 P21_c01.jpg scan_box=854,1929,948,2009 size=700x596
2026-12-02 08:45:17 UTC  CROP  P22 P22_c01.jpg scan_box=512,2006,806,2082 size=700x181
2026-12-02 08:45:18 UTC  CROP  P23 P23_c01.jpg scan_box=1366,2008,1466,2068 size=700x420
2026-12-02 08:45:18 UTC  CROP  P24 P24_c01.jpg scan_box=1309,2079,1480,2142 size=700x258
2026-12-02 08:46:25 UTC  READINGS  places=22 letters=44 seen_sha256=df2ec68ba7cb5ae726204674f8835f5ec56b55633ede5cce14c4304b4f6503d1
2026-12-02 08:47:20 UTC  CROP  P06 P06_c02.jpg scan_box=456,472,624,548 size=700x317
2026-12-02 08:47:20 UTC  CROP  P14 P14_c02.jpg scan_box=910,1240,1174,1333 size=700x247
2026-12-02 08:49:11 UTC  APPLY  places=22 changed=7 page_sha256=9070e403e166dd9cc731a782a1cb6273718cf2ac9c9febd6f42a6577b42ecaf8 answers_sha256=d8c7bbbd33c0d9e9c60fe419a493a4a6e165ffbed1c5ee77f285dc97c85d47be unknown_commands=0
2026-12-02 08:49:11 UTC  DONE  all conditions hold
2026-12-02 09:09:19 UTC  DONE  all conditions hold
```
