# How the run worked: Q157x5a_05_157-5_550

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_05_157-5_550

Page: cote 157-5, scan 550. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:12 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=29
2026-12-03 15:25:53 UTC  CROP  P02 P02_c01.jpg scan_box=515,548,683,641 size=700x388
2026-12-03 15:25:54 UTC  CROP  P05 P05_c01.jpg scan_box=600,624,997,704 size=700x141
2026-12-03 15:25:54 UTC  CROP  P08 P08_c01.jpg scan_box=622,875,715,947 size=700x542
2026-12-03 15:25:54 UTC  CROP  P10 P10_c01.jpg scan_box=556,1048,791,1142 size=700x280 on=G03
2026-12-03 15:25:54 UTC  CROP  P11 P11_c01.jpg scan_box=1011,959,1333,1090 size=700x285
2026-12-03 15:25:55 UTC  CROP  P13 P13_c01.jpg scan_box=880,1203,991,1286 size=700x523
2026-12-03 15:25:55 UTC  CROP  P15 P15_c01.jpg scan_box=1240,1260,1393,1359 size=700x453
2026-12-03 15:25:55 UTC  CROP  P19 P19_c01.jpg scan_box=1320,1425,1623,1548 size=700x284
2026-12-03 15:25:56 UTC  CROP  P27 P27_c01.jpg scan_box=994,2138,1166,2238 size=700x407
2026-12-03 15:26:39 UTC  CROP  P02 P02_c02.jpg scan_box=666,555,856,636 size=700x298
2026-12-03 15:27:38 UTC  READINGS  places=9 letters=9 seen_sha256=d4a115cf3cb85b2c4869a5d9017f5fd23a3f19e820f48e250296381b9c01f59f
2026-12-03 15:28:20 UTC  CROP  P02 P02_c03.jpg scan_box=406,568,509,655 size=700x591
2026-12-03 15:29:58 UTC  APPLY  places=9 changed=8 page_sha256=b971c09667ce38fb940b4f086152f017769edec95a70a73b78ff08e8a157620a answers_sha256=5ab0d37b564f69e15a01fb0050e5ab3735ce059f3a709599d14c35d6443b227a unknown_commands=0
2026-12-03 15:29:59 UTC  DONE  all conditions hold
```
