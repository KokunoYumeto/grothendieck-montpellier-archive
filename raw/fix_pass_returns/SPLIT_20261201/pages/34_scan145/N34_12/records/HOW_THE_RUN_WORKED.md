# How the run worked: N34_12_34_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_145

Page: cote 34, scan 145. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:53:31 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=16
2026-12-01 17:54:36 UTC  CROP  P03 P03_c01.jpg scan_box=644,206,820,447 size=511x700
2026-12-01 17:54:36 UTC  CROP  P03 P03_c02.jpg scan_box=820,204,1065,452 size=692x700
2026-12-01 17:54:37 UTC  CROP  P11 P11_c01.jpg scan_box=547,720,918,810 size=700x170
2026-12-01 17:54:37 UTC  CROP  P12 P12_c01.jpg scan_box=688,749,758,821 size=681x700
2026-12-01 17:54:37 UTC  CROP  P17 P17_c01.jpg scan_box=562,861,769,934 size=700x247
2026-12-01 17:54:37 UTC  CROP  P18 P18_c01.jpg scan_box=801,814,1038,938 size=700x366
2026-12-01 17:54:37 UTC  CROP  P33 P33_c01.jpg scan_box=1570,1598,1646,1681 size=641x700
2026-12-01 17:54:37 UTC  CROP  P34 P34_c01.jpg scan_box=448,1687,699,1758 size=700x198
2026-12-01 17:54:38 UTC  CROP  P35 P35_c01.jpg scan_box=478,1740,553,1804 size=700x597
2026-12-01 17:54:38 UTC  CROP  P38 P38_c01.jpg scan_box=1224,1784,1477,1863 size=700x219
2026-12-01 17:54:38 UTC  CROP  P43 P43_c01.jpg scan_box=18,1615,174,1747 size=700x592 on=G03
2026-12-01 17:54:38 UTC  CROP  P43 P43_c02.jpg scan_box=159,1682,374,1747 size=700x212 on=G03
2026-12-01 17:54:38 UTC  CROP  P43 P43_c03.jpg scan_box=31,1734,209,1829 size=700x374 on=G03
2026-12-01 17:54:38 UTC  CROP  P43 P43_c04.jpg scan_box=198,1732,433,1801 size=700x206 on=G03
2026-12-01 17:55:32 UTC  READINGS  places=12 letters=24 seen_sha256=8df83b07247eeff78664d38fbf5b5d42bc3a08ec39da96dc0b60ce37aba5d40b
2026-12-01 17:56:22 UTC  CROP  P43 P43_c05.jpg scan_box=234,1735,276,1790 size=535x700 on=G03
2026-12-01 17:57:37 UTC  APPLY  places=12 changed=4 page_sha256=9ac356b23b3ffd843ab2d73253131a7a2ca21ae66426d63576cb17fabdf9b712 answers_sha256=65e971deecfe6487b162f349a6b505a8863afcce5eeaeed71fd6cc828640495f unknown_commands=0
2026-12-01 17:57:37 UTC  DONE  all conditions hold
2026-12-01 18:10:09 UTC  DONE  all conditions hold
```
