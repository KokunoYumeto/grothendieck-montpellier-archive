# How the run worked: Q67_08_67_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_08_67_045

Page: cote 67, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:17 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-02 12:40:35 UTC  CROP  P01 P01_c01.jpg scan_box=685,7,808,93 size=700x489 on=page.jpg
2026-12-02 12:40:35 UTC  CROP  P03 P03_c01.jpg scan_box=819,108,1035,254 size=700x473
2026-12-02 12:40:36 UTC  CROP  P05 P05_c01.jpg scan_box=368,473,456,558 size=700x676
2026-12-02 12:40:36 UTC  CROP  P10 P10_c01.jpg scan_box=377,682,464,769 size=700x700
2026-12-02 12:40:36 UTC  CROP  P13 P13_c01.jpg scan_box=781,860,849,930 size=680x700
2026-12-02 12:40:36 UTC  CROP  P16 P16_c01.jpg scan_box=761,1328,905,1410 size=700x399
2026-12-02 12:40:37 UTC  CROP  P17 P17_c01.jpg scan_box=1045,1311,1470,1435 size=700x204
2026-12-02 12:40:37 UTC  CROP  P18 P18_c01.jpg scan_box=238,1573,375,1682 size=700x557
2026-12-02 12:40:37 UTC  CROP  P19 P19_c01.jpg scan_box=1114,1503,1300,1618 size=700x433
2026-12-02 12:40:37 UTC  CROP  P20 P20_c01.jpg scan_box=559,1982,1084,2072 size=700x120
2026-12-02 12:40:38 UTC  CROP  P21 P21_c01.jpg scan_box=33,1132,459,1385 size=700x416 on=page.jpg
2026-12-02 12:40:38 UTC  CROP  P21 P21_c02.jpg scan_box=48,1310,515,1610 size=700x450 on=page.jpg
2026-12-02 12:40:38 UTC  CROP  X01 X01_c01.jpg scan_box=514,579,712,655 size=700x269 on=G02
2026-12-02 12:40:38 UTC  CROP  X02 X02_c01.jpg scan_box=735,1442,971,1531 size=700x264 on=G03
2026-12-02 12:41:53 UTC  READINGS  places=11 letters=22 seen_sha256=dfd0c2edfc3c738427f0fdee6389207229c3d92716f34ea2bb28128490b450be
2026-12-02 12:43:53 UTC  APPLY  places=11 changed=4 page_sha256=ae6ab12716b4b9184f222e8b8c4e1e54b3c5080737ce4c1c499adf227bd46aec answers_sha256=feb9794c0e51f72bce4ccd3b7416e5ed1cbb576f5a34f595c07c0643117b2f42 unknown_commands=0
2026-12-02 12:43:53 UTC  DONE  all conditions hold
2026-12-02 12:47:53 UTC  APPLY  places=11 changed=3 page_sha256=8084e8239460c4360a8f138888dce2677181316c1072c6e9e8783d2023ef4008 answers_sha256=0bc8fc07a303c275ede022a7b83c002f14c200da6086b91156b6cdb17faba169 unknown_commands=0
2026-12-02 12:47:53 UTC  DONE  all conditions hold
2026-12-02 13:12:05 UTC  DONE  all conditions hold
```
