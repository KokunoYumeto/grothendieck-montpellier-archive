# How the run worked: FIXS17_34_147

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_147

Page: cote 34, scan 147. Written by tools/done.py from out/progress.log, 2026-12-01 15:11:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:30 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=8
2026-12-01 15:09:50 UTC  CROP  P05 P05_c01.jpg scan_box=332,123,587,231 size=700x296
2026-12-01 15:09:50 UTC  CROP  P06 P06_c01.jpg scan_box=1374,169,1564,229 size=700x221
2026-12-01 15:09:50 UTC  CROP  P07 P07_c01.jpg scan_box=1071,235,1258,305 size=700x262
2026-12-01 15:09:50 UTC  CROP  P12 P12_c01.jpg scan_box=384,888,723,1028 size=700x289
2026-12-01 15:09:50 UTC  CROP  P16 P16_c01.jpg scan_box=912,1139,1222,1226 size=700x196
2026-12-01 15:09:50 UTC  CROP  P18 P18_c01.jpg scan_box=430,1583,879,1683 size=700x156
2026-12-01 15:09:50 UTC  CROP  P18 P18_c02.jpg scan_box=797,1677,1226,1758 size=700x132
2026-12-01 15:09:50 UTC  CROP  P19 P19_c01.jpg scan_box=1079,1667,1193,1728 size=700x375
2026-12-01 15:09:50 UTC  CROP  P26 P26_c01.jpg scan_box=371,2094,541,2143 size=700x202
2026-12-01 15:09:50 UTC  CROP  P26 P26_c02.jpg scan_box=672,2090,1006,2142 size=700x109
2026-12-01 15:10:06 UTC  CROP  P18 P18_c03.jpg scan_box=356,1665,720,1764 size=700x190 on=G04
2026-12-01 15:10:06 UTC  CROP  P26 P26_c03.jpg scan_box=374,2082,748,2141 size=700x110
2026-12-01 15:10:24 UTC  READINGS  places=8 letters=16 seen_sha256=5d2e1c72cf627f1f5f558a42de9125b9e6430ace1c43937a018930749c5aff39
2026-12-01 15:11:15 UTC  APPLY  places=8 changed=4 page_sha256=c922cef714da5b78bddae52e50818fb90ebed9eceb91373cc65f82f377ec1bc1 answers_sha256=ee9f2f7a84064874e1dc72b8a4a4631f2e4f9930ffe1b343eddb14ba2c2515f7 unknown_commands=0
2026-12-01 15:11:16 UTC  DONE  all conditions hold
```
