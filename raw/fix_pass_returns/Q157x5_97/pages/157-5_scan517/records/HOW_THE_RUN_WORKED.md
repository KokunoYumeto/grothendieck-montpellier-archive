# How the run worked: Q157x5_97_157-5_517

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_97_157-5_517

Page: cote 157-5, scan 517. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:19 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=15
2026-12-03 15:55:13 UTC  CROP  P01 P01_c01.jpg scan_box=368,532,837,671 size=700x207
2026-12-03 15:55:13 UTC  CROP  P04 P04_c01.jpg scan_box=500,874,702,953 size=700x274
2026-12-03 15:55:14 UTC  CROP  P05 P05_c01.jpg scan_box=248,962,703,1050 size=700x135
2026-12-03 15:55:14 UTC  CROP  P09 P09_c01.jpg scan_box=286,1497,819,1598 size=700x133 on=G03
2026-12-03 15:55:14 UTC  CROP  P12 P12_c01.jpg scan_box=1191,1676,1628,1781 size=700x168
2026-12-03 15:55:14 UTC  CROP  P15 P15_c01.jpg scan_box=967,2039,1279,2156 size=700x262
2026-12-03 15:55:14 UTC  CROP  P17 P17_c01.jpg scan_box=3,1348,683,1983 size=700x654 on=page.jpg
2026-12-03 15:55:14 UTC  CROP  P17 P17_c02.jpg scan_box=359,1577,602,1763 size=700x536
2026-12-03 15:56:41 UTC  READINGS  places=7 letters=7 seen_sha256=006f1dfdff371bc26050415ca48de8e54fa37ded434fa7cd33c85c90c7164f2b
2026-12-03 15:58:30 UTC  CROP  P01 P01_c02.jpg scan_box=201,579,294,650 size=700x534
2026-12-03 15:58:31 UTC  CROP  P15 P15_c02.jpg scan_box=509,2064,892,2186 size=700x223
2026-12-03 16:00:15 UTC  APPLY  places=7 changed=6 page_sha256=434ce53dbde30822610e5a99079e1c1c59a7277737270957d084df83ddc9116b answers_sha256=8a0b36dcc4f69667f9860c70e7f1017931219c0e5834c7db91ac8d745a19b617 unknown_commands=0
2026-12-03 16:00:16 UTC  DONE  all conditions hold
2026-12-03 16:08:29 UTC  APPLY  places=7 changed=6 page_sha256=be0864ea69c1e9af3dc82ed1380e77f423b1931b8bd733b9d06fee93179a1a59 answers_sha256=789f31942319aedbb7a9f02e30c9d1d70fc1ee83b19c45bc3656c78c70cfd853 unknown_commands=0
2026-12-03 16:08:29 UTC  DONE  all conditions hold
2026-12-03 16:16:02 UTC  APPLY  places=7 changed=6 page_sha256=be0864ea69c1e9af3dc82ed1380e77f423b1931b8bd733b9d06fee93179a1a59 answers_sha256=829e0d4b384ed043153828a7d61ca7c3ec3580a274b19339e183d804fd089bcb unknown_commands=0
2026-12-03 16:16:02 UTC  DONE  all conditions hold
2026-12-03 16:18:31 UTC  DONE  all conditions hold
```
