# How the run worked: Q148s_05_148_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_05_148_058

Page: cote 148, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:01 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=13
2026-12-02 15:42:34 UTC  CROP  P01 P01_c01.jpg scan_box=907,154,990,224 size=700x590
2026-12-02 15:42:34 UTC  CROP  P06 P06_c01.jpg scan_box=1472,495,1634,578 size=700x359
2026-12-02 15:42:34 UTC  CROP  P07 P07_c01.jpg scan_box=720,738,1028,815 size=700x175
2026-12-02 15:42:34 UTC  CROP  P08 P08_c01.jpg scan_box=438,1344,1234,1406 size=700x55
2026-12-02 15:42:35 UTC  CROP  P10 P10_c01.jpg scan_box=503,1624,1247,1739 size=700x108
2026-12-02 15:42:35 UTC  CROP  P11 P11_c01.jpg scan_box=656,1731,763,1810 size=700x517
2026-12-02 15:42:35 UTC  CROP  P12 P12_c01.jpg scan_box=353,1999,620,2081 size=700x215
2026-12-02 15:42:35 UTC  CROP  P13 P13_c01.jpg scan_box=890,1957,1128,2035 size=700x229
2026-12-02 15:43:27 UTC  CROP  P12 P12_c02.jpg scan_box=1530,1814,1631,1936 size=580x700
2026-12-02 15:43:27 UTC  CROP  P13 P13_c02.jpg scan_box=851,1724,1072,1835 size=700x352
2026-12-02 15:43:52 UTC  READINGS  places=8 letters=12 seen_sha256=8f10e3c4229a8e26d973d9747ff2e168bce963367e26f5336e8f87908b00966b
2026-12-02 15:45:08 UTC  APPLY  places=8 changed=3 page_sha256=6be7c70ace2522270056a0922fa1e2bf0e4765e155e433617e76e5fe6c6a40f5 answers_sha256=b0baca6581c5881773e069ed10ac77de234788181140189d22ea989b87ed7853 unknown_commands=0
2026-12-02 15:45:09 UTC  DONE  all conditions hold
```
