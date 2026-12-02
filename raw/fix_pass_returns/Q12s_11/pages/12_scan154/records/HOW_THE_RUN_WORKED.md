# How the run worked: Q12s_11_12_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_11_12_154

Page: cote 12, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:12 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=11
2026-12-02 15:49:01 UTC  CROP  P01 P01_c01.jpg scan_box=241,222,331,284 size=700x482
2026-12-02 15:49:01 UTC  CROP  P02 P02_c01.jpg scan_box=863,187,1307,270 size=700x131
2026-12-02 15:49:02 UTC  CROP  P03 P03_c01.jpg scan_box=1505,167,1681,258 size=700x362
2026-12-02 15:49:02 UTC  CROP  P03 P03_c02.jpg scan_box=1382,186,1494,262 size=700x475
2026-12-02 15:49:02 UTC  CROP  P05 P05_c01.jpg scan_box=778,893,1268,1026 size=700x190
2026-12-02 15:49:02 UTC  CROP  P06 P06_c01.jpg scan_box=1106,1149,1299,1255 size=700x384
2026-12-02 15:49:02 UTC  CROP  P08 P08_c01.jpg scan_box=237,1707,345,1817 size=687x700
2026-12-02 15:49:02 UTC  CROP  P11 P11_c01.jpg scan_box=853,1988,1179,2077 size=700x191
2026-12-02 15:49:03 UTC  CROP  P12 P12_c01.jpg scan_box=34,1308,187,1424 size=700x531 on=G03
2026-12-02 15:49:03 UTC  CROP  X01 X01_c01.jpg scan_box=950,1547,1582,1657 size=700x122 on=G03
2026-12-02 15:50:14 UTC  READINGS  places=8 letters=11 seen_sha256=3cd442791023005747809933bd3f1bf439200e30720a377ef9beb7d587f7ac71
2026-12-02 15:51:53 UTC  CROP  X01 X01_c02.jpg scan_box=233,1095,395,1182 size=700x376 on=G02
2026-12-02 15:53:16 UTC  APPLY  places=8 changed=6 page_sha256=d9ad854a89922b8baa3c8c71eaa59b0b8cd09c998a185322ad9a0bae417ce09e answers_sha256=8b75f5900f5ce11d92de170bc58fd7f26f6923670ce5f307c07f14bd5f71f2f4 unknown_commands=0
2026-12-02 15:53:16 UTC  DONE  all conditions hold
```
