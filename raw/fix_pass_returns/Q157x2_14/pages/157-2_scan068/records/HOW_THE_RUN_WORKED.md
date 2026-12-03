# How the run worked: Q157x2_14_157-2_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_14_157-2_068

Page: cote 157-2, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:44 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=30
2026-12-03 15:25:32 UTC  CROP  P01 P01_c01.jpg scan_box=534,329,741,416 size=700x294
2026-12-03 15:25:32 UTC  CROP  P06 P06_c01.jpg scan_box=1028,813,1270,916 size=700x298
2026-12-03 15:25:32 UTC  CROP  P08 P08_c01.jpg scan_box=1368,969,1439,1066 size=512x700
2026-12-03 15:25:33 UTC  CROP  P09 P09_c01.jpg scan_box=831,1084,1005,1161 size=700x310
2026-12-03 15:25:33 UTC  CROP  P10 P10_c01.jpg scan_box=1301,1192,1546,1256 size=700x183
2026-12-03 15:25:33 UTC  CROP  P11 P11_c01.jpg scan_box=610,1295,690,1357 size=700x542
2026-12-03 15:25:33 UTC  CROP  P14 P14_c01.jpg scan_box=558,1371,646,1453 size=700x652
2026-12-03 15:25:34 UTC  CROP  P15 P15_c01.jpg scan_box=975,1313,1370,1429 size=700x206
2026-12-03 15:25:34 UTC  CROP  P18 P18_c01.jpg scan_box=1425,1444,1546,1515 size=700x411
2026-12-03 15:25:34 UTC  CROP  P21 P21_c01.jpg scan_box=562,1553,793,1627 size=700x224
2026-12-03 15:25:35 UTC  CROP  P23 P23_c01.jpg scan_box=569,1646,776,1726 size=700x271
2026-12-03 15:25:35 UTC  CROP  P26 P26_c01.jpg scan_box=195,2067,375,2223 size=700x607
2026-12-03 15:25:36 UTC  CROP  P28 P28_c01.jpg scan_box=697,2265,790,2339 size=700x557
2026-12-03 15:26:57 UTC  READINGS  places=13 letters=13 seen_sha256=44ceb342fcc06ce0668e36a36e7cd7a7155b49cc39e9662ad6efd32fd7d0a393
2026-12-03 15:27:59 UTC  CROP  P01 P01_c02.jpg scan_box=732,226,920,297 size=700x264
2026-12-03 15:27:59 UTC  CROP  P06 P06_c02.jpg scan_box=1057,907,1192,978 size=700x368
2026-12-03 15:29:37 UTC  APPLY  places=13 changed=11 page_sha256=79364e711b3ea6d6468096a9f22e23cc14064e7afd74ea64b779127df663ebd4 answers_sha256=6ac28c614c82a0c25e0ea1995c3b4b85a42922c7814570a5e17f1cd536c24da6 unknown_commands=0
2026-12-03 15:29:37 UTC  DONE  all conditions hold
```
