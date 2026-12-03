# How the run worked: Q157x5_08_157-5_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_08_157-5_041

Page: cote 157-5, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:35 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=32
2026-12-03 18:21:38 UTC  CROP  P03 P03_c01.jpg scan_box=819,163,937,255 size=700x546
2026-12-03 18:21:38 UTC  CROP  P04 P04_c01.jpg scan_box=1014,164,1120,246 size=700x542
2026-12-03 18:21:38 UTC  CROP  P09 P09_c01.jpg scan_box=1288,792,1415,901 size=700x601
2026-12-03 18:21:38 UTC  CROP  P11 P11_c01.jpg scan_box=581,943,987,1047 size=700x179
2026-12-03 18:21:39 UTC  CROP  P12 P12_c01.jpg scan_box=531,1009,949,1113 size=700x174
2026-12-03 18:21:39 UTC  CROP  P13 P13_c01.jpg scan_box=283,1088,553,1174 size=700x223
2026-12-03 18:21:39 UTC  CROP  P16 P16_c01.jpg scan_box=675,1361,948,1444 size=700x213
2026-12-03 18:21:39 UTC  CROP  P18 P18_c01.jpg scan_box=1067,1344,1173,1411 size=700x442
2026-12-03 18:21:39 UTC  CROP  P22 P22_c01.jpg scan_box=1144,1492,1488,1571 size=700x161
2026-12-03 18:21:39 UTC  CROP  P28 P28_c01.jpg scan_box=806,1906,1007,2038 size=700x460
2026-12-03 18:21:39 UTC  CROP  P28 P28_c02.jpg scan_box=1160,1898,1398,2028 size=700x382
2026-12-03 18:21:40 UTC  CROP  P31 P31_c01.jpg scan_box=939,2095,1085,2159 size=700x307
2026-12-03 18:21:40 UTC  CROP  P32 P32_c01.jpg scan_box=546,2260,782,2345 size=700x252
2026-12-03 18:22:48 UTC  CROP  P31 P31_c02.jpg scan_box=1244,2078,1382,2159 size=700x411
2026-12-03 18:22:48 UTC  CROP  P32 P32_c02.jpg scan_box=887,2249,979,2337 size=700x670
2026-12-03 18:23:23 UTC  READINGS  places=12 letters=12 seen_sha256=e27c6b0dc7b7fc3274ad8cd025d0f31deddcc89983b9432de1a717c6e4c5bd72
2026-12-03 18:25:20 UTC  APPLY  places=12 changed=9 page_sha256=be6240b9b684c8e3d7c026c0f3df504b811d512aed7df55cafbcc294d46ce165 answers_sha256=b7e5267f6ed90904dd7c5b38825b89bd0a72b00e3118dc0e40a82b045eb94ae3 unknown_commands=0
2026-12-03 18:25:20 UTC  DONE  all conditions hold
```
