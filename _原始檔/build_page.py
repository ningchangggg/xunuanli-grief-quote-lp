"""語錄卡｜悲傷，是愛的延續（2026 版，牛皮紙掀蓋盒、50 張）落地頁 v1（2026-12-07）。
跟 2027 語錄卡分開：卡面、卡背、盒子、NFC 開的專屬頁都是 2026 版（專屬頁不帶參數）。
視覺語言＝「寄給想念的人的信」：米白信紙、牛皮紙色帶（＝盒子本身的焦糖牛皮色）、郵票齒孔名牌、郵戳章（取代 2027 的 NFC 光圈章）、霧藍（卡面攝影的霧色）。
字：中文全部凝書體（不加粗、不描邊），英文小標 Helvetica 寬字距。產出 page.html，432 寬。"""
import os, html
D = os.path.dirname(os.path.abspath(__file__))
from keys import Q, KEY, MOOD, INTERP, brk, brk5



P = [  # 受眾：2 自用、2 送禮；照片＝卡背攝影（去年沒有人物實拍）
    dict(n='01', who='想念一個人', h='很想他的時候，<br>不知道可以跟誰說', img='back/28', card=28,
         s='抽一張，讓一句話<mark>替你把想念說完</mark>。'),
    dict(n='02', who='剛結束一段關係', h='分開以後，<br>還是會在半夜想起', img='back/31', card=4,
         s='允許自己難過，<mark>再慢慢放下</mark>。'),
    dict(n='03', who='想安慰朋友', h='想安慰他，<br>又怕說錯話', img='back/41', card=41,
         s='把說不出口的安慰，<mark>交給一張卡</mark>。'),
    dict(n='04', who='聖誕禮物', h='今年辛苦了，<br>想好好抱抱他', img='back/04', card=30,
         s='送一盒溫柔，<mark>陪他走進新的一年</mark>。'),
]
L = [  # 對話框、正面小卡位置（避開照片主體）
    dict(say='left:10px;top:30px;font-size:15.5px;padding:7px 12px 8px', tail='right:-8px;top:calc(50% - 7px);bottom:auto;transform:rotate(-45deg)', card='right:10px;bottom:14px;transform:rotate(4deg)', rot=-.7, pos='50% 50%'),   # 01 對話框在她頭左邊、尖角朝右指向頭（12/07 v5：不壓頭髮）
    dict(say='right:12px;top:78px', tail='left:20px', card='left:12px;top:22px;transform:rotate(-4deg)', rot=.7, pos='30% 50%'),   # 02 卡片左上天空、對話框右側往下
    dict(say='right:12px;top:112px', tail='right:52px', card='left:10px;bottom:14px;transform:rotate(-3deg)', rot=-.7, pos='50% 50%'),  # 03 卡片左下不蓋人；對話框在右、尖角指向他的頭
    dict(say='right:12px;top:14px', tail='right:40px', card='right:10px;bottom:12px;transform:rotate(3deg)', rot=.7, pos='72% 50%'),  # 04 卡片右下，不蓋手
]

def stamp(txt, size=112, rot=-8, fs=17, waves=True, fill='#FBF7F0'):
    """郵戳章：雙圈＋上下小字弧線位置的細點線＋中間文字，右側三條波浪消印線。"""
    wv = ('<svg class="wv" viewBox="0 0 70 40" width="%d" height="%d"><g fill="none" stroke="#56697B" stroke-width="1.3" opacity=".75">'
          '<path d="M0 8 q8.75 -6 17.5 0 t17.5 0 t17.5 0 t17.5 0"/><path d="M0 20 q8.75 -6 17.5 0 t17.5 0 t17.5 0 t17.5 0"/>'
          '<path d="M0 32 q8.75 -6 17.5 0 t17.5 0 t17.5 0 t17.5 0"/></g></svg>' % (size * .62, size * .36)) if waves else ''
    return (f'<div class="pm" style="width:{size}px;height:{size}px;transform:rotate({rot}deg)">{wv}'
            f'<svg viewBox="0 0 100 100" width="{size}" height="{size}"><circle cx="50" cy="50" r="47" fill="{fill}" stroke="#56697B" stroke-width="1.6"/>'
            f'<circle cx="50" cy="50" r="41" fill="none" stroke="#56697B" stroke-width=".7"/>'
            f'<circle cx="50" cy="50" r="36" fill="none" stroke="#B08458" stroke-width=".5" stroke-dasharray="1.2 2.4"/></svg>'
            f'<div class="pt" style="font-size:{fs}px">{txt}</div></div>')

def tag(no, who):
    return f'<div class="tgw"><div class="tag"><div class="ti"><small class="en">NO.{no}</small>{who}</div></div></div>'

