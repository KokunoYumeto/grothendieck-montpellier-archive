# How the run worked: Q157x4_13_157-4_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_13_157-4_065

Page: cote 157-4, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:45 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-03 15:51:09 UTC  CROP  P01 P01_c01.jpg scan_box=1217,69,1366,177 size=700x507
2026-12-03 15:51:09 UTC  CROP  P01 P01_c02.jpg scan_box=1264,15,1632,164 size=700x283 on=page.jpg
2026-12-03 15:51:10 UTC  CROP  P02 P02_c01.jpg scan_box=688,388,894,490 size=700x347
2026-12-03 15:51:11 UTC  CROP  P03 P03_c01.jpg scan_box=1474,469,1657,565 size=700x367
2026-12-03 15:51:11 UTC  CROP  P04 P04_c01.jpg scan_box=1107,634,1375,762 size=700x334
2026-12-03 15:51:12 UTC  CROP  P06 P06_c01.jpg scan_box=1175,1114,1341,1181 size=700x283
2026-12-03 15:51:12 UTC  CROP  P07 P07_c01.jpg scan_box=1268,1514,1376,1596 size=700x531
2026-12-03 15:51:12 UTC  CROP  P08 P08_c01.jpg scan_box=442,1766,780,1854 size=700x182
2026-12-03 15:51:13 UTC  CROP  P09 P09_c01.jpg scan_box=814,1728,997,1826 size=700x375
2026-12-03 15:51:13 UTC  CROP  P10 P10_c01.jpg scan_box=1304,1670,1654,1755 size=700x170
2026-12-03 15:51:13 UTC  CROP  P10 P10_c02.jpg scan_box=219,1872,503,1966 size=700x232
2026-12-03 15:51:14 UTC  CROP  P11 P11_c01.jpg scan_box=603,1828,888,1911 size=700x204
2026-12-03 15:51:14 UTC  CROP  P12 P12_c01.jpg scan_box=1077,1798,1183,1886 size=700x581
2026-12-03 15:51:14 UTC  CROP  P15 P15_c01.jpg scan_box=207,2216,295,2296 size=700x636
2026-12-03 15:53:29 UTC  READINGS  places=12 letters=12 seen_sha256=43aba3e33c3e254abd1eed784bfb64bcf03ea04759b9ff535cca9e99364ea7d8
2026-12-03 15:55:33 UTC  CROP  P03 P03_c02.jpg scan_box=1396,561,1640,662 size=700x290
2026-12-03 15:57:16 UTC  APPLY  places=12 changed=11 page_sha256=39961ddbc928b4bca811f75dd9cfea00d6e62de1cef4ea14cbbab6f7bbe52c83 answers_sha256=525cf69b99595f863e1400073308e1d8001d697fa800c7b614dbe5704b849238 unknown_commands=0
2026-12-03 15:57:16 UTC  DONE  all conditions hold
2026-12-03 16:08:22 UTC  APPLY  places=12 changed=11 page_sha256=d54f7e4810d241a7ffb46b39ba0233ff36a213bd75d28df3311383d1e6317fd2 answers_sha256=3556c97901d8c0a424f49e758e2345b10bddfba513e6701d3516f822fbd9eea3 unknown_commands=0
2026-12-03 16:08:22 UTC  DONE  all conditions hold
2026-12-03 16:12:25 UTC  DONE  all conditions hold
```
