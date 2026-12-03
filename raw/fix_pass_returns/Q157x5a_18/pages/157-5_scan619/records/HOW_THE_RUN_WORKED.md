# How the run worked: Q157x5a_18_157-5_619

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_18_157-5_619

Page: cote 157-5, scan 619. Written by tools/done.py from out/progress.log, 2026-12-03 17:40:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:27 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=16
2026-12-03 17:19:44 UTC  CROP  P02 P02_c01.jpg scan_box=609,621,1053,778 size=700x248
2026-12-03 17:19:44 UTC  CROP  P03 P03_c01.jpg scan_box=1257,714,1617,815 size=700x196
2026-12-03 17:19:45 UTC  CROP  P04 P04_c01.jpg scan_box=521,864,918,967 size=700x182
2026-12-03 17:19:45 UTC  CROP  P07 P07_c01.jpg scan_box=719,1249,876,1336 size=700x388
2026-12-03 17:19:45 UTC  CROP  P08 P08_c01.jpg scan_box=262,1362,537,1494 size=700x336
2026-12-03 17:19:45 UTC  CROP  P08 P08_c02.jpg scan_box=488,1340,940,1451 size=700x172
2026-12-03 17:19:45 UTC  CROP  P12 P12_c01.jpg scan_box=486,1742,892,1878 size=700x234
2026-12-03 17:19:46 UTC  CROP  P12 P12_c02.jpg scan_box=1087,1688,1442,1816 size=700x252
2026-12-03 17:19:46 UTC  CROP  P16 P16_c01.jpg scan_box=564,2269,887,2351 size=700x178
2026-12-03 17:19:46 UTC  CROP  P16 P16_c02.jpg scan_box=1091,2244,1436,2346 size=700x207
2026-12-03 17:19:46 UTC  CROP  P17 P17_c01.jpg scan_box=17,2154,252,2344 size=700x566 on=G03
2026-12-03 17:20:30 UTC  CROP  P02 P02_c02.jpg scan_box=822,728,917,778 size=700x368
2026-12-03 17:20:30 UTC  CROP  P11 P11_c01.jpg scan_box=404,1651,702,1783 size=700x310 on=G03
2026-12-03 17:20:30 UTC  CROP  P05 P05_c01.jpg scan_box=1125,869,1348,983 size=700x358 on=G02
2026-12-03 17:21:12 UTC  CROP  P06 P06_c01.jpg scan_box=1372,1075,1507,1178 size=700x534 on=G02
2026-12-03 17:22:17 UTC  READINGS  places=8 letters=8 seen_sha256=596dfdcbeac21fadc5b0aaeab3b8ab7b846caaa1b84030eb4a14e8beda3e9737
2026-12-03 17:26:44 UTC  APPLY  places=8 changed=8 page_sha256=d5f3ae459a01a5806ab8100f4be8e5e7c565cc508d0f1e42d064a8efcd370057 answers_sha256=c577effe82ecf06297dde8547e1af47c820d5beeda1bf2925640a09a58fbd07e unknown_commands=0
2026-12-03 17:26:44 UTC  DONE  all conditions hold
2026-12-03 17:40:40 UTC  DONE  all conditions hold
```