CSS = '''
@font-face{font-family:Cream;src:url("fonts_cream.otf")}
:root{--paper:#F6F1E8;--ink:#2F2925;--text:#5A4F48;--kraft:#7A5230;--kraft2:#B08458;--tan:#EADFCD;--fog:#56697B;--fogl:#DCE3E8;--line:#E2D7C8;--card:#FFFDF8}
*{box-sizing:border-box;margin:0;padding:0}
body{width:432px;font-family:Cream,serif;color:var(--ink);-webkit-font-smoothing:antialiased;background:var(--paper)}
b,strong,h2,h3{font-weight:normal}
section{position:relative;overflow:hidden;background-color:var(--paper);background-image:repeating-linear-gradient(180deg,transparent 0 27px,rgba(176,132,88,.10) 27px 28px);padding:36px 22px 40px}
.en{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-weight:500;letter-spacing:.2em}
mark{color:inherit;background:linear-gradient(transparent 60%,rgba(86,105,123,.24) 60%);padding:0 1px}
.eb{font-size:15px;color:var(--fog);letter-spacing:.14em;text-align:center}
h2{font-size:28px;line-height:1.42;text-align:center;margin-top:8px;letter-spacing:.05em}
h2 .u{background:linear-gradient(transparent 62%,rgba(86,105,123,.24) 62%)}
.lead{font-size:14.5px;line-height:1.8;text-align:center;margin-top:12px;color:var(--text);letter-spacing:.04em}
/* 郵戳章 */
.pm{position:relative;margin:0 auto}.pm>svg:not(.wv){position:absolute;inset:0}
.pm .wv{position:absolute;left:78%;top:32%}
.pm .pt{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;line-height:1.3;text-align:center;color:var(--fog);letter-spacing:.06em}
/* 信紙卡片 panel */
.pn{position:relative;background:var(--card);border-radius:6px;padding:8px;box-shadow:0 8px 22px rgba(47,41,37,.12),0 0 0 1px rgba(176,132,88,.18)}
.pic{position:relative;background-size:cover;background-position:center;overflow:hidden;border-radius:3px}
/* 郵票齒孔名牌 */
.tgw{position:absolute;left:-10px;top:-20px;z-index:6;transform:rotate(-3deg);filter:drop-shadow(0 4px 6px rgba(47,41,37,.25))}
.tag{background:var(--kraft);padding:4px;-webkit-mask:linear-gradient(#000 0 0) content-box,radial-gradient(circle,transparent 2.1px,#000 2.5px) -4px -4px/8px 8px;-webkit-mask-composite:source-over;mask:linear-gradient(#000 0 0) content-box,radial-gradient(circle,transparent 2.1px,#000 2.5px) -4px -4px/8px 8px;mask-composite:add}
.tag .ti{color:#FBF6EF;font-size:21px;padding:3px 13px 5px;border:1px dashed rgba(251,246,239,.55);letter-spacing:.06em;white-space:nowrap}
.tag small{font-size:10px;color:#F0DDC4;margin-right:8px;vertical-align:4px;letter-spacing:.14em}
.say{position:absolute;background:var(--card);border:1.2px solid var(--ink);border-radius:16px;padding:8px 14px 9px;font-size:17.5px;line-height:1.45;z-index:4;white-space:nowrap;letter-spacing:.03em;box-shadow:0 3px 10px rgba(30,25,20,.14)}
.say:after{content:"";position:absolute;width:14px;height:14px;background:var(--card);border-right:1.2px solid var(--ink);border-bottom:1.2px solid var(--ink);bottom:-8px;transform:rotate(45deg)}
.card{position:absolute;width:168px;z-index:3;padding:2.5px;background:rgba(255,253,248,.92);border-radius:11px;box-shadow:0 6px 14px rgba(0,0,0,.35)}
.card img{display:block;width:100%}
.nar{background:var(--kraft);color:#FBF6EF;border-radius:0 0 3px 3px;margin-top:-1px;padding:12px 16px 13px;font-size:15px;line-height:1.6;letter-spacing:.04em;white-space:nowrap;position:relative}
.nar:before{content:"";position:absolute;left:6px;right:6px;top:5px;bottom:5px;border:1px dashed rgba(251,246,239,.35);border-radius:2px;pointer-events:none}
.nar mark{background:none;color:#F3DDB8;padding:0}
/* s03 */
#s03 .pm{margin-top:18px}
#s03 .pn{margin-top:40px}
#s03 .pic{height:336px;border-radius:3px 3px 0 0}
/* s04 */
#s04{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:8px 22px 40px}
#s04>div{background:var(--card);border-radius:6px;box-shadow:0 5px 14px rgba(47,41,37,.1),0 0 0 1px rgba(176,132,88,.18);text-align:center;padding:16px 4px 14px}
#s04>div:nth-child(2){background:var(--kraft);color:#FBF6EF}
#s04 .n{font-size:40px;line-height:1;color:var(--fog)}
#s04 .n.e{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;font-weight:500;font-size:30px;letter-spacing:.06em;line-height:40px}
#s04>div:nth-child(2) .n{color:#F3DDB8}
#s04 .c{font-size:13.5px;margin-top:8px;line-height:1.45;color:var(--text)}
#s04>div:nth-child(2) .c{color:#F1E6DA}
/* s05 全 50 張輪播 */
#s05 .pn{margin-top:26px;padding:16px 0 18px;background:#2F3A44;overflow:hidden;text-align:center}
#s05 .cnt{color:#BFCBD5;font-size:12px;letter-spacing:.18em}
#s05 .cnt b{font-size:22px;color:#FBF6EF;letter-spacing:.06em;margin-left:2px}#s05 .cnt span{margin-left:3px;letter-spacing:.06em}
#s05 .stage{position:relative;height:212px;margin-top:12px}
#s05 .stage img{position:absolute;display:block}
#s05 .mn{left:34px;top:2px;width:320px;filter:drop-shadow(0 10px 18px rgba(10,14,20,.55))}
#s05 .pv{left:-236px;top:24px;width:262px;filter:brightness(.5)}
#s05 .nx{left:362px;top:24px;width:262px;filter:brightness(.5)}
#s05 .kl{text-wrap:balance;color:#FBF6EF;font-size:22px;line-height:1.4;height:62px;display:flex;align-items:center;justify-content:center;letter-spacing:.04em;padding:0 20px;margin-top:2px}
#s05 .kl.l{font-size:19px}
#s05 .pb{margin:6px 34px 0;height:3px;border-radius:2px;background:rgba(251,246,239,.18);overflow:hidden}
#s05 .pb i{display:block;height:100%;background:#C9A57C}
#s05 .pm{position:absolute;right:-10px;top:-50px;margin:0;z-index:6}
/* how */
.how .hd{text-align:center}
.how .no{display:inline-block;background:var(--card);border:1.2px solid var(--fog);color:var(--fog);border-radius:20px;padding:5px 14px 5px 17px;font-size:11px}
.how h3{font-size:26px;line-height:1.42;margin-top:14px;letter-spacing:.05em}
.how p.d{font-size:14.5px;line-height:1.8;color:var(--text);margin-top:10px;letter-spacing:.04em}
.how .pn{margin-top:26px}
.how .ph{position:relative;height:462px;background-size:cover;background-position:center;border-radius:3px 3px 0 0;overflow:hidden}
.how .bar{position:relative;display:flex;align-items:center;gap:10px;background:var(--kraft);color:#fff;padding:11px 14px;border-radius:0 0 3px 3px}
.how .bar:before{content:"";position:absolute;left:5px;right:5px;top:4px;bottom:4px;border:1px dashed rgba(251,246,239,.32);pointer-events:none}
.how .bar .st{color:#F0DDC4;font-size:11.5px}
.how .bar .cn{font-size:16px;flex:1;letter-spacing:.06em}
.how .bar .ee{font-size:10px;color:#D9C2A6}
.how .sfx{position:absolute;z-index:12}
/* s06 */
#s06 .pn{margin-top:24px;padding:0}
#s06 .cap{background:var(--tan);border-radius:6px 6px 0 0;border-bottom:1px solid var(--line);height:64px;padding-top:9px;font-size:16px;line-height:1.55;text-align:center;letter-spacing:.05em}
#s06 .cap small{display:block;font-size:10.5px;color:var(--fog);letter-spacing:.18em}
#s06 .pg{position:relative;height:286px}
#s06 .side{position:absolute;left:50%;transform:translateX(-50%);top:14px;background:var(--fog);color:#FBF6EF;border-radius:16px;font-size:14px;padding:4px 16px 6px;letter-spacing:.06em;white-space:nowrap;z-index:3}
#s06 .side.bk{background:var(--kraft)}
#s06 .pim2{position:absolute;left:24px;top:54px;width:340px;filter:drop-shadow(0 8px 14px rgba(30,25,20,.3))}
#s06 .lg{display:grid;grid-template-columns:1fr 1fr;gap:12px 10px;padding:6px 16px 18px}
#s06 .lg div{display:flex;gap:8px;align-items:flex-start}
#s06 .lg div.off{opacity:.32}
#s06 .lg b{flex:none;width:20px;height:20px;border-radius:50%;background:var(--fog);color:#fff;display:flex;align-items:center;justify-content:center;font-size:11px;font-family:"Helvetica Neue",Arial,sans-serif;font-weight:500;margin-top:1px}
#s06 .lg span{font-size:15px;line-height:1.35;letter-spacing:.04em}
#s06 .lg small{display:block;font-size:12px;color:var(--text);margin-top:3px;letter-spacing:.03em}
/* s07 NFC 動態示範（手機＋專屬頁），JS F07(t) 控制 */
#nfc{background:#DAD7D2}
#nfc .bgi{position:absolute;inset:-12px;background:url(img/nfc_bg.jpg) center/cover}
#nfc .dim{position:absolute;inset:0;background:#26211D;opacity:0}
#nfc .rip{position:absolute;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;border:2px solid #F4E9D8;opacity:0;box-shadow:0 0 0 1px rgba(122,82,48,.25)}
#nfc .beep{position:absolute;left:34px;top:92px;opacity:0;z-index:5}
#nfc .pill{position:absolute;left:50%;top:12px;transform:translateX(-50%);z-index:8;background:rgba(251,247,240,.95);border:1px solid rgba(86,105,123,.45);color:var(--ink);border-radius:20px;padding:5px 14px 6px;font-size:14px;letter-spacing:.05em;white-space:nowrap;box-shadow:0 3px 10px rgba(30,25,20,.14)}
#nfc .pill b{display:inline-block;width:18px;height:18px;border-radius:50%;background:var(--fog);color:#fff;font:500 11px/18px "Helvetica Neue",Arial,sans-serif;text-align:center;margin-right:7px;vertical-align:1px}
#nfc .phone{position:absolute;left:0;top:0;width:214px;height:436px;border-radius:34px;background:#1B1B1D;padding:7px;transform-origin:50% 50%;box-shadow:0 14px 30px rgba(20,15,10,.35),inset 0 0 0 1.5px #4A4A4E;z-index:4}
#nfc .scr{position:relative;width:100%;height:100%;border-radius:27px;overflow:hidden;background:#fff}
#nfc .isl{position:absolute;left:50%;top:9px;width:62px;height:18px;margin-left:-31px;border-radius:10px;background:#000;z-index:9}
#nfc .lock{position:absolute;inset:0;background:url(img/back/09.png) 42% 50%/auto 100%;color:#fff;text-align:center;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}
#nfc .lock:before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(10,14,22,.15),rgba(10,14,22,.45))}
#nfc .lock .dt{position:relative;margin-top:44px;font-size:11px;font-weight:500;letter-spacing:.04em;opacity:.9}
#nfc .lock .tm{position:relative;font-size:58px;font-weight:300;line-height:1;margin-top:2px;letter-spacing:.01em}
#nfc .ntf{position:absolute;left:8px;right:8px;top:290px;display:flex;gap:7px;align-items:center;text-align:left;background:rgba(246,244,240,.93);color:#1d1d1f;border-radius:14px;padding:8px 9px;opacity:0;box-shadow:0 4px 14px rgba(0,0,0,.25)}
#nfc .ntf i{flex:none;width:26px;height:26px;border-radius:7px;background:#3A3A3C;display:flex;align-items:center;justify-content:center}
#nfc .ntf .t1{font-size:10.5px;font-weight:600;line-height:1.3}
#nfc .ntf .t2{font-size:9.5px;line-height:1.3;margin-top:1px;color:#3a3a3c}
#nfc .rl{position:absolute;inset:0;background-size:cover;background-position:center;z-index:7;opacity:0}
#nfc .tap{position:absolute;width:28px;height:28px;margin:-14px 0 0 -14px;border-radius:50%;background:rgba(255,255,255,.4);border:2px solid rgba(255,255,255,.95);opacity:0;z-index:8;box-shadow:0 2px 8px rgba(0,0,0,.25)}
#nfc .web{position:absolute;inset:0;background:#F7F7F5;opacity:0;font-family:"PingFang TC","Noto Sans TC","Helvetica Neue",sans-serif;color:#2a2a2a}
#nfc .url{position:absolute;left:0;right:0;top:0;height:46px;background:#fff;border-bottom:1px solid #ececec;z-index:3;text-align:center;padding-top:31px;font-size:8.5px;color:#555;font-family:"Helvetica Neue",Arial,sans-serif}
#nfc .wc{position:absolute;left:0;right:0;top:46px}
#nfc .hdr{height:30px;display:flex;align-items:center;gap:5px;padding:0 12px;font-size:11px;border-bottom:1px solid #eee;background:#fff}
#nfc .hdr i{width:10px;height:12px;border:1.2px solid #333;border-radius:1.5px;transform:skewY(-8deg)}
#nfc .srch{margin:10px 12px 0;height:24px;border:1px solid #ddd;border-radius:8px;background:#fff;font-size:9px;color:#999;padding:6px 10px}
#nfc .cardp{margin:12px 10px 0;background:#E6E6E3;border-radius:16px;padding:9px 9px 10px}
#nfc .cardp img{display:block;width:100%;border-radius:8px;opacity:0}
#nfc .itx{height:0;overflow:hidden;font-size:9.6px;line-height:1.62;margin-top:8px;padding:0 3px;text-align:center;color:#333}
#nfc .more{margin:10px 6px 0;background:#F3F3F1;border-radius:9px;text-align:center;font-size:9px;line-height:1.5;padding:6px 0;color:#555}
#nfc .more b{display:block;font-size:10px;color:#333;font-weight:600}
#nfc .guide{position:absolute;inset:46px 0 0 0;background:#fff;opacity:0;padding:10px 12px 0;z-index:2}
#nfc .gh{font-size:9px;color:#888;letter-spacing:.06em;margin-bottom:6px}
#nfc .gi{border-top:1px solid #eee;padding:7px 2px 7px;transition:none}
#nfc .gi b{display:block;font-size:12.5px;font-weight:600;color:#2a2a2a;letter-spacing:.08em}
#nfc .gi span{display:block;font-size:8.6px;line-height:1.55;color:#555;margin-top:2px;height:27px;overflow:hidden}
#nfc .gi.on{background:#F4EEE5;border-radius:8px;border-top-color:transparent}
#nfc .gi.on b{color:var(--kraft)}
/* s09 */
#s09 .pn{margin-top:24px;padding:26px 16px 14px}
#s09 .tt{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px double var(--ink);padding-bottom:9px}
#s09 .tt .a{font-size:20px;letter-spacing:.06em}#s09 .tt .b{font-size:9.5px;color:var(--fog)}
#s09 .grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 12px;padding:16px 0 18px}
#s09 .mh{display:flex;align-items:baseline;gap:7px;border-bottom:1px solid #D8CCBF;padding-bottom:5px;margin-bottom:9px;white-space:nowrap}
#s09 .mh b{font-size:19px;color:var(--kraft);letter-spacing:.04em}#s09 .mh small{font-size:8px;color:var(--fog);letter-spacing:.14em}
#s09 .md img{display:block;width:100%;filter:drop-shadow(0 4px 7px rgba(30,25,20,.3))}
#s09 .kk{text-wrap:balance;font-size:16px;line-height:1.4;height:45px;margin-top:9px;letter-spacing:.02em;display:flex;align-items:center}
#s09 .md .dt{font-size:9px;color:var(--fog);letter-spacing:.16em;margin-top:3px}
#s09 .ft{display:flex;align-items:center;height:78px;border-top:3px double var(--ink);font-size:15px;color:var(--text);letter-spacing:.05em;padding-left:4px}
#s09 .seal{position:absolute;right:58px;bottom:-14px;z-index:5}
/* s10 顧客回饋：Pinkoi 截圖 */
#s10 .sc{display:flex;align-items:center;justify-content:center;gap:10px;margin:16px 0 4px}
#s10 .sc b{font-size:30px;color:var(--kraft);letter-spacing:.02em}
#s10 .sc small{font-size:13.5px;color:var(--text);letter-spacing:.06em}
#s10 .ss{display:inline-flex;gap:1px}
#s10 .src{text-align:center;font-size:12px;color:var(--fog);letter-spacing:.08em;margin-bottom:8px}
#s10 .rv{background:#fff;border-radius:8px;margin-top:12px;overflow:hidden;box-shadow:0 6px 16px rgba(47,41,37,.08),0 0 0 1px rgba(176,132,88,.2)}
#s10 .rv img{display:block}
/* s11 */
#s11 .pn{margin-top:24px}
#s11 .pic{height:300px}
#s11 table{width:100%;border-collapse:collapse;margin-top:4px}
#s11 td{padding:11px 8px;border-top:1px dashed #D8CCBF;font-size:14px;line-height:1.55;letter-spacing:.03em;vertical-align:top}
#s11 td:first-child{width:62px;color:var(--kraft)}
#s11 tr:first-child td{border-top:none}
/* s12 */
#s12 .pic{height:470px}
#s12 .pic:after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(20,25,32,0) 45%,rgba(20,25,32,.55))}
#s12 .say{right:64px;top:136px;font-size:19px}
#s12 .say:after{right:-8px;top:calc(50% - 7px);bottom:auto;transform:rotate(-45deg)}
#s12 .cardx{position:absolute;left:16px;bottom:96px;width:206px;z-index:3;transform:rotate(-3deg);padding:2.5px;background:rgba(255,253,248,.9);border-radius:13px}
#s12 .cardx img{display:block;width:100%;filter:drop-shadow(0 10px 16px rgba(0,0,0,.45))}
#s12 .end{position:absolute;left:0;right:0;bottom:22px;z-index:4;text-align:center;color:#FBF6EF;font-size:22px;letter-spacing:.14em}
#s12 .end .en{font-size:9.5px;letter-spacing:.3em;display:block;color:#E9D9C2;margin-bottom:6px}
'''

