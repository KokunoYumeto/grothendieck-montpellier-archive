# How the run worked: FIXS18_34_164

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_164

Page: cote 34, scan 164. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:52 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-01 15:16:31 UTC  CROP  P01 P01_c01.jpg scan_box=195,50,328,153 size=700x542
2026-12-01 15:16:31 UTC  CROP  P01 P01_c02.jpg scan_box=326,77,978,171 size=700x101
2026-12-01 15:16:31 UTC  CROP  P01 P01_c03.jpg scan_box=959,91,1502,192 size=700x130
2026-12-01 15:16:31 UTC  CROP  P03 P03_c01.jpg scan_box=217,227,352,348 size=700x627
2026-12-01 15:16:31 UTC  CROP  P04 P04_c01.jpg scan_box=251,359,448,478 size=700x423
2026-12-01 15:16:31 UTC  CROP  P05 P05_c01.jpg scan_box=447,421,865,513 size=700x154
2026-12-01 15:16:31 UTC  CROP  P11 P11_c01.jpg scan_box=1110,650,1383,745 size=700x244
2026-12-01 15:16:31 UTC  CROP  P12 P12_c01.jpg scan_box=1218,740,1412,792 size=700x188
2026-12-01 15:16:31 UTC  CROP  P14 P14_c01.jpg scan_box=1338,819,1664,896 size=700x165
2026-12-01 15:16:31 UTC  CROP  P18 P18_c01.jpg scan_box=287,1157,782,1214 size=700x81
2026-12-01 15:16:31 UTC  CROP  P21 P21_c01.jpg scan_box=1393,1353,1640,1422 size=700x196
2026-12-01 15:16:31 UTC  CROP  P25 P25_c01.jpg scan_box=685,1671,918,1742 size=700x213
2026-12-01 15:16:32 UTC  CROP  P26 P26_c01.jpg scan_box=1058,1666,1162,1701 size=700x236
2026-12-01 15:16:32 UTC  CROP  P28 P28_c01.jpg scan_box=220,1749,394,1831 size=700x330
2026-12-01 15:16:32 UTC  CROP  P29 P29_c01.jpg scan_box=1256,1803,1394,1889 size=700x436
2026-12-01 15:17:09 UTC  READINGS  places=13 letters=24 seen_sha256=583d417f76335b4899548c5e39f49c0aa5bcc191384fbe84a6118936fbbf881e
2026-12-01 15:17:32 UTC  CROP  P14 P14_c02.jpg scan_box=231,877,429,979 size=700x361
2026-12-01 15:17:32 UTC  CROP  P18 P18_c02.jpg scan_box=287,1154,451,1208 size=700x230
2026-12-01 15:17:32 UTC  CROP  P04 P04_c02.jpg scan_box=251,380,373,441 size=700x350
2026-12-01 15:18:14 UTC  APPLY  places=13 changed=4 page_sha256=e08b89431fb0eb60fba14b2eb78e9a24abe6da99f7c7174dce073ee510298391 answers_sha256=5362d8f42c753d6aef0b687aaec25501ed2e993283c34cae875808e02ef408dc unknown_commands=0
2026-12-01 15:18:16 UTC  DONE  all conditions hold
```
