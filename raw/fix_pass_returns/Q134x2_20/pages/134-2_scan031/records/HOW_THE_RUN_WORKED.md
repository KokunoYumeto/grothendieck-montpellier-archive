# How the run worked: Q134x2_20_134-2_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_20_134-2_031

Page: cote 134-2, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:32:13 UTC  PLACES  places=7 pictures=9 his=0 placed_by_map=22
2026-12-02 13:33:07 UTC  CROP  P04 P04_c01.jpg scan_box=567,598,803,651 size=700x157
2026-12-02 13:33:07 UTC  CROP  P06 P06_c01.jpg scan_box=305,638,390,697 size=700x486
2026-12-02 13:33:07 UTC  CROP  P07 P07_c01.jpg scan_box=661,657,1079,705 size=700x80
2026-12-02 13:33:07 UTC  CROP  P08 P08_c01.jpg scan_box=1078,655,1178,705 size=700x350
2026-12-02 13:33:07 UTC  CROP  P09 P09_c01.jpg scan_box=1450,656,1510,705 size=700x572
2026-12-02 13:33:07 UTC  CROP  P24 P24_c01.jpg scan_box=35,23,112,128 size=513x700 on=page.jpg
2026-12-02 13:33:08 UTC  CROP  P25 P25_c01.jpg scan_box=795,27,951,136 size=700x489 on=page.jpg
2026-12-02 13:33:46 UTC  READINGS  places=7 letters=7 seen_sha256=9bc60b670ec280ce653caf93c57c3249faeca4a290f05daafcf84167d1761b34
2026-12-02 13:34:48 UTC  CROP  P24 P24_c02.jpg scan_box=171,1591,246,1641 size=700x467 on=G06
2026-12-02 13:34:48 UTC  CROP  P25 P25_c02.jpg scan_box=1566,1628,1649,1692 size=700x540 on=G06
2026-12-02 13:34:48 UTC  CROP  X02 X02_c01.jpg scan_box=1238,445,1340,495 size=700x343 on=G02
2026-12-02 13:34:49 UTC  CROP  X03 X03_c01.jpg scan_box=1172,1745,1289,1790 size=700x269 on=G06
2026-12-02 13:37:21 UTC  APPLY  places=7 changed=12 page_sha256=ed94af87af8a5788101a457dd87b39c233b4848e63c830acf02047f3ca2081eb answers_sha256=63e44095fd42c2eaca61d9b900fd69c8167c7909be17b008dc8dc0fd8b8fbe4b unknown_commands=0
2026-12-02 13:37:21 UTC  DONE  all conditions hold
2026-12-02 13:55:12 UTC  APPLY  places=7 changed=12 page_sha256=ed94af87af8a5788101a457dd87b39c233b4848e63c830acf02047f3ca2081eb answers_sha256=d75bf0c28ed211375aaf40ef39ce5c81423e2dc297fa9dd993c0faa3e4fe515b unknown_commands=0
2026-12-02 13:55:12 UTC  DONE  all conditions hold
2026-12-02 14:19:21 UTC  DONE  all conditions hold
```
