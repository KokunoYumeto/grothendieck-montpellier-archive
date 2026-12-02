# How the run worked: Q19_10_19_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_10_19_057

Page: cote 19, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:14:55 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-02 13:16:39 UTC  CROP  P01 P01_c01.jpg scan_box=764,132,831,188 size=700x585
2026-12-02 13:16:39 UTC  CROP  P03 P03_c01.jpg scan_box=278,348,478,434 size=700x301
2026-12-02 13:16:39 UTC  CROP  P03 P03_c02.jpg scan_box=556,309,995,444 size=700x215
2026-12-02 13:16:39 UTC  CROP  P07 P07_c01.jpg scan_box=618,633,710,736 size=625x700
2026-12-02 13:16:39 UTC  CROP  P11 P11_c01.jpg scan_box=345,1247,634,1330 size=700x201
2026-12-02 13:16:39 UTC  CROP  P11 P11_c02.jpg scan_box=347,1325,643,1405 size=700x189
2026-12-02 13:16:40 UTC  CROP  P12 P12_c01.jpg scan_box=351,1435,559,1531 size=700x323 on=G03
2026-12-02 13:16:40 UTC  CROP  P16 P16_c01.jpg scan_box=1372,1566,1504,1636 size=700x371
2026-12-02 13:16:40 UTC  CROP  P20 P20_c01.jpg scan_box=293,1772,412,1841 size=700x406
2026-12-02 13:16:40 UTC  CROP  P23 P23_c01.jpg scan_box=362,1959,909,2071 size=700x143
2026-12-02 13:16:40 UTC  CROP  P28 P28_c01.jpg scan_box=13,1778,276,1942 size=700x437 on=G04
2026-12-02 13:16:40 UTC  CROP  P28 P28_c02.jpg scan_box=16,1866,318,2087 size=700x512 on=G04
2026-12-02 13:16:41 UTC  CROP  P28 P28_c03.jpg scan_box=1563,22,1678,118 size=700x584 on=page.jpg
2026-12-02 13:18:19 UTC  READINGS  places=12 letters=23 seen_sha256=cd1697aa676386f16f490662097071fb0e2d0ff90b03d6d3486e66d2fd87ebf0
2026-12-02 13:20:36 UTC  CROP  X01 X01_c01.jpg scan_box=823,449,1278,532 size=700x128 on=G01
2026-12-02 13:22:19 UTC  APPLY  places=12 changed=5 page_sha256=e29508a862a0c524a7971b9f7dc960e56e499a9276528c819fdeddba96e4fef6 answers_sha256=c41a924833662e6cba2a45ee2ad3e135d0b03477af4053ca6a35d0b23488b9c6 unknown_commands=0
2026-12-02 13:22:19 UTC  DONE  all conditions hold
2026-12-02 13:42:02 UTC  APPLY  places=12 changed=5 page_sha256=e29508a862a0c524a7971b9f7dc960e56e499a9276528c819fdeddba96e4fef6 answers_sha256=f00fbc0624ac3b2bd89d7a0199c5e1640e2111f8c4727fc75164fa511c9ccd2f unknown_commands=0
2026-12-02 13:42:02 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
