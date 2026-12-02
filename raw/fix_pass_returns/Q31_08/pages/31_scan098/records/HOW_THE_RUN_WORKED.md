# How the run worked: Q31_08_31_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_08_31_098

Page: cote 31, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 09:09:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:48 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=22
2026-12-02 09:01:24 UTC  CROP  P02 P02_c01.jpg scan_box=265,174,878,302 size=700x146
2026-12-02 09:01:24 UTC  CROP  P03 P03_c01.jpg scan_box=1089,209,1407,303 size=700x207
2026-12-02 09:01:25 UTC  CROP  P04 P04_c01.jpg scan_box=276,304,392,397 size=700x561
2026-12-02 09:01:25 UTC  CROP  P05 P05_c01.jpg scan_box=431,300,629,392 size=700x325
2026-12-02 09:01:25 UTC  CROP  P06 P06_c01.jpg scan_box=1434,500,1528,598 size=671x700
2026-12-02 09:01:25 UTC  CROP  P07 P07_c01.jpg scan_box=1525,502,1637,594 size=700x575
2026-12-02 09:01:25 UTC  CROP  P08 P08_c01.jpg scan_box=843,582,1080,713 size=700x387
2026-12-02 09:01:26 UTC  CROP  P09 P09_c01.jpg scan_box=1117,576,1575,666 size=700x138
2026-12-02 09:01:26 UTC  CROP  P09 P09_c02.jpg scan_box=264,720,366,819 size=700x679
2026-12-02 09:01:26 UTC  CROP  P10 P10_c01.jpg scan_box=699,702,805,790 size=700x581
2026-12-02 09:01:26 UTC  CROP  P11 P11_c01.jpg scan_box=249,855,586,954 size=700x206 on=G02
2026-12-02 09:01:26 UTC  CROP  P12 P12_c01.jpg scan_box=525,936,777,1034 size=700x272
2026-12-02 09:01:26 UTC  CROP  P14 P14_c01.jpg scan_box=843,990,981,1073 size=700x421
2026-12-02 09:01:27 UTC  CROP  P15 P15_c01.jpg scan_box=1025,1068,1167,1154 size=700x424
2026-12-02 09:01:27 UTC  CROP  P16 P16_c01.jpg scan_box=556,1209,912,1319 size=700x216
2026-12-02 09:01:27 UTC  CROP  P16 P16_c02.jpg scan_box=916,1188,1184,1288 size=700x261
2026-12-02 09:01:27 UTC  CROP  P17 P17_c01.jpg scan_box=297,1304,691,1413 size=700x194 on=G02
2026-12-02 09:01:27 UTC  CROP  P20 P20_c01.jpg scan_box=1459,1232,1620,1354 size=700x530
2026-12-02 09:01:27 UTC  CROP  P22 P22_c01.jpg scan_box=711,1477,925,1578 size=700x330
2026-12-02 09:03:14 UTC  READINGS  places=18 letters=35 seen_sha256=d320ec81bc3a846b7304c87a4e2616377a534aa9781b35d5d4c969415fbfed2d
2026-12-02 09:04:29 UTC  CROP  P20 P20_c02.jpg scan_box=1503,1269,1674,1378 size=700x446 on=page.jpg
2026-12-02 09:04:29 UTC  CROP  X01 X01_c01.jpg scan_box=231,1644,912,1846 size=700x208 on=page.jpg
2026-12-02 09:06:45 UTC  APPLY  places=18 changed=3 page_sha256=00c4c0d1fa27f8241fac72d9220ed394e70e5ea80e48d6cef97638ad3e7139f1 answers_sha256=f2434910878cbc9420d32ab3dda98cee3b9bae4e9159e0320f5520eac71d1a62 unknown_commands=0
2026-12-02 09:06:45 UTC  DONE  all conditions hold
2026-12-02 09:09:20 UTC  DONE  all conditions hold
```
