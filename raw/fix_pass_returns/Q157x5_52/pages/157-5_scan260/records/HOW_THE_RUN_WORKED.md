# How the run worked: Q157x5_52_157-5_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_52_157-5_260

Page: cote 157-5, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:37 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=27
2026-12-03 15:39:08 UTC  CROP  P06 P06_c01.jpg scan_box=470,418,626,516 size=700x440
2026-12-03 15:39:08 UTC  CROP  P07 P07_c01.jpg scan_box=1112,345,1232,457 size=700x653
2026-12-03 15:39:09 UTC  CROP  P10 P10_c01.jpg scan_box=1218,581,1670,703 size=700x189
2026-12-03 15:39:09 UTC  CROP  P11 P11_c01.jpg scan_box=485,723,739,851 size=700x353
2026-12-03 15:39:09 UTC  CROP  P20 P20_c01.jpg scan_box=798,1790,960,1895 size=700x454
2026-12-03 15:39:09 UTC  CROP  P21 P21_c01.jpg scan_box=417,1941,538,2012 size=700x411
2026-12-03 15:39:10 UTC  CROP  P23 P23_c01.jpg scan_box=753,2033,894,2122 size=700x442
2026-12-03 15:39:10 UTC  CROP  P25 P25_c01.jpg scan_box=895,2128,1093,2210 size=700x290
2026-12-03 15:39:10 UTC  CROP  P27 P27_c01.jpg scan_box=726,2271,1068,2343 size=700x147
2026-12-03 15:40:12 UTC  READINGS  places=9 letters=9 seen_sha256=5f631a14a3e3856fb38735baa711b8037cc8b8958c0ed436a2274c76f656875b
2026-12-03 15:44:21 UTC  APPLY  places=9 changed=7 page_sha256=5caf127d5ce5a4b77b9687b8ea30593f4e5652f847989a4147388d69047d74db answers_sha256=f5269b29e6ff9d7556a9c1ccac525c3b14a159f626eb810a25105e12d553ad62 unknown_commands=0
2026-12-03 15:44:21 UTC  DONE  all conditions hold
```
