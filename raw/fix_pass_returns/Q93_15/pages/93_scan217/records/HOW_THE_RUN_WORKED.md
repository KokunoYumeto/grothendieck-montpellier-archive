# How the run worked: Q93_15_93_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_15_93_217

Page: cote 93, scan 217. Written by tools/done.py from out/progress.log, 2026-12-02 19:30:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:24:13 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=14
2026-12-02 19:24:53 UTC  CROP  P01 P01_c01.jpg scan_box=202,29,441,264 size=700x688
2026-12-02 19:24:54 UTC  CROP  P02 P02_c01.jpg scan_box=716,30,1000,136 size=700x261
2026-12-02 19:24:54 UTC  CROP  P02 P02_c02.jpg scan_box=997,23,1413,132 size=700x183
2026-12-02 19:24:54 UTC  CROP  P03 P03_c01.jpg scan_box=608,161,867,254 size=700x251
2026-12-02 19:24:55 UTC  CROP  P03 P03_c02.jpg scan_box=859,134,1429,232 size=700x120
2026-12-02 19:24:55 UTC  CROP  P03 P03_c03.jpg scan_box=603,245,1116,444 size=700x272
2026-12-02 19:24:55 UTC  CROP  P04 P04_c01.jpg scan_box=1186,476,1718,583 size=700x141
2026-12-02 19:24:56 UTC  CROP  P05 P05_c01.jpg scan_box=1271,585,1746,716 size=700x193
2026-12-02 19:24:56 UTC  CROP  P05 P05_c02.jpg scan_box=1724,579,2053,694 size=700x245
2026-12-02 19:24:56 UTC  CROP  P07 P07_c01.jpg scan_box=359,820,811,968 size=700x229
2026-12-02 19:24:57 UTC  CROP  P07 P07_c02.jpg scan_box=920,811,1520,953 size=700x166
2026-12-02 19:24:57 UTC  CROP  P08 P08_c01.jpg scan_box=673,1020,1138,1124 size=700x157
2026-12-02 19:24:57 UTC  CROP  P12 P12_c01.jpg scan_box=742,1202,793,1255 size=674x700
2026-12-02 19:24:58 UTC  CROP  P13 P13_c01.jpg scan_box=839,1187,1057,1250 size=700x202
2026-12-02 19:24:58 UTC  CROP  P14 P14_c01.jpg scan_box=860,1246,981,1294 size=700x278
2026-12-02 19:24:58 UTC  CROP  P16 P16_c01.jpg scan_box=1846,692,2132,811 size=700x291
2026-12-02 19:24:58 UTC  CROP  P17 P17_c01.jpg scan_box=19,1586,114,1678 size=700x678
2026-12-02 19:25:21 UTC  CROP  P06 P06_c01.jpg scan_box=807,761,1135,839 size=700x166
2026-12-02 19:25:21 UTC  CROP  P07 P07_c03.jpg scan_box=497,907,877,1056 size=700x274
2026-12-02 19:25:22 UTC  CROP  P07 P07_c04.jpg scan_box=1255,793,1884,1011 size=700x243
2026-12-02 19:26:18 UTC  READINGS  places=13 letters=26 seen_sha256=730173ef67f954a1d0f09d40e6b064038e5f08649b5f35e16cd18dbb16e9b829
2026-12-02 19:27:24 UTC  CROP  P14 P14_c02.jpg scan_box=277,880,358,957 size=700x665
2026-12-02 19:30:34 UTC  APPLY  places=13 changed=4 page_sha256=4b4f60e37ffc5820ad4bbdfed17523173daf5449b63907921a2d9df88f91ee77 answers_sha256=f71215a729f531d75887acc68057cd8ef5531c05bac96e2dc3b942f3a4a2361b unknown_commands=0
2026-12-02 19:30:35 UTC  DONE  all conditions hold
```
