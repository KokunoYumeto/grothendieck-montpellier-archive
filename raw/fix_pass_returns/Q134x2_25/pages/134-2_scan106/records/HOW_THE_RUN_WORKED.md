# How the run worked: Q134x2_25_134-2_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_25_134-2_106

Page: cote 134-2, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:05 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=37
2026-12-02 12:55:01 UTC  CROP  P04 P04_c01.jpg scan_box=909,405,1039,466 size=700x328
2026-12-02 12:55:01 UTC  CROP  P07 P07_c01.jpg scan_box=383,501,473,550 size=700x381
2026-12-02 12:55:01 UTC  CROP  P11 P11_c01.jpg scan_box=601,747,713,808 size=700x381
2026-12-02 12:55:02 UTC  CROP  P12 P12_c01.jpg scan_box=1153,777,1304,824 size=700x218
2026-12-02 12:55:02 UTC  CROP  P14 P14_c01.jpg scan_box=475,808,596,880 size=700x417
2026-12-02 12:55:02 UTC  CROP  P16 P16_c01.jpg scan_box=1379,855,1521,943 size=700x434
2026-12-02 12:55:03 UTC  CROP  P22 P22_c01.jpg scan_box=550,980,673,1032 size=700x296
2026-12-02 12:55:03 UTC  CROP  P23 P23_c01.jpg scan_box=401,1036,480,1091 size=700x487
2026-12-02 12:55:03 UTC  CROP  P25 P25_c01.jpg scan_box=172,1079,288,1142 size=700x380
2026-12-02 12:55:03 UTC  CROP  P28 P28_c01.jpg scan_box=169,1246,323,1302 size=700x255
2026-12-02 12:55:03 UTC  CROP  P34 P34_c01.jpg scan_box=228,1392,434,1468 size=700x258
2026-12-02 12:55:04 UTC  CROP  P37 P37_c01.jpg scan_box=1419,1526,1512,1575 size=700x369
2026-12-02 12:55:58 UTC  CROP  P16 P16_c02.jpg scan_box=1388,818,1535,944 size=700x600
2026-12-02 12:55:58 UTC  CROP  P37 P37_c02.jpg scan_box=1303,1460,1510,1525 size=700x220
2026-12-02 12:56:50 UTC  READINGS  places=12 letters=12 seen_sha256=bd06dbb6199aed6007c79697daedd0f2363057e193a68a8dd23c39a31236270f
2026-12-02 13:01:21 UTC  APPLY  places=12 changed=8 page_sha256=c9bcfac7b28dd2a9ee7e38c6ad485fb48703234088771b0ba6ec88db74106277 answers_sha256=0cab841b682b06b34240e3c02688a8180b779809385997a767f344fb533bc01a unknown_commands=0
2026-12-02 13:01:22 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
```