def s03():
    h = '''<section id="s03"><div class="eb">誰適合這盒語錄卡？</div>
<h2>悲傷，是愛的延續<br><span class="u">讓一句話陪你慢慢走</span></h2>''' + stamp('因為愛過<br>所以想念', 118, -6, 17)
    for x, l in zip(P, L):
        h += f'''<div class="pn" style="transform:rotate({l['rot']}deg)">{tag(x['n'], x['who'])}
<div class="pic" style="background-image:url(img/{x['img']}.png);background-position:{l['pos']}">
<div class="say" style="{l['say']}" data-t="{l['tail']}">{x['h']}</div>
<div class="card" style="{l['card']}"><img src="img/front/{x['card']:02d}.png"></div></div>
<div class="nar">{x['s']}</div></div>'''
    return h + '</section>'

def s04():
    return '''<section id="s04"><div><div class="n">50</div><div class="c">張中英雙語<br>語錄卡</div></div>
<div><div class="n">50</div><div class="c">幅攝影<br>卡背</div></div>
<div><div class="n e">NFC</div><div class="c">碰一下<br>打開延伸解讀</div></div></section>'''

def s05():
    return f'''<section id="s05"><div class="eb">50 張，50 句想說的話</div>
<h2>說不出口的那句，<br><span class="u">這裡有人替你說了</span></h2>
<div class="lead">有寫給想念的你，也有寫給要往前走的你，<br>每一張都是一句中英雙語語錄。</div>
<div style="position:relative"><div class="pn car"><div class="cnt en">NO.<b>01</b><span>／50</span></div>
<div class="stage"><img class="pv" src="img/front/50.png"><img class="nx" src="img/front/02.png"><img class="mn" src="img/front/01.png"></div>
<div class="kl">{brk5(1)}</div><div class="pb"><i style="width:2%"></i></div></div>{stamp('50 張<br>不重複', 92, 8, 15, False)}</div></section>'''

