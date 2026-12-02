# How the run worked: Q58_05_58_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_05_58_050

Page: cote 58, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:45 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=42
2026-12-02 11:41:24 UTC  CROP  P01 P01_c01.jpg scan_box=283,57,810,153 size=700x128 on=page.jpg
2026-12-02 11:41:24 UTC  CROP  P02 P02_c01.jpg scan_box=323,160,429,245 size=700x561
2026-12-02 11:41:24 UTC  CROP  P03 P03_c01.jpg scan_box=456,173,594,227 size=700x274
2026-12-02 11:41:24 UTC  CROP  P04 P04_c01.jpg scan_box=692,247,779,332 size=700x684
2026-12-02 11:41:24 UTC  CROP  P05 P05_c01.jpg scan_box=486,353,577,420 size=700x515
2026-12-02 11:41:25 UTC  CROP  P06 P06_c01.jpg scan_box=985,357,1070,427 size=700x576
2026-12-02 11:41:25 UTC  CROP  P08 P08_c01.jpg scan_box=1480,391,1553,465 size=691x700
2026-12-02 11:41:25 UTC  CROP  P09 P09_c01.jpg scan_box=573,430,653,499 size=700x604
2026-12-02 11:41:25 UTC  CROP  P16 P16_c01.jpg scan_box=1172,592,1458,696 size=700x255
2026-12-02 11:41:26 UTC  CROP  P17 P17_c01.jpg scan_box=329,676,428,749 size=700x516
2026-12-02 11:41:26 UTC  CROP  P19 P19_c01.jpg scan_box=656,774,1660,848 size=700x52
2026-12-02 11:41:26 UTC  CROP  P20 P20_c01.jpg scan_box=1364,1304,1475,1379 size=700x473
2026-12-02 11:41:26 UTC  CROP  P21 P21_c01.jpg scan_box=923,1394,1106,1479 size=700x325
2026-12-02 11:41:26 UTC  CROP  P24 P24_c01.jpg scan_box=1468,1479,1590,1555 size=700x436
2026-12-02 11:41:27 UTC  CROP  P28 P28_c01.jpg scan_box=512,1652,1115,1739 size=700x101
2026-12-02 11:41:27 UTC  CROP  P32 P32_c01.jpg scan_box=1220,1799,1463,1866 size=700x193
2026-12-02 11:41:27 UTC  CROP  P35 P35_c01.jpg scan_box=609,1943,993,2011 size=700x124
2026-12-02 11:41:27 UTC  CROP  P39 P39_c01.jpg scan_box=945,2009,1195,2081 size=700x202
2026-12-02 11:41:28 UTC  CROP  P40 P40_c01.jpg scan_box=456,2066,751,2125 size=700x140
2026-12-02 11:41:28 UTC  CROP  P43 P43_c01.jpg scan_box=39,1271,558,1626 size=700x479
2026-12-02 11:41:28 UTC  CROP  P44 P44_c01.jpg scan_box=33,1094,406,1252 size=700x297
2026-12-02 11:43:05 UTC  CROP  P19 P19_c02.jpg scan_box=860,1301,1220,1394 size=700x181
2026-12-02 11:43:06 UTC  CROP  P44 P44_c02.jpg scan_box=69,1012,545,1219 size=700x304 on=page.jpg
2026-12-02 11:43:06 UTC  CROP  P34 P34_c01.jpg scan_box=441,1960,537,2070 size=611x700 on=G05
2026-12-02 11:44:01 UTC  READINGS  places=25 letters=46 seen_sha256=5a565e93e3599e3615bb8ca242c9c3a905677293d6a31bfccbf05e2663207d08
2026-12-02 11:46:49 UTC  CROP  P43 P43_c02.jpg scan_box=249,1061,318,1123 size=700x629 on=page.jpg
2026-12-02 11:46:49 UTC  CROP  P44 P44_c03.jpg scan_box=33,1403,505,1647 size=700x362
2026-12-02 11:46:49 UTC  CROP  X01 X01_c01.jpg scan_box=1240,1479,1422,1545 size=700x254 on=G04
2026-12-02 11:50:05 UTC  APPLY  places=25 changed=15 page_sha256=a57fe6f08d82fee8c95866c2c34b90490a46551a6169ae5dac84fdace6002d92 answers_sha256=0521e1b93dcab99438cddf41bf8df1b036d5987edb3dba09b63e53130621542d unknown_commands=0
2026-12-02 11:50:05 UTC  DONE  all conditions hold
2026-12-02 12:02:43 UTC  DONE  all conditions hold
```
