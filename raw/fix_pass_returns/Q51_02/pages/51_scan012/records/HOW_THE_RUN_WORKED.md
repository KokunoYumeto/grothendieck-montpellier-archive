# How the run worked: Q51_02_51_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_02_51_012

Page: cote 51, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:12 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=25
2026-12-02 09:30:39 UTC  CROP  P01 P01_c01.jpg scan_box=337,237,592,352 size=700x316
2026-12-02 09:30:39 UTC  CROP  P06 P06_c01.jpg scan_box=387,733,598,801 size=700x226
2026-12-02 09:30:39 UTC  CROP  P07 P07_c01.jpg scan_box=771,727,982,794 size=700x222
2026-12-02 09:30:39 UTC  CROP  P08 P08_c01.jpg scan_box=1179,827,1319,911 size=700x420
2026-12-02 09:30:40 UTC  CROP  P10 P10_c01.jpg scan_box=650,1115,935,1234 size=700x292
2026-12-02 09:30:40 UTC  CROP  P13 P13_c01.jpg scan_box=809,1256,878,1304 size=700x487
2026-12-02 09:30:40 UTC  CROP  P15 P15_c01.jpg scan_box=519,1309,599,1396 size=644x700
2026-12-02 09:30:40 UTC  CROP  P17 P17_c01.jpg scan_box=1040,1394,1226,1465 size=700x267
2026-12-02 09:30:40 UTC  CROP  P19 P19_c01.jpg scan_box=1169,1492,1247,1545 size=700x476
2026-12-02 09:30:40 UTC  CROP  P20 P20_c01.jpg scan_box=836,1613,1080,1727 size=700x327
2026-12-02 09:30:40 UTC  CROP  P21 P21_c01.jpg scan_box=1030,1746,1123,1799 size=700x399
2026-12-02 09:30:41 UTC  CROP  P22 P22_c01.jpg scan_box=1171,1738,1371,1812 size=700x259
2026-12-02 09:30:41 UTC  CROP  P24 P24_c01.jpg scan_box=1068,1967,1170,2022 size=700x377
2026-12-02 09:30:41 UTC  CROP  P25 P25_c01.jpg scan_box=684,2038,907,2114 size=700x239
2026-12-02 09:31:55 UTC  READINGS  places=13 letters=25 seen_sha256=f9b65a8b86911287cc4ba7268faf1fd3ee0126dfdd0d200bee12af77b3b57936
2026-12-02 09:33:26 UTC  CROP  P15 P15_c02.jpg scan_box=612,1313,695,1382 size=700x582
2026-12-02 09:35:07 UTC  APPLY  places=13 changed=7 page_sha256=1d033946e33e87e4008afa5bf409db980533d3f8b1d4f07f799cda84e67bb671 answers_sha256=d4285cf0f80dbbeb76eff18b38e28c603228582f9034706eaf4ae8debfcb5d50 unknown_commands=0
2026-12-02 09:35:07 UTC  DONE  all conditions hold
2026-12-02 09:47:19 UTC  DONE  all conditions hold
```
