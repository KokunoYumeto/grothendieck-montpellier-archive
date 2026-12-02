# How the run worked: Q121_06_121_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_06_121_052

Page: cote 121, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P29 (none (G04 x0.89)).

## The log

```
2026-12-02 09:30:42 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=41
2026-12-02 09:32:07 UTC  CROP  P01 P01_c01.jpg scan_box=185,66,368,135 size=700x264
2026-12-02 09:32:07 UTC  CROP  P05 P05_c01.jpg scan_box=236,262,707,351 size=700x132
2026-12-02 09:32:07 UTC  CROP  P05 P05_c02.jpg scan_box=660,290,1057,354 size=700x113
2026-12-02 09:32:07 UTC  CROP  P06 P06_c01.jpg scan_box=323,495,390,566 size=661x700
2026-12-02 09:32:08 UTC  CROP  P08 P08_c01.jpg scan_box=209,566,374,652 size=700x365
2026-12-02 09:32:08 UTC  CROP  P10 P10_c01.jpg scan_box=991,567,1169,655 size=700x346
2026-12-02 09:32:08 UTC  CROP  P11 P11_c01.jpg scan_box=1295,566,1450,647 size=700x366
2026-12-02 09:32:08 UTC  CROP  P12 P12_c01.jpg scan_box=390,645,456,716 size=651x700
2026-12-02 09:32:08 UTC  CROP  P14 P14_c01.jpg scan_box=207,729,497,818 size=700x215
2026-12-02 09:32:08 UTC  CROP  P15 P15_c01.jpg scan_box=639,702,879,798 size=700x280
2026-12-02 09:32:09 UTC  CROP  P16 P16_c01.jpg scan_box=884,725,1129,804 size=700x226
2026-12-02 09:32:09 UTC  CROP  P17 P17_c01.jpg scan_box=1306,713,1507,807 size=700x327
2026-12-02 09:32:09 UTC  CROP  P20 P20_c01.jpg scan_box=1009,886,1188,963 size=700x301
2026-12-02 09:32:09 UTC  CROP  P21 P21_c01.jpg scan_box=1433,867,1645,971 size=700x343
2026-12-02 09:32:09 UTC  CROP  P22 P22_c01.jpg scan_box=248,940,766,1003 size=700x85
2026-12-02 09:32:09 UTC  CROP  P22 P22_c02.jpg scan_box=697,1172,1252,1274 size=700x129
2026-12-02 09:32:09 UTC  CROP  P24 P24_c01.jpg scan_box=1536,1394,1626,1463 size=700x537
2026-12-02 09:32:10 UTC  CROP  P25 P25_c01.jpg scan_box=445,1483,770,1585 size=700x220
2026-12-02 09:32:10 UTC  CROP  P26 P26_c01.jpg scan_box=1413,1474,1504,1547 size=700x562
2026-12-02 09:32:10 UTC  CROP  P30 P30_c01.jpg scan_box=236,1711,337,1789 size=700x541
2026-12-02 09:32:10 UTC  CROP  P32 P32_c01.jpg scan_box=759,1789,868,1865 size=700x488
2026-12-02 09:32:10 UTC  CROP  P33 P33_c01.jpg scan_box=904,1782,1317,1876 size=700x159
2026-12-02 09:32:10 UTC  CROP  P36 P36_c01.jpg scan_box=233,1957,768,2079 size=700x160
2026-12-02 09:32:10 UTC  CROP  P38 P38_c01.jpg scan_box=397,2045,1076,2147 size=700x105
2026-12-02 09:32:11 UTC  CROP  P42 P42_c01.jpg scan_box=18,1630,194,2056 size=289x700
2026-12-02 09:32:49 UTC  CROP  P42 P42_c02.jpg scan_box=0,1700,236,2072 size=444x700 on=page.jpg
2026-12-02 09:33:30 UTC  READINGS  places=23 letters=46 seen_sha256=ac77c96fded8f6b132a1f43c211e2cbe7f2c6341107034a7aa0ee18e082877c3
2026-12-02 09:37:04 UTC  APPLY  places=23 changed=12 page_sha256=6c6b9553deb22b0614e53e1c6dd4b379f88a92dd65ce157966592fb52ec20506 answers_sha256=3df2842e9edae64f659a9795caff440372ad115f6e860dfbf62ecef2a4157c1d unknown_commands=0
2026-12-02 09:37:05 UTC  DONE  all conditions hold
2026-12-02 09:38:16 UTC  APPLY  places=23 changed=12 page_sha256=6c6b9553deb22b0614e53e1c6dd4b379f88a92dd65ce157966592fb52ec20506 answers_sha256=3df2842e9edae64f659a9795caff440372ad115f6e860dfbf62ecef2a4157c1d unknown_commands=0
2026-12-02 09:38:16 UTC  DONE  all conditions hold
2026-12-02 09:39:24 UTC  DONE  all conditions hold
```
