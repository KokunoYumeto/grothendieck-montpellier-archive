# How the run worked: Q116_01_116_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_01_116_005

Page: cote 116, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:31:46 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-02 12:33:02 UTC  CROP  P01 P01_c01.jpg scan_box=1409,45,1651,168 size=700x356
2026-12-02 12:33:02 UTC  CROP  P02 P02_c01.jpg scan_box=639,242,1073,384 size=700x229
2026-12-02 12:33:02 UTC  CROP  P03 P03_c01.jpg scan_box=1253,251,1423,392 size=700x581
2026-12-02 12:33:02 UTC  CROP  P06 P06_c01.jpg scan_box=246,844,603,933 size=700x175
2026-12-02 12:33:02 UTC  CROP  P07 P07_c01.jpg scan_box=828,819,1008,925 size=700x412
2026-12-02 12:33:03 UTC  CROP  P08 P08_c01.jpg scan_box=1445,808,1650,884 size=700x260
2026-12-02 12:33:03 UTC  CROP  P09 P09_c01.jpg scan_box=365,957,629,1045 size=700x233
2026-12-02 12:33:03 UTC  CROP  P13 P13_c01.jpg scan_box=244,1348,396,1462 size=700x525
2026-12-02 12:33:03 UTC  CROP  P15 P15_c01.jpg scan_box=15,1580,418,1784 size=700x354 on=page.jpg
2026-12-02 12:33:04 UTC  CROP  P15 P15_c02.jpg scan_box=933,1601,1599,1760 size=700x167
2026-12-02 12:33:04 UTC  CROP  P16 P16_c01.jpg scan_box=273,1929,649,2052 size=700x229 on=G05
2026-12-02 12:33:04 UTC  CROP  P16 P16_c02.jpg scan_box=651,1886,1017,2014 size=700x245 on=G05
2026-12-02 12:33:04 UTC  CROP  P17 P17_c01.jpg scan_box=357,2058,499,2150 size=700x454 on=G05
2026-12-02 12:33:04 UTC  CROP  P18 P18_c01.jpg scan_box=787,2043,1052,2163 size=700x317 on=G05
2026-12-02 12:33:05 UTC  CROP  P18 P18_c02.jpg scan_box=981,2072,1269,2235 size=700x396 on=G05
2026-12-02 12:33:05 UTC  CROP  P19 P19_c01.jpg scan_box=538,2257,676,2330 size=700x370
2026-12-02 12:33:05 UTC  CROP  P20 P20_c01.jpg scan_box=790,2269,872,2320 size=700x435
2026-12-02 12:33:05 UTC  CROP  P21 P21_c01.jpg scan_box=871,2226,1401,2329 size=700x136
2026-12-02 12:33:05 UTC  CROP  P22 P22_c01.jpg scan_box=1510,2199,1670,2299 size=700x438
2026-12-02 12:33:06 UTC  CROP  P23 P23_c01.jpg scan_box=1461,2297,1657,2341 size=700x157
2026-12-02 12:33:06 UTC  CROP  P25 P25_c01.jpg scan_box=31,1317,139,1513 size=386x700 on=page.jpg
2026-12-02 12:33:06 UTC  CROP  X01 X01_c01.jpg scan_box=583,190,679,243 size=700x386 on=G01
2026-12-02 12:34:11 UTC  CROP  P15 P15_c03.jpg scan_box=716,1613,1060,1719 size=700x216
2026-12-02 12:34:11 UTC  CROP  P16 P16_c03.jpg scan_box=1319,1885,1439,1958 size=700x426 on=G05
2026-12-02 12:34:55 UTC  READINGS  places=19 letters=35 seen_sha256=3edd02f48b0456c03d39623f488fc255ad4789b7387997de0fbd3e6243d08aba
2026-12-02 12:35:42 UTC  CROP  P16 P16_c04.jpg scan_box=1348,1940,1456,2032 size=700x596 on=G05
2026-12-02 12:37:36 UTC  APPLY  places=19 changed=7 page_sha256=77473a2a22bd6f757998f749c62262cb6d6a03a5912277eb2e4fa1f5f581460d answers_sha256=2b4028182eae16007c2dc43a09afafc46d51a22a8fe0a2f3ebfd4afb032728e4 unknown_commands=0
2026-12-02 12:37:36 UTC  DONE  all conditions hold
2026-12-02 12:55:19 UTC  APPLY  places=19 changed=7 page_sha256=77473a2a22bd6f757998f749c62262cb6d6a03a5912277eb2e4fa1f5f581460d answers_sha256=55b458b73906adbc7aa6aa22e258ca70654994a6d986e7f2ed0fb8e0133be354 unknown_commands=0
2026-12-02 12:55:19 UTC  DONE  all conditions hold
2026-12-02 13:01:44 UTC  DONE  all conditions hold
```
