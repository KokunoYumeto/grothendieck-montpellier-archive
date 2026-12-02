# How the run worked: Q34_04_34_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_04_34_005

Page: cote 34, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:02 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=24
2026-12-02 11:34:56 UTC  CROP  P03 P03_c01.jpg scan_box=899,481,1022,564 size=700x472
2026-12-02 11:34:56 UTC  CROP  P04 P04_c01.jpg scan_box=1095,630,1335,717 size=700x254
2026-12-02 11:34:56 UTC  CROP  P06 P06_c01.jpg scan_box=230,858,446,941 size=700x269
2026-12-02 11:34:56 UTC  CROP  P08 P08_c01.jpg scan_box=1168,827,1262,900 size=700x544
2026-12-02 11:34:56 UTC  CROP  P10 P10_c01.jpg scan_box=1258,896,1470,971 size=700x248
2026-12-02 11:34:57 UTC  CROP  P11 P11_c01.jpg scan_box=553,991,727,1087 size=700x386
2026-12-02 11:34:57 UTC  CROP  P16 P16_c01.jpg scan_box=402,1187,1143,1301 size=700x108
2026-12-02 11:34:57 UTC  CROP  P18 P18_c01.jpg scan_box=1098,1476,1393,1554 size=700x185
2026-12-02 11:34:57 UTC  CROP  P20 P20_c01.jpg scan_box=923,1581,1003,1670 size=629x700
2026-12-02 11:34:57 UTC  CROP  P21 P21_c01.jpg scan_box=1144,1571,1325,1641 size=700x271
2026-12-02 11:34:57 UTC  CROP  P22 P22_c01.jpg scan_box=230,1671,440,1788 size=700x390
2026-12-02 11:34:58 UTC  CROP  P25 P25_c01.jpg scan_box=3,656,228,934 size=567x700 on=page.jpg
2026-12-02 11:35:55 UTC  CROP  P04 P04_c02.jpg scan_box=1269,612,1662,707 size=700x169
2026-12-02 11:35:55 UTC  CROP  P14 P14_c01.jpg scan_box=411,1116,878,1191 size=700x112
2026-12-02 11:36:50 UTC  READINGS  places=13 letters=25 seen_sha256=3e7c26f597b9c03b923ee3c1e41c6bd60967e2774d36b11fec178a189d5caed8
2026-12-02 11:37:58 UTC  CROP  P12 P12_c01.jpg scan_box=715,1016,841,1096 size=700x444 on=G03
2026-12-02 11:40:12 UTC  APPLY  places=13 changed=5 page_sha256=193a05394b15e091ed5d61c9650f5bb53fc5f73458881f36bb3c6b938b782344 answers_sha256=8e1f51974908c7e626e71f65238fea48edbfc3ffc5d93719357ab1672ca0ce98 unknown_commands=0
2026-12-02 11:40:12 UTC  DONE  all conditions hold
2026-12-02 12:06:54 UTC  DONE  all conditions hold
```
