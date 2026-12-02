# How the run worked: Q67_03_67_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_03_67_018

Page: cote 67, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:19 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=34
2026-12-02 12:48:20 UTC  CROP  P01 P01_c01.jpg scan_box=306,488,541,552 size=700x191
2026-12-02 12:48:21 UTC  CROP  P11 P11_c01.jpg scan_box=970,1052,1196,1134 size=700x254
2026-12-02 12:48:21 UTC  CROP  P14 P14_c01.jpg scan_box=1565,1372,1675,1417 size=700x286
2026-12-02 12:48:22 UTC  CROP  P14 P14_c02.jpg scan_box=234,1418,326,1469 size=700x388
2026-12-02 12:48:22 UTC  CROP  P15 P15_c01.jpg scan_box=1556,1420,1650,1471 size=700x380
2026-12-02 12:48:23 UTC  CROP  P17 P17_c01.jpg scan_box=525,1530,658,1576 size=700x242
2026-12-02 12:48:23 UTC  CROP  P25 P25_c01.jpg scan_box=1143,1808,1212,1854 size=700x467
2026-12-02 12:48:24 UTC  CROP  P28 P28_c01.jpg scan_box=719,1845,950,1912 size=700x203
2026-12-02 12:48:24 UTC  CROP  P32 P32_c01.jpg scan_box=1011,2091,1175,2157 size=700x282
2026-12-02 12:48:25 UTC  CROP  P33 P33_c01.jpg scan_box=356,2137,451,2205 size=700x501
2026-12-02 12:48:26 UTC  CROP  P34 P34_c01.jpg scan_box=1352,2157,1470,2207 size=700x297
2026-12-02 12:48:26 UTC  CROP  P36 P36_c01.jpg scan_box=28,2241,144,2346 size=700x634 on=page.jpg
2026-12-02 12:48:27 UTC  CROP  P36 P36_c02.jpg scan_box=60,1048,144,1129 size=700x675 on=page.jpg
2026-12-02 12:49:29 UTC  READINGS  places=11 letters=20 seen_sha256=9729b7e9a66b45536e0615f0017c06a1bbb7e73efbbdcf315363f061dd296ee1
2026-12-02 12:51:53 UTC  APPLY  places=11 changed=5 page_sha256=e1af916562907af04b8e547f5b7e15ad2eb0b3729da7d54352968c0c0eba657b answers_sha256=42c9fe5bc02023dcdc761eb08ab6fab3e6784d38187ef56724b116f11db9356c unknown_commands=0
2026-12-02 12:51:53 UTC  DONE  all conditions hold
2026-12-02 13:17:40 UTC  DONE  all conditions hold
```