def how(n, sid, h, d, inner, cn, ee, sfx, sfx_pos, no=None):
    return f'''<section id="{sid}" class="how"><div class="hd"><span class="no en">{no or f"HOW TO USE {n:02d}"}</span>
<h3>{h}</h3><p class="d">{d}</p></div>
<div class="pn">{inner}
<div class="sfx" style="{sfx_pos}">{sfx}</div>
<div class="bar"><span class="st en">{"STEP %02d" % n if n else "REAL SHOT"}</span><span class="cn">{cn}</span><span class="ee en">{ee}</span></div></div></section>'''

def clip(c):
    return f'<div class="ph" data-clip="{c}" style="background-image:url(gif/clips/{c}/001.jpg)"></div>'

def s06():
    lg = [('1', '中文語錄', '一句話，說進心裡'), ('2', '英文對照', '同一句話，兩種語感'),
          ('3', '攝影卡背', '翻過來是一整幅攝影'), ('4', '圓角卡片', '拿在手上剛剛好')]
    lgh = ''.join(f'<div data-k="{k}"><b>{k}</b><span>{a}<small>{b}</small></span></div>' for k, a, b in lg)
    return f'''<section id="s06"><div class="eb">一張卡片有什麼？</div>
<h2>正面一句話，<br><span class="u">背面一整幅風景</span></h2>
<div class="pn"><div class="cap"><small class="en">NO.28</small><span>{KEY[28]}</span></div>
<div class="pg"><div class="side">正面｜中英雙語語錄</div><img class="pim2" src="img/front/28.png"></div>
<div class="lg">{lgh}</div></div></section>'''

