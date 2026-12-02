# How the run worked: P78_13_78_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_13_78_067

Page: cote 78, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:35 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=13
2026-12-02 08:08:12 UTC  CROP  P01 P01_c01.jpg scan_box=509,53,649,186 size=700x665
2026-12-02 08:08:12 UTC  CROP  P02 P02_c01.jpg scan_box=879,56,1167,162 size=700x258
2026-12-02 08:08:12 UTC  CROP  P03 P03_c01.jpg scan_box=560,266,758,362 size=700x339
2026-12-02 08:08:12 UTC  CROP  P03 P03_c02.jpg scan_box=799,336,1021,445 size=700x344
2026-12-02 08:08:13 UTC  CROP  P03 P03_c03.jpg scan_box=979,512,1313,627 size=700x241
2026-12-02 08:08:13 UTC  CROP  P03 P03_c04.jpg scan_box=1193,157,1597,233 size=700x132
2026-12-02 08:08:13 UTC  CROP  P05 P05_c01.jpg scan_box=830,637,1033,723 size=700x297
2026-12-02 08:08:13 UTC  CROP  P06 P06_c01.jpg scan_box=317,761,444,842 size=700x446
2026-12-02 08:08:13 UTC  CROP  P07 P07_c01.jpg scan_box=242,859,497,944 size=700x233
2026-12-02 08:08:13 UTC  CROP  P08 P08_c01.jpg scan_box=542,938,956,1028 size=700x152
2026-12-02 08:08:13 UTC  CROP  P08 P08_c02.jpg scan_box=847,1024,1413,1149 size=700x155
2026-12-02 08:08:14 UTC  CROP  P10 P10_c01.jpg scan_box=626,1475,956,1631 size=700x331
2026-12-02 08:08:14 UTC  CROP  P10 P10_c02.jpg scan_box=984,1455,1598,1598 size=700x163
2026-12-02 08:08:14 UTC  CROP  P10 P10_c03.jpg scan_box=1156,1586,1324,1676 size=700x375
2026-12-02 08:08:14 UTC  CROP  P11 P11_c01.jpg scan_box=651,1841,1080,1932 size=700x148
2026-12-02 08:08:14 UTC  CROP  P13 P13_c01.jpg scan_box=841,2198,1149,2271 size=700x166
2026-12-02 08:10:07 UTC  READINGS  places=12 letters=23 seen_sha256=f4f461087aff26e8e418596d60eee81916e3d35ac427a64038bda12dfaee5206
2026-12-02 08:13:49 UTC  APPLY  places=12 changed=5 page_sha256=339154d79f4758fe4c548d42743b4564e631affb800cf751fd341fd6b48b797c answers_sha256=9cca87803bf34ec326f46bf6f7c0f7934a31f21ff541f1e39f5a98a2ae0f7175 unknown_commands=0
2026-12-02 08:13:49 UTC  DONE  all conditions hold
2026-12-02 08:29:46 UTC  APPLY  places=12 changed=5 page_sha256=339154d79f4758fe4c548d42743b4564e631affb800cf751fd341fd6b48b797c answers_sha256=6444f9be212f407cf6e72ff4fb722029f7fb487583a802b25c8466bca12f7bf1 unknown_commands=0
2026-12-02 08:29:46 UTC  DONE  all conditions hold
2026-12-02 08:32:09 UTC  DONE  all conditions hold
```
