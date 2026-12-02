# How the run worked: P78_06_78_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_06_78_030

Page: cote 78, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:28 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=21
2026-12-02 07:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=1264,49,1675,179 size=700x221
2026-12-02 07:58:52 UTC  CROP  P02 P02_c01.jpg scan_box=376,165,686,288 size=700x278
2026-12-02 07:58:52 UTC  CROP  P02 P02_c02.jpg scan_box=818,164,1291,287 size=700x182
2026-12-02 07:58:53 UTC  CROP  P03 P03_c01.jpg scan_box=80,432,421,812 size=628x700 on=page.jpg
2026-12-02 07:58:53 UTC  CROP  P04 P04_c01.jpg scan_box=557,443,846,536 size=700x225
2026-12-02 07:58:53 UTC  CROP  P05 P05_c01.jpg scan_box=677,604,762,673 size=700x568
2026-12-02 07:58:54 UTC  CROP  P06 P06_c01.jpg scan_box=603,714,848,826 size=700x320
2026-12-02 07:58:54 UTC  CROP  P06 P06_c02.jpg scan_box=634,902,997,1026 size=700x239
2026-12-02 07:58:54 UTC  CROP  P06 P06_c03.jpg scan_box=1098,874,1661,1081 size=700x257
2026-12-02 07:58:55 UTC  CROP  P08 P08_c01.jpg scan_box=404,1202,589,1339 size=700x518
2026-12-02 07:58:55 UTC  CROP  P09 P09_c01.jpg scan_box=303,1301,704,1462 size=700x281
2026-12-02 07:58:55 UTC  CROP  P10 P10_c01.jpg scan_box=707,1443,854,1548 size=700x500
2026-12-02 07:58:56 UTC  CROP  P12 P12_c01.jpg scan_box=335,1580,451,1661 size=700x489
2026-12-02 07:58:56 UTC  CROP  P13 P13_c01.jpg scan_box=1004,1538,1182,1609 size=700x279
2026-12-02 07:58:56 UTC  CROP  P14 P14_c01.jpg scan_box=792,1640,1052,1722 size=700x221
2026-12-02 07:58:57 UTC  CROP  P15 P15_c01.jpg scan_box=583,1727,1069,1833 size=700x153
2026-12-02 07:58:57 UTC  CROP  P18 P18_c01.jpg scan_box=937,1905,1305,2013 size=700x205
2026-12-02 07:58:57 UTC  CROP  P18 P18_c02.jpg scan_box=975,2003,1262,2094 size=700x222
2026-12-02 07:58:58 UTC  CROP  P19 P19_c01.jpg scan_box=1234,2081,1477,2180 size=700x285
2026-12-02 07:58:58 UTC  CROP  P20 P20_c01.jpg scan_box=1443,2104,1590,2172 size=700x324
2026-12-02 07:58:59 UTC  CROP  P21 P21_c01.jpg scan_box=599,2183,904,2269 size=700x197
2026-12-02 07:58:59 UTC  CROP  P21 P21_c02.jpg scan_box=929,2176,1085,2266 size=700x404
2026-12-02 08:00:42 UTC  READINGS  places=17 letters=34 seen_sha256=d6563ce79102127057d6aa5046acbd41f3b2efa7e3b47206ce3c6aa74d41ddfe
2026-12-02 08:04:12 UTC  APPLY  places=17 changed=5 page_sha256=f24faab16fde7bfe5c6cbf8723e2360030ce21f24929dde0dae02de6fb7cb979 answers_sha256=fb6b79018645a692fb1df89e88488591fe1d8e62e6f6f63d65117c4a5bf0872e unknown_commands=0
2026-12-02 08:04:12 UTC  DONE  all conditions hold
2026-12-02 08:12:22 UTC  DONE  all conditions hold
```