GUIDE = ['感情', '事業', '財運', '健康', '家庭']
GUIDE_TX = {  # 第 28 張「看更多指引」頁各段開頭（12/07 專屬頁 /guidance/28 原文）
    '感情': '感情上，風象的暗示是溝通與距離感的調和。你需要用溫柔的語氣、清晰的邏輯以及真誠的傾聽去打破誤解。',
    '事業': '事業層面，風象暗示你需要調整策略、打破固有模式，尋找更高效的工作方式。',
    '財運': '財運方面，風象指向變動中的機會與調整成本結構的需要。現階段宜保持穩健的財務習慣。',
    '健康': '健康方面，風象的訊息是注意身心的平衡，避免過度勞累與分心。',
    '家庭': '家庭層面，風帶來的是理解與互助的氣氛。家人之間的溝通需要更透明。',
}

def nfc_stage():
    rip = ''.join('<i class="rip"></i>' for _ in range(3))
    gi = ''.join(f'<div class="gi"><b>{g}</b><span>{GUIDE_TX[g]}</span></div>' for g in GUIDE)
    nfc_ic = ('<svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round">'
              '<path d="M7 6.5a5 5 0 0 1 0 7"/><path d="M10 4a8.5 8.5 0 0 1 0 12"/><path d="M13 1.8a11.5 11.5 0 0 1 0 16.4"/><circle cx="4.3" cy="10" r="1.2" fill="#fff"/></svg>')
    return f'''<div class="ph" id="nfc"><div class="rl"></div><div class="bgi"></div><div class="dim"></div>{rip}
<div class="beep">{stamp('嗶～', 70, -8, 18, False)}</div>
<div class="pill"><b>1</b><span>手機碰一下收藏盒</span></div>
<div class="phone"><div class="scr"><div class="isl"></div>
<div class="lock"><div class="dt">12月7日 星期一</div><div class="tm">22:15</div>
<div class="ntf"><i>{nfc_ic}</i><div><div class="t1">偵測到 NFC 標籤</div><div class="t2">打開「daily-quotes-calendar.com」連結</div></div></div></div>
<div class="web"><div class="url">app.daily-quotes-calendar.com</div>
<div class="wc"><div class="hdr"><i></i>煦暖曆</div><div class="srch">搜尋語錄卡…</div>
<div class="cardp"><img src="img/front/28.png"><div class="itx">{html.escape(INTERP[28])}</div>
<div class="more"><b>看更多指引</b>感情、事業、財運、健康、家庭</div></div></div>
<div class="guide"><div class="gh">第 28 張・看更多指引</div>{gi}</div></div>
</div></div><i class="tap"></i></div>'''

