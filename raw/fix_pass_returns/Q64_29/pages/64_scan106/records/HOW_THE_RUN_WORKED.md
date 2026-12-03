# How the run worked: Q64_29_64_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_29_64_106

Page: cote 64, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:32 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=20
2026-12-03 18:10:21 UTC  CROP  P03 P03_c01.jpg scan_box=1117,233,1367,327 size=700x263
2026-12-03 18:10:22 UTC  CROP  P08 P08_c01.jpg scan_box=1064,554,1400,666 size=700x233
2026-12-03 18:10:22 UTC  CROP  P10 P10_c01.jpg scan_box=487,861,1180,1013 size=700x154
2026-12-03 18:10:23 UTC  CROP  P11 P11_c01.jpg scan_box=382,993,684,1084 size=700x211
2026-12-03 18:10:23 UTC  CROP  P12 P12_c01.jpg scan_box=489,1081,803,1170 size=700x198
2026-12-03 18:10:24 UTC  CROP  P13 P13_c01.jpg scan_box=265,1203,384,1287 size=700x494
2026-12-03 18:10:24 UTC  CROP  P14 P14_c01.jpg scan_box=554,1205,853,1322 size=700x274
2026-12-03 18:10:24 UTC  CROP  P14 P14_c02.jpg scan_box=1107,1148,1623,1252 size=700x141
2026-12-03 18:10:25 UTC  CROP  P15 P15_c01.jpg scan_box=260,1701,361,1806 size=673x700
2026-12-03 18:10:25 UTC  CROP  P16 P16_c01.jpg scan_box=868,1727,1393,1865 size=700x184
2026-12-03 18:10:26 UTC  CROP  P18 P18_c01.jpg scan_box=272,2119,1030,2206 size=700x80
2026-12-03 18:10:26 UTC  CROP  P20 P20_c01.jpg scan_box=793,2210,951,2294 size=700x372
2026-12-03 18:10:27 UTC  CROP  P20 P20_c02.jpg scan_box=952,2211,1165,2300 size=700x292
2026-12-03 18:10:27 UTC  CROP  P22 P22_c01.jpg scan_box=1248,2189,1661,2350 size=700x273 on=G04
2026-12-03 18:11:31 UTC  CROP  P10 P10_c02.jpg scan_box=968,827,1354,908 size=700x147
2026-12-03 18:11:32 UTC  CROP  P18 P18_c02.jpg scan_box=380,2149,530,2207 size=700x271
2026-12-03 18:11:32 UTC  CROP  P22 P22_c02.jpg scan_box=1249,2264,1662,2350 size=700x146 on=G04
2026-12-03 18:12:51 UTC  READINGS  places=13 letters=25 seen_sha256=085f312e191bb47dcb5fa83ad1875cf286f1434292e08f509cfe73c2ff9ce6ca
2026-12-03 18:18:47 UTC  APPLY  places=13 changed=8 page_sha256=4e30e58ebd57011111c9ade4f412ab1b78eb865b7fc745a603f09bcb82f52fae answers_sha256=c385b2629a257ed09943b3744f47744a33c6dce80ef02f1948e6a47137f80548 unknown_commands=0
2026-12-03 18:18:48 UTC  DONE  all conditions hold
2026-12-03 18:24:57 UTC  DONE  all conditions hold
```
