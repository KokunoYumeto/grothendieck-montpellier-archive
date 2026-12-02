# How the run worked: Q64_06_64_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_06_64_156

Page: cote 64, scan 156. Written by tools/done.py from out/progress.log, 2026-12-02 09:29:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:57 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=32
2026-12-02 09:09:58 UTC  CROP  P01 P01_c01.jpg scan_box=484,58,777,155 size=700x232
2026-12-02 09:09:58 UTC  CROP  P04 P04_c01.jpg scan_box=632,138,1017,210 size=700x131
2026-12-02 09:09:58 UTC  CROP  P05 P05_c01.jpg scan_box=1028,167,1465,235 size=700x109
2026-12-02 09:09:59 UTC  CROP  P06 P06_c01.jpg scan_box=723,211,845,317 size=700x608
2026-12-02 09:09:59 UTC  CROP  P07 P07_c01.jpg scan_box=862,214,1229,324 size=700x210
2026-12-02 09:09:59 UTC  CROP  P08 P08_c01.jpg scan_box=910,310,1127,399 size=700x287
2026-12-02 09:09:59 UTC  CROP  P09 P09_c01.jpg scan_box=1219,388,1342,485 size=700x552
2026-12-02 09:09:59 UTC  CROP  P10 P10_c01.jpg scan_box=325,442,594,537 size=700x247
2026-12-02 09:09:59 UTC  CROP  P11 P11_c01.jpg scan_box=476,489,580,541 size=700x350
2026-12-02 09:10:00 UTC  CROP  P16 P16_c01.jpg scan_box=380,841,507,931 size=700x496
2026-12-02 09:10:00 UTC  CROP  P17 P17_c01.jpg scan_box=1109,815,1309,890 size=700x262
2026-12-02 09:10:00 UTC  CROP  P19 P19_c01.jpg scan_box=220,923,347,1002 size=700x435
2026-12-02 09:10:00 UTC  CROP  P20 P20_c01.jpg scan_box=767,867,904,980 size=700x577
2026-12-02 09:10:00 UTC  CROP  P21 P21_c01.jpg scan_box=1000,907,1156,1056 size=700x669
2026-12-02 09:10:00 UTC  CROP  P23 P23_c01.jpg scan_box=220,1126,485,1230 size=700x275
2026-12-02 09:10:00 UTC  CROP  P24 P24_c01.jpg scan_box=520,1279,705,1374 size=700x359
2026-12-02 09:10:01 UTC  CROP  P25 P25_c01.jpg scan_box=1519,1358,1614,1432 size=700x545
2026-12-02 09:10:01 UTC  CROP  P27 P27_c01.jpg scan_box=373,1532,629,1633 size=700x276
2026-12-02 09:10:01 UTC  CROP  P29 P29_c01.jpg scan_box=241,1764,433,1828 size=700x233
2026-12-02 09:10:01 UTC  CROP  P32 P32_c01.jpg scan_box=1212,1798,1662,1942 size=700x224
2026-12-02 09:10:01 UTC  CROP  P33 P33_c01.jpg scan_box=16,1760,236,1957 size=700x627 on=G05
2026-12-02 09:11:02 UTC  CROP  P05 P05_c02.jpg scan_box=123,163,534,295 size=700x225 on=page.jpg
2026-12-02 09:11:02 UTC  CROP  P07 P07_c02.jpg scan_box=1274,232,1571,314 size=700x193
2026-12-02 09:11:03 UTC  CROP  P27 P27_c02.jpg scan_box=804,1517,1094,1609 size=700x222
2026-12-02 09:11:39 UTC  READINGS  places=21 letters=41 seen_sha256=06b0cdc989f709c1911a3ec17962bdd9b07db3a3777d60d3d1405ee4f52c91aa
2026-12-02 09:13:45 UTC  CROP  P27 P27_c03.jpg scan_box=708,1528,796,1609 size=700x644
2026-12-02 09:15:43 UTC  APPLY  places=21 changed=16 page_sha256=545eca4dfaecbe91b4fbe845639f799ae1c13b5998991db7dda2e98d36659e5c answers_sha256=b6b358d66d9e2b9bd6352b8a0b587f9c77bfaf98774b5df161f79128cd379150 unknown_commands=0
2026-12-02 09:15:44 UTC  DONE  all conditions hold
2026-12-02 09:29:19 UTC  APPLY  places=21 changed=16 page_sha256=31206e103cff22c9d0edb5a140ea33b4f7c26ddd60edc69f5ed6408c350e3441 answers_sha256=9b92271a631cbc276e9b91df45ab56e62638012bc4c9cb0df72f2a9d86b835c1 unknown_commands=0
2026-12-02 09:29:20 UTC  DONE  all conditions hold
2026-12-02 09:29:43 UTC  DONE  all conditions hold
```