def s09():
    cell = ''.join(f'<div class="md"><div class="mh"><b>{a}</b><small class="en">{e}</small></div>'
                   f'<img src="img/front/{g[0]:02d}.png"><div class="kk"><span>{brk(g[0])}</span></div><div class="dt en">NO.{g[0]:02d}</div></div>' for a, e, g in MOOD)
    return f'''<section id="s09" style="padding-bottom:46px"><div class="eb">想念・分開・難過・往前走</div>
<h2>今天這一句，<br><span class="u">想說給誰聽？</span></h2>
<div class="pn"><div class="tt"><span class="a">悲傷，是愛的延續</span><span class="b en">QUOTE CARDS</span></div>
<div class="grid">{cell}</div><div class="ft">一盒 50 張</div><div class="seal">{stamp('愛的<br>延續', 96, -10, 17)}</div></div></section>'''

# 10 顧客回饋用的星星（評價本身是 img/pk 的 Pinkoi 截圖，35 則原文在 pinkoi_reviews_x3uiK8WZ_1207.json）
STAR = '<svg width="13" height="13" viewBox="0 0 24 24"><path d="M12 2.6l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.4l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z" fill="#B08458"/></svg>'

def s10():
    """10 顧客回饋：Pinkoi x3uiK8WZ 評價原圖截圖（12/07 用阿寧的 Chrome 截，評價列表放大 2 倍再截）。
    只挑 Pinkoi 已遮姓名、照片只有牛皮紙盒和卡、沒寫出貨速度或聖誕前到貨的。截圖依原寬等比放，字大小一致。"""
    from PIL import Image
    ks = ['cai', 'xin', 'huang', 'H', 'chen', 'Sy', 'Ce']
    W = 796
    cards = ''.join(f'<div class="rv"><img src="img/pk/{k}.png" style="width:{Image.open(f"{D}/img/pk/{k}.png").width / W * 100:.2f}%"></div>' for k in ks)
    return ('<section id="s10"><div class="eb">REVIEWS</div>'
            '<h2>經營七年，<br><span class="u">來自真實使用者的心聲</span></h2>'
            f'<div class="sc"><b class="en">5.0</b><span class="ss">{STAR * 5}</span><small>Pinkoi 35 則評價</small></div>'
            '<div class="src">以下為 Pinkoi 商品頁評價截圖</div>'
            + cards + '</section>')

