# How the run worked: Q84_18_84_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_18_84_098

Page: cote 84, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:40 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=12
2026-12-02 12:54:38 UTC  CROP  P01 P01_c01.jpg scan_box=813,162,1268,252 size=700x138
2026-12-02 12:54:38 UTC  CROP  P02 P02_c01.jpg scan_box=776,259,928,420 size=661x700
2026-12-02 12:54:39 UTC  CROP  P02 P02_c02.jpg scan_box=971,252,1113,328 size=700x375
2026-12-02 12:54:39 UTC  CROP  P03 P03_c01.jpg scan_box=881,619,1284,756 size=700x238
2026-12-02 12:54:39 UTC  CROP  P03 P03_c02.jpg scan_box=1364,600,1572,747 size=700x495
2026-12-02 12:54:40 UTC  CROP  P05 P05_c01.jpg scan_box=551,929,1109,1168 size=700x300
2026-12-02 12:54:40 UTC  CROP  P05 P05_c02.jpg scan_box=1307,910,1582,1024 size=700x290
2026-12-02 12:54:40 UTC  CROP  P07 P07_c01.jpg scan_box=274,1288,1221,1405 size=700x86
2026-12-02 12:54:40 UTC  CROP  P07 P07_c02.jpg scan_box=262,1378,952,1484 size=700x108
2026-12-02 12:54:41 UTC  CROP  P08 P08_c01.jpg scan_box=1102,1349,1619,1445 size=700x130
2026-12-02 12:54:41 UTC  CROP  P09 P09_c01.jpg scan_box=509,1448,1045,1583 size=700x176
2026-12-02 12:54:42 UTC  CROP  P10 P10_c01.jpg scan_box=513,1531,859,1639 size=700x218
2026-12-02 12:54:42 UTC  CROP  P11 P11_c01.jpg scan_box=231,1665,416,1757 size=700x348
2026-12-02 12:54:42 UTC  CROP  P12 P12_c01.jpg scan_box=15,2262,96,2354 size=616x700 on=page.jpg
2026-12-02 12:55:38 UTC  CROP  P07 P07_c03.jpg scan_box=449,1291,1138,1391 size=700x102
2026-12-02 12:55:39 UTC  READINGS  places=10 letters=20 seen_sha256=596da4b8ddeaa5ce34ca11a9cd0d3aa9bd1501bb5057eb4a154fe2d899652f3e
2026-12-02 12:57:45 UTC  CROP  X01 X01_c01.jpg scan_box=448,1565,528,1648 size=675x700 on=G04
2026-12-02 12:58:54 UTC  APPLY  places=10 changed=7 page_sha256=c47d99a42410cbd960155ae9949206896d11fc9094deeadc01deba957a7f8160 answers_sha256=3fd92ead13f4c02a319fec4c0f6d8a79cd3f3906b8d13519d6bab1ad90978464 unknown_commands=0
2026-12-02 12:58:54 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:59:08 UTC  CROP  X02 X02_c01.jpg scan_box=847,778,1484,884 size=700x116 on=G02
2026-12-02 12:59:17 UTC  APPLY  places=10 changed=7 page_sha256=c47d99a42410cbd960155ae9949206896d11fc9094deeadc01deba957a7f8160 answers_sha256=3fd92ead13f4c02a319fec4c0f6d8a79cd3f3906b8d13519d6bab1ad90978464 unknown_commands=0
2026-12-02 12:59:17 UTC  DONE  all conditions hold
2026-12-02 13:27:21 UTC  DONE  all conditions hold
```
