# How the run worked: Q158_08_158_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_08_158_047

Page: cote 158, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 12 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:46 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-02 11:56:50 UTC  CROP  P01 P01_c01.jpg scan_box=331,148,517,207 size=700x222
2026-12-02 11:56:50 UTC  CROP  P02 P02_c01.jpg scan_box=820,135,1037,207 size=700x232
2026-12-02 11:56:50 UTC  CROP  P03 P03_c01.jpg scan_box=319,188,546,245 size=700x176
2026-12-02 11:56:50 UTC  CROP  P04 P04_c01.jpg scan_box=268,301,485,362 size=700x197
2026-12-02 11:56:50 UTC  CROP  P05 P05_c01.jpg scan_box=1138,291,1368,362 size=700x216
2026-12-02 11:56:51 UTC  CROP  P06 P06_c01.jpg scan_box=256,343,491,408 size=700x194
2026-12-02 11:56:51 UTC  CROP  P07 P07_c01.jpg scan_box=821,326,1041,389 size=700x200
2026-12-02 11:56:51 UTC  CROP  P08 P08_c01.jpg scan_box=823,363,1061,428 size=700x191
2026-12-02 11:56:51 UTC  CROP  P09 P09_c01.jpg scan_box=213,448,546,512 size=700x135
2026-12-02 11:56:51 UTC  CROP  P10 P10_c01.jpg scan_box=86,512,565,579 size=700x98
2026-12-02 11:56:52 UTC  CROP  P11 P11_c01.jpg scan_box=810,513,955,576 size=700x304
2026-12-02 11:56:52 UTC  CROP  P12 P12_c01.jpg scan_box=410,688,816,745 size=700x98
2026-12-02 11:56:52 UTC  CROP  P14 P14_c01.jpg scan_box=1115,654,1439,791 size=700x296
2026-12-02 11:56:52 UTC  CROP  P15 P15_c01.jpg scan_box=1199,722,1565,787 size=700x124
2026-12-02 11:56:52 UTC  CROP  P16 P16_c01.jpg scan_box=798,1226,1112,1361 size=700x301
2026-12-02 11:56:53 UTC  CROP  P17 P17_c01.jpg scan_box=381,1361,768,1481 size=700x217
2026-12-02 11:56:53 UTC  CROP  P18 P18_c01.jpg scan_box=547,1422,790,1582 size=700x461
2026-12-02 11:56:53 UTC  CROP  P18 P18_c02.jpg scan_box=1396,1446,1682,1547 size=700x247
2026-12-02 11:56:53 UTC  CROP  P19 P19_c01.jpg scan_box=255,2228,714,2343 size=700x175
2026-12-02 11:56:53 UTC  CROP  P19 P19_c02.jpg scan_box=439,2125,1103,2277 size=700x160
2026-12-02 11:58:29 UTC  READINGS  places=18 letters=36 seen_sha256=366dcaaf06f03f4fe7753877cc60960814f498217e017a5e5c4a458f9ec10758
2026-12-02 11:59:11 UTC  CROP  P15 P15_c02.jpg scan_box=271,838,650,934 size=700x177
2026-12-02 11:59:11 UTC  CROP  P19 P19_c03.jpg scan_box=860,1860,1021,1955 size=700x413
2026-12-02 12:01:55 UTC  APPLY  places=18 changed=5 page_sha256=e8cffa1143d663bcaccaddb47e449ed9c817c7e3e79e276766aacd91b161a8a0 answers_sha256=9a613c797760c64cf2f643ada1e74ddefe193c4f57801a31804be9d745013107 unknown_commands=0
2026-12-02 12:01:55 UTC  DONE  all conditions hold
2026-12-02 12:10:03 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