def s11():
    rows = [('張數', '50 張，每張一句中英雙語語錄'), ('卡背', '每張背面都是一幅攝影'),
            ('收藏盒', '牛皮色掀蓋盒，打開就能抽卡'), ('NFC', '手機碰一下收藏盒，<br>打開專屬內容頁與延伸解讀'),
            ('外盒', '10.4 × 6.8 × 6 公分'), ('重量', '250 g')]
    tr = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return f'''<section id="s11"><div class="eb">規格</div>
<h2>一盒 50 張，<br><span class="u">收進牛皮色的盒子裡</span></h2>
<div class="pn"><div class="pic" style="background-image:url(img/s11.jpg)"></div><table>{tr}</table></div></section>'''

def s12():
    return '''<section id="s12" style="padding-bottom:48px"><div class="pn"><div class="pic" style="background-image:url(img/back/07.png);background-position:67% 50%">
<div class="say" data-t="">想念的時候，<br>它一直都在</div>
<div class="cardx"><img src="img/front/28.png"></div>
<div class="end"><span class="en">LOVE, CONTINUED</span>因為愛過，所以想念</div></div></div></section>'''

JS = r'''<script>
document.querySelectorAll('.say[data-t]').forEach((e,i)=>{if(!e.dataset.t)return;const c='t'+i;e.classList.add(c);const s=document.createElement('style');s.textContent=`.${c}:after{${e.dataset.t}}`;document.head.appendChild(s)});
/* s07 NFC 動態：F07(t) 決定每個元素的狀態，t 秒，一輪 T07 秒 */
const T07=12.4;
function F07(t){
 const R=document.getElementById('nfc');if(!R)return;const $=s=>R.querySelector(s),$$=s=>R.querySelectorAll(s);
 const cl=(x)=>Math.max(0,Math.min(1,x)),seg=(a,b)=>cl((t-a)/(b-a)),ez=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,lp=(a,b,k)=>a+(b-a)*k;
 // 手機位置（中心點）：進場 → 碰盒蓋 → 抬起放大置中 → 結尾淡出
 const cx=206,cy=262; // 盒蓋上緣碰點（舞台座標）
 let X,Y,s,r,op=1;
 const k1=ez(seg(0,.9)),k2=ez(seg(.9,1.35)),k3=ez(seg(2.6,3.4));
 if(t<.9){X=lp(440,232,k1);Y=lp(-40,140,k1);s=.5;r=lp(18,10,k1)}
 else if(t<2.6){X=lp(232,218,k2);Y=lp(140,158,k2);s=.5;r=lp(10,7,k2)}
 else{X=lp(218,186,k3);Y=lp(158,250,k3);s=lp(.5,.92,k3);r=lp(7,0,k3)}
 if(t>11.6){op=1-seg(11.6,12.2)}
 const ph=$('.phone');ph.style.transform=`translate(${X-107}px,${Y-218}px) rotate(${r}deg) scale(${s})`;ph.style.opacity=op;
 // 背景：放大時變暗、輕微模糊
 const kd=seg(2.6,3.4)*(1-seg(11.6,12.2));$('.dim').style.opacity=.42*kd;$('.bgi').style.filter=`blur(${4*kd}px)`;
 // 感應波紋
 $$('.rip').forEach((e,i)=>{const a=1.3+i*.22,q=seg(a,a+.9);e.style.left=cx+'px';e.style.top=cy+'px';e.style.opacity=q>0&&q<1?(1-q)*.95:0;e.style.transform=`scale(${1+q*3.2})`});
 const bp=$('.beep');const kb=seg(1.35,1.6);bp.style.opacity=kb*(1-seg(2.5,2.8));bp.style.transform=`scale(${lp(.6,1,ez(kb))})`;
 // 鎖定畫面通知
 const n=$('.ntf');const kn=ez(seg(1.6,2.1));n.style.opacity=kn;n.style.transform=`translateY(${lp(-18,0,kn)}px)`;
 // 網頁
 const kw=seg(3.9,4.3);$('.web').style.opacity=kw;$('.lock').style.opacity=1-kw;
 const im=$('.cardp img');const ki=ez(seg(4.3,4.8));im.style.opacity=ki;im.style.transform=`translateY(${lp(14,0,ki)}px)`;
 const tx=$('.itx');const kx=seg(4.8,7.0);tx.style.height=(kx*188).toFixed(1)+'px';
 const ks=ez(seg(7.0,7.7));$('.wc').style.transform=`translateY(${-ks*150}px)`;
 const g=$('.guide');const kg=ez(seg(8.2,8.6));g.style.opacity=kg;g.style.transform=`translateX(${lp(30,0,kg)}px)`;
 $$('.gi').forEach((e,i)=>{const a=8.7+i*.5;e.classList.toggle('on',t>=a&&t<a+.5||(i==4&&t>=a&&t<11.6))});
 // 點通知、點「看更多指引」：位置直接量元素
 const tp=$('.tap'),RR=R.getBoundingClientRect(),at=e=>{const b=e.getBoundingClientRect();return[b.left+b.width*.82-RR.left,(b.top+b.bottom)/2-RR.top]};
 const kt=seg(3.45,3.95),kt2=seg(7.75,8.2);let q=0,pt=null;
 if(kt>0&&kt<1){q=kt;pt=at($('.ntf'))}else if(kt2>0&&kt2<1){q=kt2;pt=at($('.more'))}
 if(pt){tp.style.opacity=Math.sin(q*Math.PI);tp.style.transform=`scale(${lp(.6,1.1,q)})`;tp.style.left=pt[0]+'px';tp.style.top=pt[1]+'px'}else tp.style.opacity=0;
 // 步驟膠囊
 const st=window.__PILL||(t<1.6?[1,'手機碰一下收藏盒']:t<3.9?[2,'跳出通知，點一下']:t<8.2?[3,'今天的語錄＋延伸解讀']:[4,'看更多指引：感情、事業⋯']);
 const p=$('.pill');p.querySelector('b').textContent=st[0];p.querySelector('span').textContent=st[1];
 const kp=t<.25?seg(0,.25):1-seg(11.6,12.2);p.style.opacity=kp;
}
window.F07=F07;
if(!window.__REC){let t0=performance.now();const loop=n=>{F07(((n-t0)/1000)%T07);requestAnimationFrame(loop)};requestAnimationFrame(loop)}
else F07(0);
</script>'''

