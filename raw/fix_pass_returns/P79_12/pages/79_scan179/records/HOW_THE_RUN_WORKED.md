# How the run worked: P79_12_79_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_12_79_179

Page: cote 79, scan 179. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:38:59 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-01 18:40:22 UTC  CROP  P03 P03_c01.jpg scan_box=250,242,369,313 size=700x418
2026-12-01 18:40:22 UTC  CROP  P05 P05_c01.jpg scan_box=1091,321,1233,378 size=700x281
2026-12-01 18:40:22 UTC  CROP  P06 P06_c01.jpg scan_box=1367,315,1465,373 size=700x414
2026-12-01 18:40:22 UTC  CROP  P07 P07_c01.jpg scan_box=1251,379,1378,467 size=700x485
2026-12-01 18:40:23 UTC  CROP  P08 P08_c01.jpg scan_box=900,558,992,631 size=700x555
2026-12-01 18:40:24 UTC  CROP  P08 P08_c02.jpg scan_box=1195,567,1276,628 size=700x527
2026-12-01 18:40:24 UTC  CROP  P09 P09_c01.jpg scan_box=246,661,540,770 size=700x260
2026-12-01 18:40:25 UTC  CROP  P10 P10_c01.jpg scan_box=1394,657,1544,723 size=700x308
2026-12-01 18:40:26 UTC  CROP  P11 P11_c01.jpg scan_box=793,707,1524,832 size=700x120
2026-12-01 18:40:26 UTC  CROP  P12 P12_c01.jpg scan_box=219,849,587,945 size=700x183
2026-12-01 18:40:26 UTC  CROP  P13 P13_c01.jpg scan_box=253,956,457,1037 size=700x278
2026-12-01 18:40:27 UTC  CROP  P15 P15_c01.jpg scan_box=475,1011,762,1112 size=700x246
2026-12-01 18:40:27 UTC  CROP  P17 P17_c01.jpg scan_box=239,1518,451,1606 size=700x291
2026-12-01 18:40:27 UTC  CROP  P18 P18_c01.jpg scan_box=468,1469,893,1576 size=700x176
2026-12-01 18:40:28 UTC  CROP  P20 P20_c01.jpg scan_box=851,1552,965,1652 size=700x614
2026-12-01 18:40:28 UTC  CROP  P21 P21_c01.jpg scan_box=517,1682,931,1794 size=700x189
2026-12-01 18:40:28 UTC  CROP  P21 P21_c02.jpg scan_box=610,1783,1014,1883 size=700x173
2026-12-01 18:40:29 UTC  CROP  P22 P22_c01.jpg scan_box=790,1961,1074,2071 size=700x271
2026-12-01 18:40:29 UTC  CROP  P22 P22_c02.jpg scan_box=1432,2106,1659,2204 size=700x302
2026-12-01 18:40:29 UTC  CROP  P22 P22_c03.jpg scan_box=1073,2029,1329,2103 size=700x202
2026-12-01 18:41:49 UTC  READINGS  places=16 letters=30 seen_sha256=2ee009e09821d2ffeae1bce32378106ff06335e223fd38d42f140e7de240d67a
2026-12-01 18:43:26 UTC  APPLY  places=16 changed=5 page_sha256=5f090a3d614f3e49f50c0fde23431aab8099400084dac6add91cac739f80e332 answers_sha256=c19870148aa0f48aeeaead49a84b9d0d950ecf5ac6384993d6da0fe762c93b4f unknown_commands=0
2026-12-01 18:43:27 UTC  DONE  all conditions hold
```
