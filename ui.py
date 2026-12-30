"""Visual styling only. No app logic lives here."""
import base64
import html
import streamlit as st

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@600;800&family=Figtree:wght@400;600&display=swap');
.stApp{isolation:isolate;background:#070b1c;font-family:Figtree,sans-serif}
h1,h2,h3,h4,h5{font-family:Sora,sans-serif!important}
[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{background:rgba(14,20,46,.82);backdrop-filter:blur(16px);border-right:1px solid #7c5cff44}
[data-testid="stBottom"]>div,[data-testid="stBottomBlockContainer"]{background:transparent}
.sa-bg{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}
.sa-bg b{position:absolute;width:55vmax;height:55vmax;border-radius:50%;filter:blur(80px);opacity:.32;animation:drift 18s ease-in-out infinite alternate}
.sa-bg b:nth-child(1){background:#6d3dff;top:-20vmax;left:-10vmax}
.sa-bg b:nth-child(2){background:#00c2d1;bottom:-25vmax;right:-15vmax;animation-delay:-6s}
.sa-bg b:nth-child(3){background:#ff3d9a;top:30%;left:45%;opacity:.17;animation-duration:25s}
.sa-bg s{position:absolute;inset:-60px;background-image:linear-gradient(#8ea2ff14 1px,transparent 1px),linear-gradient(90deg,#8ea2ff14 1px,transparent 1px);background-size:60px 60px;animation:grid 8s linear infinite}
.sa-bg i{position:absolute;bottom:-12px;width:5px;height:5px;border-radius:50%;background:#7df9ff;box-shadow:0 0 12px #7df9ff;animation:rise linear infinite}
.hero{position:relative;overflow:hidden;padding:26px;border-radius:24px;margin-bottom:16px;border:1px solid #ffffff2e;background:linear-gradient(120deg,#241a66,#4b2fc9,#087f9c,#241a66);background-size:300% 300%;animation:flow 12s ease infinite;box-shadow:0 18px 50px #4b2fc966}
.hero h1{color:#fff;font-size:2.2rem;margin:0;padding:0}
.hero p{color:#dfe6ff;margin:6px 0 20px}
.orb{position:absolute;right:28px;top:20px;width:76px;height:76px;display:grid;place-items:center;font-size:2rem;animation:float 4s ease-in-out infinite}
.orb:before,.orb:after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid transparent;border-top-color:#7df9ff;border-bottom-color:#ff7ac3;animation:spin 4s linear infinite}
.orb:after{inset:9px;animation-direction:reverse;animation-duration:2.5s}
.gate{position:relative;display:flex;justify-content:space-between;gap:6px}
.gate:before{content:"";position:absolute;left:8%;right:8%;top:8px;height:2px;background:#ffffff40}
.gate span{position:relative;flex:1;text-align:center;font-size:.78rem;color:#fff}
.gate span:before{content:"";display:block;width:18px;height:18px;margin:0 auto 6px;border-radius:50%;background:#151a4a;border:2px solid #fff8;animation:lit 5s infinite;animation-delay:calc(var(--n)*1s)}
.gate em{position:absolute;top:4px;width:10px;height:10px;border-radius:50%;background:#7df9ff;box-shadow:0 0 16px 4px #7df9ff;animation:travel 5s linear infinite}
[data-testid="stChatMessage"],[data-testid="stMetric"],[class*="st-key-card"]{background:rgba(20,28,62,.7);border:1px solid #8ea2ff33;border-radius:18px;backdrop-filter:blur(10px);transition:transform .2s,box-shadow .2s,border-color .2s}
[data-testid="stChatMessage"]{padding:14px 16px;animation:in .45s ease both}
[data-testid="stMetric"]{padding:10px 14px}
[data-testid="stMetric"]:hover{transform:translateY(-3px);border-color:#7df9ff;box-shadow:0 8px 24px #00c2d133}
[class*="st-key-card"]{padding:14px;animation:pulse 2s ease-in-out infinite}
[data-testid="stAlert"]{animation:in .4s ease both}
.stButton button,.stDownloadButton button{position:relative;overflow:hidden;border-radius:14px;transition:transform .15s,box-shadow .15s}
.stButton button:after{content:"";position:absolute;top:0;left:-80%;width:50%;height:100%;background:linear-gradient(90deg,transparent,#ffffff40,transparent);transform:skewX(-20deg);transition:left .5s}
.stButton button:hover:not(:disabled){transform:translateY(-2px);box-shadow:0 8px 22px #7c5cff66}
.stButton button:hover:after{left:130%}
.stButton button[kind="primary"]{background:linear-gradient(90deg,#6d3dff,#0891b2);border:0;color:#fff}
@keyframes drift{to{transform:translate(12vmax,9vmax) scale(1.25)}}
@keyframes grid{to{transform:translate(60px,60px)}}
@keyframes rise{to{transform:translateY(-110vh);opacity:0}}
@keyframes flow{50%{background-position:100% 50%}}
@keyframes float{50%{transform:translateY(-8px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes travel{from{left:8%}to{left:92%}}
@keyframes lit{0%,15%{background:#7df9ff;box-shadow:0 0 18px #7df9ff}30%,100%{background:#151a4a;box-shadow:none}}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
@keyframes pulse{50%{box-shadow:0 0 28px #ffb02066;border-color:#ffb020}}
@media(max-width:640px){.orb{display:none}.gate span{font-size:.65rem}.hero{padding:18px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.sa-bg i,.gate em{display:none}}
[data-testid="stSidebar"]{background:radial-gradient(circle at 30% 30%,#6d3dff66,transparent 60%),radial-gradient(circle at 70% 70%,#00c2d155,transparent 60%),linear-gradient(#8ea2ff12 1px,transparent 1px),linear-gradient(90deg,#8ea2ff12 1px,transparent 1px),#0b1130!important;background-size:220% 220%,240% 240%,40px 40px,40px 40px,auto!important;animation:side 9s ease-in-out infinite alternate}
.logo{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.logo img{width:52px;height:58px;filter:drop-shadow(0 0 10px #7df9ff88);animation:float 4s ease-in-out infinite}
.logo strong{display:block;font:800 1.75rem/1.1 Sora,sans-serif;color:#fff;letter-spacing:-.02em}
.logo small{color:#aab6e8;font-size:.78rem}
.status{display:inline-flex;align-items:center;gap:8px;padding:4px 12px;border-radius:99px;border:1px solid #8ea2ff44;background:#ffffff0d;font-size:.82rem;color:#eef1ff;margin-bottom:8px}
.status i{width:8px;height:8px;border-radius:50%;background:#39e58c;box-shadow:0 0 10px #39e58c}
.status.off i{background:#ffb020;box-shadow:0 0 10px #ffb020}
/* Fields rest small and grow on hover or focus. Shrinking waits .5s so a click on a button below still lands. */
:is([data-testid="stSidebar"],[role="dialog"]) .stTextArea textarea{height:46px!important;min-height:46px!important;resize:none;transition:height .2s ease-out .5s,min-height .2s ease-out .5s}
:is([data-testid="stSidebar"],[role="dialog"]) .stTextArea:is(:hover,:focus-within) textarea{height:170px!important;min-height:170px!important;transition-delay:0s}
:is([data-testid="stSidebar"],[role="dialog"]) .stTextArea div{height:auto!important;min-height:0!important}
:is([data-testid="stSidebar"],[role="dialog"]) .stTextInput{width:80%!important;transition:width .2s ease-out .5s}
:is([data-testid="stSidebar"],[role="dialog"]) .stTextInput:is(:hover,:focus-within){width:100%!important;transition-delay:0s}
[data-testid="stChatInput"]{width:80%!important;transition:width .2s ease-out .5s}
[data-testid="stChatInput"]:is(:hover,:focus-within){width:100%!important;transition-delay:0s}
[data-testid="stChatInput"]>div{padding-left:48px}
.st-key-dots{position:fixed;bottom:65px;left:max(22px,calc(50vw - 346px));width:auto!important;z-index:1000}
.st-key-dots button{width:40px;height:40px;min-height:40px;padding:0;border-radius:50%;background:linear-gradient(135deg,#6d3dff,#0891b2);border:0;color:#fff;font-size:1.3rem;box-shadow:0 0 14px #7c5cff99}
[role="dialog"]{background:radial-gradient(circle at 20% 20%,#6d3dff44,transparent 55%),radial-gradient(circle at 85% 80%,#00c2d133,transparent 55%),#0d1433!important;border:1px solid #8ea2ff44;border-radius:22px!important}
@keyframes side{to{background-position:100% 80%,0% 20%,40px 40px,40px 40px,0 0}}
[data-testid="stChatMessage"] [data-testid="stExpander"] pre{max-height:260px;overflow:auto}
/* full-screen layout */
html{font-size:18px}
[data-testid="stMainBlockContainer"],.block-container,[data-testid="stBottomBlockContainer"]{max-width:100%!important;padding-left:3vw!important;padding-right:3vw!important}
[data-testid="stChatInput"],[data-testid="stChatInput"]:is(:hover,:focus-within){width:100%!important}
.st-key-dots{left:calc(3vw + 8px);bottom:calc(3.5rem + 12px)}
.hero{padding:32px 40px}
.hero h1{font-size:2.6rem}
.gate span{font-size:.9rem}
/* database: solid, highlighted panel */
.st-key-dbpanel{background:#111a3d;border:2px solid #7df9ff;border-radius:22px;padding:28px;box-shadow:0 0 32px #00c2d155,0 18px 50px #000a}
.st-key-dbpanel h3,.st-key-dbpanel h5{color:#fff}
.st-key-dbpanel h5{border-left:5px solid #7df9ff;padding:4px 12px;margin-top:14px}
.st-key-dbpanel p{color:#dfe6ff}
.st-key-dbpanel [data-testid="stForm"]{max-width:560px;background:#0b1130;border:1px solid #7c5cff;border-radius:16px}
.sa-table{overflow:auto;max-height:420px;margin-bottom:12px;border:1px solid #7c5cff;border-radius:12px;background:#0b1130}
.sa-table table{width:100%;margin:0;border-collapse:collapse;font-size:.82rem;color:#eef1ff}
.sa-table th{position:sticky;top:0;background:#3b2a9e;color:#fff;text-align:left;white-space:nowrap}
.sa-table th,.sa-table td{padding:10px 12px;border:1px solid #8ea2ff33;vertical-align:top}
.sa-table tbody tr:nth-child(even){background:#16204a}
.sa-table tbody tr:hover{background:#243272}
</style>"""


def apply():
    dots = "".join(f'<i style="left:{(n * 37) % 100}%;animation-duration:{9 + n % 7}s;animation-delay:-{n}s"></i>'
                   for n in range(18))
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(f'<div class="sa-bg"><s></s><b></b><b></b><b></b>{dots}</div>', unsafe_allow_html=True)


def hero(title, subtitle):
    steps = ["Filter", "AI review", "Policy check", "Your approval", "Audit log"]
    gate = "".join(f'<span style="--n:{n}">{s}</span>' for n, s in enumerate(steps))
    if title == "Trustworthy AI Office Assistant":   # app.py has no AI review layer
        gate = "".join(f'<span style="--n:{n}">{s}</span>' for n, s in
                       enumerate(["Read email", "AI proposes", "Policy check", "Your approval", "Audit log"]))
    st.markdown(f'<div class="hero"><div class="orb">🛡️</div><h1>{title}</h1><p>{subtitle}</p>'
                f'<div class="gate"><em></em>{gate}</div></div>', unsafe_allow_html=True)


def table(rows):
    """A plain HTML table: st.dataframe needs NumPy, which some Windows PCs block."""
    if not rows:
        return
    cell = lambda v: html.escape(" ".join(str(v).split()))   # email text can never become HTML
    head = "".join(f"<th>{cell(k)}</th>" for k in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{cell(v)}</td>" for v in r.values()) + "</tr>" for r in rows)
    st.markdown(f'<div class="sa-table"><table>'
                f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>", unsafe_allow_html=True)


# Metallic shield: chrome rim, deep glass face, lock and a light reflection
SHIELD = (
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 224"><defs>'
 '<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffffff"/><stop offset=".25" stop-color="#8d97b8"/>'
 '<stop offset=".5" stop-color="#eef2ff"/><stop offset=".75" stop-color="#5a6390"/><stop offset="1" stop-color="#cfd6f5"/></linearGradient>'
 '<radialGradient id="face" cx=".35" cy=".25" r=".95"><stop stop-color="#8b7bff"/><stop offset=".45" stop-color="#3b2aa8"/>'
 '<stop offset="1" stop-color="#0b0a2a"/></radialGradient>'
 '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffffff"/><stop offset=".55" stop-color="#b9c4ea"/>'
 '<stop offset="1" stop-color="#6e79a8"/></linearGradient>'
 '<linearGradient id="shine" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".55"/>'
 '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
 '<path d="M100 4 188 36v70c0 56-37 94-88 114C49 200 12 162 12 106V36z" fill="url(#rim)"/>'
 '<path d="M100 18 175 46v60c0 47-30 80-75 99-45-19-75-52-75-99V46z" fill="#161240"/>'
 '<path d="M100 25 169 51v55c0 43-27 73-69 92-42-19-69-49-69-92V51z" fill="url(#face)" stroke="#7df9ff" stroke-width="2"/>'
 '<path d="M72 104V84a28 28 0 0 1 56 0v20" fill="none" stroke="url(#steel)" stroke-width="12" stroke-linecap="round"/>'
 '<rect x="60" y="100" width="80" height="62" rx="12" fill="url(#steel)"/>'
 '<circle cx="100" cy="126" r="10" fill="#1c1654"/><path d="M95 130h10l4 18H91z" fill="#1c1654"/>'
 '<path d="M100 25 169 51v30C130 70 70 92 31 122V51z" fill="url(#shine)"/></svg>')


def logo_src():
    return "data:image/svg+xml;base64," + base64.b64encode(SHIELD.encode()).decode()


def brand(connected):
    """Sidebar logo and model status."""
    src = logo_src()
    status = '<div class="status"><i></i>LLM Connected</div>' if connected else '<div class="status off"><i></i>Offline mode</div>'
    st.markdown(f'<div class="logo"><img src="{src}" alt=""><div><strong>SafeAgent</strong>'
                f'<small>Checks before it acts</small></div></div>{status}', unsafe_allow_html=True)


NEBULA = """<style>
.sa-bg{display:none}
.stApp{background:#0a0b16;color:#eef0ff}
[data-testid="stHeader"]{background:transparent}
/* left sidebar */
[data-testid="stSidebar"]{background:#0c0d1a!important;animation:none!important;border-right:1px solid #ffffff0f;min-width:290px}
[data-testid="stSidebar"] *{color:#e6e8fb}
[data-testid="stSidebar"] .stButton button{justify-content:flex-start;background:transparent;border:0;box-shadow:none}
[data-testid="stSidebar"] .stButton button>div{justify-content:flex-start}
[data-testid="stSidebar"] .stButton button:hover{background:#ffffff0d;transform:none}
[data-testid="stSidebar"] .stButton button[kind="primary"]{background:linear-gradient(90deg,#4a1d8f,#31135f);padding:.8rem 1rem}
.side-label{color:#8b8fb0!important;font-size:.8rem;margin:14px 0 2px;border-bottom:1px solid #ffffff14;padding-bottom:6px}
.side-card{background:linear-gradient(160deg,#181b33,#11132a);border:1px solid #ffffff1c;border-radius:18px;padding:14px 16px;font-size:.82rem;margin-top:14px}
.side-card b{display:block;font-size:.95rem;margin-bottom:4px}
/* rounded main panel */
[data-testid="stMain"]{margin:12px 12px 12px 6px;border-radius:26px;border:1px solid #ffffff17;
 background:radial-gradient(ellipse at 35% 8%,#5b3a6e55,transparent 45%),radial-gradient(ellipse at 75% 45%,#0f3b5c66,transparent 50%),radial-gradient(ellipse at 30% 60%,#31135f55,transparent 50%),#0f1020}
.pill{display:inline-block;padding:7px 18px;border-radius:99px;background:#ffffff0f;border:1px solid #ffffff22;font-size:.85rem}
.st-key-topmenu{align-items:flex-end}
.st-key-topmenu button{border-radius:50%;width:42px;height:42px;padding:0;background:#ffffff0f;border:1px solid #ffffff22}
/* welcome */
.welcome{text-align:center;margin:4vh 0 26px}
.welcome .ball{width:84px;height:84px;margin:0 auto 20px;border-radius:50%;display:grid;place-items:center;font-size:2rem;
 background:radial-gradient(circle at 32% 28%,#f6c1ff,#a83fd0 35%,#4a1d8f 65%,#140b33);box-shadow:0 0 45px #a855f788;animation:float 4s ease-in-out infinite}
.welcome h1{color:#fff;font-size:2.7rem;font-weight:600;margin:0}
.welcome p{color:#b9bcda;margin:10px 0}
.welcome small{color:#8f93b8}
[class*="st-key-tile"] button{height:100%;min-height:120px;justify-content:flex-start;align-items:flex-start;text-align:left;padding:18px;border-radius:20px;
 background:linear-gradient(160deg,#2a2247aa,#171a33aa);border:1px solid #c4b5fd33;color:#eef0ff}
[class*="st-key-tile"] button>div{justify-content:flex-start;text-align:left}
[class*="st-key-tile"] button p{text-align:left}
[class*="st-key-tile"] button:hover{border-color:#a855f7;color:#fff}
/* message box with tool chips */
[data-testid="stBottom"]>div{background:transparent!important}
/* solid, blurred backdrop so scrolled messages never show or overlap through the fixed bar */
[data-testid="stBottomBlockContainer"]{
 background:linear-gradient(180deg,transparent,#0f1020cc 22px,#0f1020 46px)!important;
 backdrop-filter:blur(10px);padding-bottom:28px!important}
.st-key-composer{background:#1c1f33;border:1px solid #ffffff26;border-radius:26px;padding:12px 16px;box-shadow:0 14px 40px #0008;position:relative;z-index:1}
.st-key-docbar{background:#1c1f33;border:1px solid #ffffff26;border-radius:18px;padding:8px 14px;margin-bottom:8px;position:relative;z-index:1}
.st-key-docbar .stCaption{margin-bottom:0}
.st-key-composer [data-testid="stChatInput"]>div,.st-key-composer [data-testid="stChatInput"] div[data-baseweb]{background:transparent!important;border:0!important;box-shadow:none}
.st-key-composer [data-testid="stChatInput"]>div{padding-left:4px}
.st-key-composer textarea{color:#eef0ff!important;min-height:56px}
.st-key-composer textarea::placeholder{color:#8b8fb0}
.st-key-composer .stButton button{border-radius:99px;background:#ffffff0d;border:1px solid #ffffff1f;color:#dfe1f7;padding:.3rem 1rem;min-height:36px}
[role="dialog"]{color:#eef0ff}
@media(max-width:900px){.welcome h1{font-size:1.9rem}[data-testid="stMain"]{margin:0;border-radius:0}}
/* fit one screen */
[data-testid="stMainBlockContainer"]{padding-top:2.6rem!important;padding-bottom:1rem!important}
.welcome{margin:0 0 14px}
.welcome .ball{width:68px;height:68px;margin-bottom:10px;font-size:1.7rem}
.welcome h1{font-size:2.3rem;padding:0}
.welcome p{margin:6px 0 2px}
[class*="st-key-tile"] button{min-height:96px;padding:14px}
[data-testid="stBottomBlockContainer"]{padding-bottom:18px!important;padding-top:6px!important}
.st-key-composer{padding:8px 14px;gap:.4rem}
.st-key-composer textarea{min-height:36px}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:.35rem}
[data-testid="stSidebarHeader"]{height:2.5rem;margin-bottom:0}
[data-testid="stSidebar"] [data-testid="stPopover"] button{background:transparent;border:0}
.side-card{margin-top:6px;padding:10px 14px}
.status{margin-bottom:22px}
.side-label{margin:10px 0 8px;line-height:2.2}
/* moving background */
.sa-bg{display:block}
.sa-bg b{opacity:.26}
.sa-bg b:nth-child(3){opacity:.14}
.sa-bg s{opacity:.45}
[data-testid="stMain"]{background:linear-gradient(120deg,#0f102099,#1b133d80,#0b223c80,#0f102099)!important;background-size:300% 300%!important;animation:flow 18s ease-in-out infinite}
.sa-bg i{width:3px;height:3px;background:#fff;box-shadow:0 0 8px #a5b4fc}
.sa-bg i:nth-of-type(3n){width:5px;height:5px;background:#7df9ff}
/* turning shield with orbit rings */
.orbit{position:relative;width:150px;height:116px;margin:0 auto 8px;perspective:600px}
.orbit img{position:absolute;left:31px;top:7px;width:88px;height:99px;animation:turn 7s linear infinite;filter:drop-shadow(0 0 18px #8b5cf6cc)}
.orbit u{position:absolute;left:0;top:13px;width:150px;height:90px;border-radius:50%;border:1.5px solid #a78bfa66;transform:rotate(-14deg)}
.orbit u:after{content:"";position:absolute;width:9px;height:9px;border-radius:50%;background:#7df9ff;box-shadow:0 0 14px 3px #7df9ff;offset-path:ellipse(50% 50% at 50% 50%);animation:orbit 5s linear infinite}
.orbit u+u{transform:rotate(18deg);border-color:#22d3ee55}
.orbit u+u:after{background:#f0abfc;box-shadow:0 0 14px 3px #f0abfc;animation-duration:7s;animation-direction:reverse}
@keyframes turn{to{transform:rotateY(360deg)}}
@keyframes orbit{to{offset-distance:100%}}
.logo img{width:56px;height:63px}
/* shared look for the command centre and the database */
[role="dialog"],.st-key-logincard,.st-key-dbpanel{
 background:radial-gradient(ellipse at 25% 0%,#5b3a6e66,transparent 50%),radial-gradient(ellipse at 90% 60%,#0f3b5c80,transparent 55%),#0f1020!important;
 border:1px solid #c4b5fd40!important;border-radius:26px!important;box-shadow:0 22px 60px #000a,0 0 34px #8b5cf640!important}
.st-key-logincard{padding:22px 26px;margin-top:4vh}
.login-head{text-align:center}
.login-head img{width:66px;height:74px;filter:drop-shadow(0 0 16px #8b5cf6cc)}
.login-head h3{margin:8px 0 0;padding:0;color:#fff}
.login-head p{color:#9da1c6;font-size:.85rem}
.st-key-dbpanel h5{border-left-color:#a855f7!important}
.st-key-logincard [data-testid="stForm"]{border:0;padding:0}
[role="dialog"] [data-testid="stForm"]{border:0}
:is([role="dialog"],.st-key-logincard) :is([data-testid="stTextInputRootElement"],[data-testid="stTextAreaRootElement"],[data-baseweb="input"],[data-baseweb="textarea"],[data-baseweb="select"]>div,[data-testid="stFileUploaderDropzone"]){
 background:#1c1f33!important;border:1px solid #ffffff26!important;border-radius:16px!important}
:is([role="dialog"],.st-key-logincard) :is(input,textarea,[data-baseweb="base-input"]){background:transparent!important;color:#eef0ff!important}
:is([role="dialog"],.st-key-logincard) :is([data-testid="stTextInputRootElement"],[data-testid="stTextAreaRootElement"]):focus-within{border-color:#a855f7!important;box-shadow:0 0 0 3px #a855f733}
[role="dialog"] .stTextInput,[role="dialog"] .stTextInput:is(:hover,:focus-within){width:100%!important}
.stApp button[data-testid^="stBaseButton-primary"],[role="dialog"] button[data-testid^="stBaseButton-primary"]{background:linear-gradient(90deg,#6d28d9,#4a1d8f)!important;border:0!important;color:#fff!important;border-radius:99px}
.st-key-logincard [data-testid="stFormSubmitButton"],.st-key-logincard [data-testid="stFormSubmitButton"] button{width:100%}
:is([role="dialog"],.st-key-logincard,.st-key-dbpanel) .stButton button,[role="dialog"] [data-testid="stFileUploaderDropzone"] button,[role="dialog"] .stDownloadButton button{border-radius:99px;background:#ffffff0d;border:1px solid #ffffff1f;color:#dfe1f7}
[role="dialog"] [data-baseweb="tab-highlight"]{background:#a855f7!important}
[role="dialog"] [role="tab"][aria-selected="true"],[role="dialog"] [role="tab"][aria-selected="true"] p{color:#c4b5fd!important}
</style>"""


def login_header():
    st.markdown(f'<div class="login-head"><img src="{logo_src()}" alt=""><h3>Database login</h3>'
                '<p>Enter your user ID and password to see the records.</p></div>', unsafe_allow_html=True)


def chat_theme():
    st.markdown(NEBULA, unsafe_allow_html=True)


def welcome():
    st.markdown(f'<div class="welcome"><div class="orbit"><u></u><u></u><img src="{logo_src()}" alt="SafeAgent shield"></div><h1>Welcome to your safe office co-pilot</h1>'
                '<p>I am SafeAgent. Ask me anything, or give me an email to check before anything happens.</p>'
                '<small>Filter → AI review → Policy check → Your approval → Audit log</small></div>',
                unsafe_allow_html=True)


def side_card(title, lines):
    body = "<br>".join(html.escape(str(x)) for x in lines)
    st.markdown(f'<div class="side-card"><b>{html.escape(title)}</b>{body}</div>', unsafe_allow_html=True)