def build():
    body = (s03() + s04() + s05()
        + how(1, 's05a', '掀開收藏盒，<br>抽一張', '不用挑，抽到哪一句，<br>就是今天想對你說的話。', clip('q_open'), '抽一張', 'DRAW', stamp('今天的<br>語錄', 84, -8, 15, False), 'right:-12px;top:-30px')
        + s06()
        + how(2, 's07', '手機碰一下收藏盒，<br>今天的語錄跳出來', '每碰一次抽一張新的，<br>還附一段寫給你的延伸解讀。', nfc_stage(), '碰一下', 'NFC', stamp('嗶～', 84, 8, 19, False), 'left:-12px;top:-30px')
        + how(3, 's08', '一張一張翻，<br>挑一句送給他', '抽到特別有感的那張，<br>就送給剛好需要它的人。', clip('q_flip'), '送一句', 'SHARE', stamp('送你', 84, 6, 19, False), 'right:-12px;top:-30px')
        + s09() + s10() + s11() + s12())
    page = (f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=432">'
            f'<title>悲傷是愛的延續 落地頁</title><style>{CSS}</style></head><body>{body}{JS}</body></html>')
    open(f'{D}/page.html', 'w', encoding='utf-8').write(page)
    print('ok')

if __name__ == '__main__':
    build()
