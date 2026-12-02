# How the run worked: Q117_02_117_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_02_117_002

Page: cote 117, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:38 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-02 12:03:10 UTC  CROP  P01 P01_c01.jpg scan_box=260,181,435,268 size=700x348 on=G01
2026-12-02 12:03:10 UTC  CROP  P03 P03_c01.jpg scan_box=309,424,535,505 size=700x251
2026-12-02 12:03:11 UTC  CROP  P03 P03_c02.jpg scan_box=714,516,927,624 size=700x355
2026-12-02 12:03:11 UTC  CROP  P04 P04_c01.jpg scan_box=991,488,1200,591 size=700x345
2026-12-02 12:03:11 UTC  CROP  P05 P05_c01.jpg scan_box=1364,518,1646,634 size=700x288 on=G02
2026-12-02 12:03:11 UTC  CROP  P05 P05_c02.jpg scan_box=1352,410,1703,511 size=700x201 on=G02
2026-12-02 12:03:11 UTC  CROP  P07 P07_c01.jpg scan_box=976,793,1129,917 size=700x567
2026-12-02 12:03:11 UTC  CROP  P07 P07_c02.jpg scan_box=877,1020,1172,1129 size=700x259
2026-12-02 12:03:12 UTC  CROP  P08 P08_c01.jpg scan_box=629,1397,836,1547 size=700x507
2026-12-02 12:03:12 UTC  CROP  P08 P08_c02.jpg scan_box=1093,1399,1356,1495 size=700x256
2026-12-02 12:03:12 UTC  CROP  P12 P12_c01.jpg scan_box=1386,894,2157,1042 size=700x134 on=page.jpg
2026-12-02 12:04:14 UTC  CROP  P04 P04_c02.jpg scan_box=1337,424,1684,510 size=700x173
2026-12-02 12:04:15 UTC  CROP  P12 P12_c02.jpg scan_box=1405,887,1788,966 size=700x144 on=page.jpg
2026-12-02 12:05:03 UTC  READINGS  places=8 letters=15 seen_sha256=d60fb1c4ed1c9fca1658b3ce4e34ceb0e433e1442e7b289b805a8c83db6c943f
2026-12-02 12:09:41 UTC  APPLY  places=8 changed=6 page_sha256=b4767b001b832080925f6782ff342c1e5c81118ced323c8b27bede9126484eb6 answers_sha256=59351d714e456e8992db2c24f56dad6349e6f6a1df0c780b18c409930f177ccf unknown_commands=0
2026-12-02 12:09:41 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:09:56 UTC  CROP  X01 X01_c01.jpg scan_box=22,1447,109,1557 size=554x700 on=page.jpg
2026-12-02 12:10:09 UTC  APPLY  places=8 changed=6 page_sha256=b4767b001b832080925f6782ff342c1e5c81118ced323c8b27bede9126484eb6 answers_sha256=59351d714e456e8992db2c24f56dad6349e6f6a1df0c780b18c409930f177ccf unknown_commands=0
2026-12-02 12:10:09 UTC  DONE  all conditions hold
2026-12-02 12:18:05 UTC  APPLY  places=8 changed=6 page_sha256=ba2a1457fbfb27a61d6b4243489721cb0819ec2c334042f5c3c86b91669b4ba6 answers_sha256=59351d714e456e8992db2c24f56dad6349e6f6a1df0c780b18c409930f177ccf unknown_commands=0
2026-12-02 12:18:05 UTC  DONE  all conditions hold
2026-12-02 12:51:34 UTC  DONE  all conditions hold
```
