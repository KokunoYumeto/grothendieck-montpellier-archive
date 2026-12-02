# How the run worked: Q58_02_58_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_02_58_040

Page: cote 58, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:28 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=16
2026-12-02 12:32:52 UTC  CROP  P01 P01_c01.jpg scan_box=297,168,849,270 size=700x129
2026-12-02 12:32:52 UTC  CROP  P03 P03_c01.jpg scan_box=584,272,806,357 size=700x268
2026-12-02 12:32:53 UTC  CROP  P04 P04_c01.jpg scan_box=1326,289,1533,372 size=700x281
2026-12-02 12:32:53 UTC  CROP  P05 P05_c01.jpg scan_box=367,463,463,537 size=700x540
2026-12-02 12:32:53 UTC  CROP  P05 P05_c02.jpg scan_box=539,459,682,589 size=700x636
2026-12-02 12:32:53 UTC  CROP  P05 P05_c03.jpg scan_box=790,461,1137,554 size=700x188
2026-12-02 12:32:53 UTC  CROP  P06 P06_c01.jpg scan_box=318,799,415,882 size=700x599
2026-12-02 12:32:54 UTC  CROP  P07 P07_c01.jpg scan_box=1387,1005,1666,1094 size=700x223
2026-12-02 12:32:54 UTC  CROP  P08 P08_c01.jpg scan_box=1244,1079,1430,1166 size=700x327
2026-12-02 12:32:54 UTC  CROP  P08 P08_c02.jpg scan_box=1426,1063,1669,1177 size=700x328
2026-12-02 12:32:54 UTC  CROP  P10 P10_c01.jpg scan_box=1198,1469,1413,1546 size=700x251
2026-12-02 12:32:54 UTC  CROP  P11 P11_c01.jpg scan_box=1007,1532,1537,1615 size=700x110
2026-12-02 12:32:54 UTC  CROP  P12 P12_c01.jpg scan_box=1246,1583,1634,1678 size=700x171
2026-12-02 12:32:55 UTC  CROP  P13 P13_c01.jpg scan_box=871,1653,1185,1746 size=700x207
2026-12-02 12:32:55 UTC  CROP  P16 P16_c01.jpg scan_box=724,1851,863,1986 size=700x680
2026-12-02 12:32:55 UTC  CROP  P16 P16_c02.jpg scan_box=1074,1842,1176,1918 size=700x522
2026-12-02 12:32:55 UTC  CROP  P17 P17_c01.jpg scan_box=49,1174,306,1583 size=440x700 on=page.jpg
2026-12-02 12:32:56 UTC  CROP  P18 P18_c01.jpg scan_box=64,1664,409,1964 size=700x609
2026-12-02 12:35:04 UTC  CROP  P17 P17_c02.jpg scan_box=61,1174,390,1583 size=563x700 on=page.jpg
2026-12-02 12:36:13 UTC  READINGS  places=14 letters=27 seen_sha256=025faa6639183b139a18ee1c650266873933197dc3fdaf468f69d30abc0f3760
2026-12-02 12:38:57 UTC  CROP  P18 P18_c02.jpg scan_box=401,1670,606,1795 size=700x427 on=G05
2026-12-02 12:40:21 UTC  APPLY  places=14 changed=11 page_sha256=b3379b5e9dd28468edb71375a50a8276d10c2afa43dd32c550d5e8895404a517 answers_sha256=5dc6b717125d3a394cc88b383e04df5fee5167a3381991ae2d298de821ae2a01 unknown_commands=0
2026-12-02 12:40:21 UTC  DONE  all conditions hold
2026-12-02 12:52:16 UTC  DONE  all conditions hold
```
