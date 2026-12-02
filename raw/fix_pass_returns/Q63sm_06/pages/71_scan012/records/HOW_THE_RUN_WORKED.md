# How the run worked: Q63sm_06_71_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63sm_06_71_012

Page: cote 71, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:31 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=23
2026-12-02 15:55:03 UTC  CROP  P02 P02_c01.jpg scan_box=1213,31,1543,133 size=700x216
2026-12-02 15:55:03 UTC  CROP  P05 P05_c01.jpg scan_box=519,407,623,544 size=531x700
2026-12-02 15:55:03 UTC  CROP  P05 P05_c02.jpg scan_box=738,637,888,794 size=669x700
2026-12-02 15:55:03 UTC  CROP  P09 P09_c01.jpg scan_box=1386,531,1486,616 size=700x595
2026-12-02 15:55:04 UTC  CROP  P11 P11_c01.jpg scan_box=680,899,860,1019 size=700x467
2026-12-02 15:55:04 UTC  CROP  P11 P11_c02.jpg scan_box=389,1026,715,1133 size=700x230
2026-12-02 15:55:04 UTC  CROP  P12 P12_c01.jpg scan_box=245,1173,418,1342 size=700x684
2026-12-02 15:55:04 UTC  CROP  P13 P13_c01.jpg scan_box=272,1337,450,1408 size=700x279
2026-12-02 15:55:04 UTC  CROP  P16 P16_c01.jpg scan_box=674,1531,1301,1625 size=700x105
2026-12-02 15:55:04 UTC  CROP  P24 P24_c01.jpg scan_box=1341,2098,1556,2184 size=700x280
2026-12-02 15:55:05 UTC  CROP  X01 X01_c01.jpg scan_box=1210,2166,1467,2237 size=700x193 on=G04
2026-12-02 15:57:07 UTC  READINGS  places=8 letters=8 seen_sha256=c8a746747bc9e01db2680b4e76eccffd48b7fe59bd22870f752b55a99ac048f2
2026-12-02 16:00:42 UTC  CROP  P26 P26_c01.jpg scan_box=411,2206,633,2344 size=700x435
2026-12-02 16:00:58 UTC  CROP  X02 X02_c01.jpg scan_box=552,2068,748,2142 size=700x264 on=G04
2026-12-02 16:02:32 UTC  APPLY  places=8 changed=5 page_sha256=ba150b0f7779c4f51446660d148419ef6e1ad801837d8d4f598c4986e0e45815 answers_sha256=acc3fb50141e1df8d357330e06dfc81d55cdf0fa52319b337524de79fc446301 unknown_commands=0
2026-12-02 16:02:32 UTC  DONE  all conditions hold
```
