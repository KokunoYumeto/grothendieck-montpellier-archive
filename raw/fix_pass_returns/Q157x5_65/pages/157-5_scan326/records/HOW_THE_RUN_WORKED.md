# How the run worked: Q157x5_65_157-5_326

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_65_157-5_326

Page: cote 157-5, scan 326. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 15:29:25 UTC  CROP  P02 P02_c01.jpg scan_box=1402,48,1587,138 size=700x341
2026-12-03 15:29:25 UTC  CROP  P04 P04_c01.jpg scan_box=1256,135,1510,211 size=700x209
2026-12-03 15:29:25 UTC  CROP  P05 P05_c01.jpg scan_box=434,271,568,357 size=700x449
2026-12-03 15:29:26 UTC  CROP  P06 P06_c01.jpg scan_box=1434,430,1585,517 size=700x403
2026-12-03 15:29:26 UTC  CROP  P07 P07_c01.jpg scan_box=832,514,1234,635 size=700x211
2026-12-03 15:29:26 UTC  CROP  P07 P07_c02.jpg scan_box=1242,505,1665,620 size=700x190
2026-12-03 15:29:27 UTC  CROP  P09 P09_c01.jpg scan_box=899,753,1167,853 size=700x261
2026-12-03 15:29:27 UTC  CROP  P15 P15_c01.jpg scan_box=967,1304,1398,1426 size=700x198
2026-12-03 15:29:27 UTC  CROP  P17 P17_c01.jpg scan_box=1235,1413,1563,1501 size=700x188
2026-12-03 15:29:27 UTC  CROP  P18 P18_c01.jpg scan_box=1069,1509,1381,1624 size=700x258 on=G04
2026-12-03 15:29:28 UTC  CROP  P19 P19_c01.jpg scan_box=268,1680,1358,1862 size=700x117
2026-12-03 15:30:30 UTC  READINGS  places=10 letters=10 seen_sha256=3e083256c52e31d36e84e52318a03b20cc0fe6d5755ca1e5a3a758236a31b04e
2026-12-03 15:32:00 UTC  CROP  P15 P15_c02.jpg scan_box=977,1344,1127,1415 size=700x331
2026-12-03 15:32:01 UTC  CROP  P17 P17_c02.jpg scan_box=1119,1209,1377,1278 size=700x187 on=G04
2026-12-03 15:32:01 UTC  CROP  P18 P18_c02.jpg scan_box=1220,1506,1313,1606 size=651x700 on=G04
2026-12-03 15:33:08 UTC  APPLY  places=10 changed=9 page_sha256=e19a6c2672698da254eb85b6b01d4ee1caa1687ea4a19a6a210f383a2d6ab391 answers_sha256=196a0f64d8b0ee7fd5deb08441970563039d8990156806225b9dab490155c0ba unknown_commands=0
2026-12-03 15:33:08 UTC  DONE  all conditions hold
```
