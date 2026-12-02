# How the run worked: Q21_02_21_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_02_21_011

Page: cote 21, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:12 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=41
2026-12-02 09:09:16 UTC  CROP  P07 P07_c01.jpg scan_box=1086,330,1171,385 size=700x453
2026-12-02 09:09:16 UTC  CROP  P08 P08_c01.jpg scan_box=928,377,1101,434 size=700x231
2026-12-02 09:09:17 UTC  CROP  P09 P09_c01.jpg scan_box=742,435,986,484 size=700x141
2026-12-02 09:09:17 UTC  CROP  P11 P11_c01.jpg scan_box=765,484,868,532 size=700x326
2026-12-02 09:09:17 UTC  CROP  P12 P12_c01.jpg scan_box=1060,484,1284,548 size=700x200
2026-12-02 09:09:17 UTC  CROP  P21 P21_c01.jpg scan_box=1151,773,1273,832 size=700x339
2026-12-02 09:09:17 UTC  CROP  P25 P25_c01.jpg scan_box=936,883,1033,923 size=700x289
2026-12-02 09:09:18 UTC  CROP  P26 P26_c01.jpg scan_box=701,928,912,997 size=700x229
2026-12-02 09:09:18 UTC  CROP  P38 P38_c01.jpg scan_box=573,1636,667,1695 size=700x439
2026-12-02 09:09:18 UTC  CROP  P38 P38_c02.jpg scan_box=908,1636,1006,1695 size=700x421
2026-12-02 09:09:18 UTC  CROP  P40 P40_c01.jpg scan_box=1580,1779,1667,1832 size=700x426
2026-12-02 09:09:18 UTC  CROP  P41 P41_c01.jpg scan_box=365,1823,492,1871 size=700x265
2026-12-02 09:10:05 UTC  READINGS  places=13 letters=23 seen_sha256=e05dfba4a30c590c9010f1814a4d78facaa7f4f3b2850a3f451a5c8e053ee47b
2026-12-02 09:11:03 UTC  CROP  X01 X01_c01.jpg scan_box=475,215,728,271 size=700x155 on=G01
2026-12-02 09:11:03 UTC  CROP  P23 P23_c01.jpg scan_box=966,828,1234,876 size=700x125 on=G03
2026-12-02 09:12:20 UTC  APPLY  places=13 changed=7 page_sha256=df28df99759e6efce381e395d4dd761003914e1c321e9bdac8953dd7c6b5b00f answers_sha256=e541f017b83d231de4a9522ab55cd4da1bc271eb1cb3e730a9c34310d373133b unknown_commands=0
2026-12-02 09:12:20 UTC  DONE  all conditions hold
2026-12-02 09:40:31 UTC  DONE  all conditions hold
```
