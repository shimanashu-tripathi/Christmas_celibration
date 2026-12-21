"""
MAGICAL CHRISTMAS WONDERLAND
A complete interactive Christmas website in Python + Streamlit.

Features
- Animated snowfall, twinkling lights, Christmas village and tree
- One continuous movie journey across a lively city and village
- Larger families: children, parents, smiling faces, speech bubbles and waving
- Richer animated winter village, glowing lights and festive scenery
- Continuous movie timeline with subtitles and animated character mouth movements
- Human-recorded movie soundtrack playback (user supplies recording)
- Full public-domain Jingle Bells lyrics panel
- Music play/pause, volume, scene navigation and festive messages

Install:
    py -m pip install streamlit

Run:
    py -m streamlit run christmas_wonderland.py

Audio:
    Upload a human-sung recording of Jingle Bells in the sidebar.
    Supported formats: MP3, WAV, M4A, OGG.
    This project does not synthesize or imitate a human singer.
"""

import base64
import html
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Magical Christmas Wonderland",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- PAGE STYLE -------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Mountains+of+Christmas:wght@400;700&family=Poppins:wght@300;400;600;700&display=swap');

    .stApp {
        background:
          radial-gradient(circle at 15% 15%, rgba(44,92,130,.35), transparent 28%),
          radial-gradient(circle at 85% 20%, rgba(125,28,57,.25), transparent 30%),
          linear-gradient(145deg, #07152e 0%, #102c4b 52%, #081a31 100%);
        color: #fff;
    }
    h1, h2, h3 { color: #ffe6a6 !important; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #10243d, #07152b);
        border-right: 1px solid rgba(255,220,150,.25);
    }
    [data-testid="stSidebar"] * { color: #fff8e8; }
    .hero {
        text-align:center; padding: 24px 10px 12px;
        border: 1px solid rgba(255,220,150,.35);
        border-radius: 24px;
        background: linear-gradient(120deg, rgba(120,20,45,.38), rgba(10,50,70,.55));
        box-shadow: 0 15px 45px rgba(0,0,0,.22);
        margin-bottom: 14px;
    }
    .hero h1 {
        font-family: 'Mountains of Christmas', cursive;
        font-size: clamp(2.5rem, 6vw, 5rem);
        margin: 0;
        color: #ffe6a6 !important;
        text-shadow: 0 4px 18px rgba(255,190,75,.35);
    }
    .hero p { color:#f8e9d0; font-size:1.05rem; margin:.25rem 0; }
    .small-note { color:#d7e6f5; font-size:.9rem; }
    .stButton > button {
        border-radius: 14px; border: 1px solid #e8c77d;
        background: linear-gradient(135deg,#9d203d,#d24b4b);
        color:white; font-weight:700; min-height:2.7rem;
    }
    .stButton > button:hover { border-color:#fff0b5; color:#fff4d0; }
    .lyrics {
        background:rgba(4,17,35,.72); border:1px solid rgba(255,220,150,.3);
        border-radius:18px; padding:18px 22px; color:#fff5df;
        line-height:1.8; white-space:pre-line;
    }
    .footer { text-align:center; color:#c8d9e8; padding:18px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- SIDEBAR -----------------------------------
st.sidebar.markdown("# 🎅 Christmas Controls")
st.sidebar.markdown(
    "One continuous Christmas movie: the story moves through a busy city, "
    "a lively village, a Christmas market, Santa's arrival and a grand finale."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🎙️ Human voice-over / movie audio")
audio_file = st.sidebar.file_uploader(
    "Upload a human-recorded narration or dialogue track",
    type=["mp3", "wav", "m4a", "ogg"],
    help="Upload your own recording or audio you have permission to use. "
         "This will play as the movie soundtrack; no synthetic voice is generated.",
)
if audio_file:
    st.sidebar.success(f"Human recording ready: {audio_file.name}")
else:
    st.sidebar.info("Upload a real human voice-over / dialogue recording for natural human speech.")
st.sidebar.caption(
    "No AI text-to-speech is used. The movie plays the human recording you upload."
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ✨ Little Christmas wishes")
wish = st.sidebar.selectbox(
    "Choose a festive message",
    [
        "May your Christmas sparkle with joy!",
        "Wishing you peace, kindness and laughter!",
        "May every home be filled with warmth!",
        "Share kindness — it's the best gift!",
    ],
)
st.sidebar.markdown(f"**{wish}**")

# ----------------------------- LYRICS ------------------------------------
# Traditional Jingle Bells lyrics; public-domain composition.
LYRICS = """Dashing through the snow
In a one-horse open sleigh
O'er the fields we go
Laughing all the way
Bells on bobtails ring
Making spirits bright
What fun it is to ride and sing
A sleighing song tonight!

Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh, hey!
Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh!

A day or two ago
I thought I'd take a ride
And soon Miss Fanny Bright
Was seated by my side
The horse was lean and lank
Misfortune seemed his lot
He got into a drifted bank
And then we got upsot!

Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh, hey!
Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh!

A day or two ago
The story I must tell
I went out on the snow
And on my back I fell
A gent was riding by
In a one-horse open sleigh
He laughed as there I sprawling lie
But quickly drove away!

Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh, hey!
Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh!

Now the ground is white
Go it while you're young
Take the girls tonight
And sing this sleighing song
Just get a bobtailed bay
Two-forty as his speed
Hitch him to an open sleigh
And crack! you'll take the lead!

Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh, hey!
Jingle bells, jingle bells
Jingle all the way
Oh, what fun it is to ride
In a one-horse open sleigh!"""

# ----------------------------- SCENE DATA -------------------------------
SCENES = [
    {
        "title": "A Magical Christmas Village",
        "subtitle": "A quiet snowy village begins to glow with Christmas magic.",
        "story": "Warm windows, decorated rooftops and a sparkling tree welcome everyone.",
        "sky": "night",
        "characters": "village",
    },
    {
        "title": "Let's Play in the Snow!",
        "subtitle": "Children and parents laugh, play and make snowmen together.",
        "story": "Families chat, children giggle and everyone enjoys a magical snow day.",
        "sky": "blue",
        "characters": "children",
    },
    {
        "title": "Santa Is Coming!",
        "subtitle": "Look up! Full-body Santa rides his sleigh with a team of reindeer.",
        "story": "Santa waves and talks to the children as his sleigh flies across the sky.",
        "sky": "night",
        "characters": "sleigh",
    },
    {
        "title": "A Gift for Everyone",
        "subtitle": "Santa has brought surprises for children and families.",
        "story": "The best gifts are kindness, friendship and sharing.",
        "sky": "warm",
        "characters": "gifts",
    },
    {
        "title": "Sing Around the Christmas Tree",
        "subtitle": "Gather together and sing Jingle Bells with the human-sung recording.",
        "story": "A joyful choir celebrates around the brightest tree in town.",
        "sky": "night",
        "characters": "choir",
    },
    {
        "title": "Merry Christmas!",
        "subtitle": "Fireworks sparkle as Santa waves goodbye. See you next Christmas!",
        "story": "May your season be filled with peace, joy and love.",
        "sky": "fireworks",
        "characters": "finale",
    },
]

scene_index = 0
scene = SCENES[0]
audio_b64 = ""
audio_mime = ""
if audio_file:
    raw_audio = audio_file.getvalue()
    audio_b64 = base64.b64encode(raw_audio).decode("ascii")
    suffix = audio_file.name.rsplit(".", 1)[-1].lower()
    audio_mime = {
        "mp3": "audio/mpeg",
        "wav": "audio/wav",
        "m4a": "audio/mp4",
        "ogg": "audio/ogg",
    }.get(suffix, "audio/mpeg")

# ----------------------------- MAIN HEADER ------------------------------
st.markdown(
    """
    <div class="hero">
      <div style="font-size:2rem">❄️ 🔔 🎄 🔔 ❄️</div>
      <h1>Magical Christmas Wonderland</h1>
      <p>One big Christmas adventure across a bustling city and a lively village.</p>
      <div style="font-size:1.4rem">🎅 🦌 🎁 ☃️ ✨</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- ANIMATED WORLD ----------------------------
# All animation is client-side CSS/JS. The selected scene changes the artwork.
scene_payload = {
    "title": scene["title"],
    "subtitle": scene["subtitle"],
    "story": scene["story"],
    "kind": scene["characters"],
    "index": scene_index,
    "audio": audio_b64,
    "audioMime": audio_mime,
}
scene_json = __import__("json").dumps(scene_payload)

html_app = r"""
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box}
body{margin:0;background:transparent;color:#fff;font-family:Arial,sans-serif}
.world{
 position:relative;overflow:hidden;height:510px;border-radius:22px;
 border:1px solid rgba(255,225,160,.35);
 background:linear-gradient(#07152f 0%,#173e65 68%,#dbeaf5 68%,#f7fbff 100%);
 box-shadow:0 15px 45px rgba(0,0,0,.3);
}
.world.warm{background:linear-gradient(#241b3c,#7b4560 68%,#dbeaf5 68%,#f7fbff 100%)}
.world.blue{background:linear-gradient(#0e3457,#5286a7 68%,#eaf5ff 68%,#fff 100%)}
.world.fireworks{background:linear-gradient(#050b22,#182a53 68%,#dbeaf5 68%,#fff 100%)}
.moon{position:absolute;right:12%;top:45px;width:72px;height:72px;border-radius:50%;
 background:#fff1bd;box-shadow:0 0 35px #ffe7a1}
.aurora{position:absolute;left:-8%;top:70px;width:75%;height:130px;
 background:linear-gradient(100deg,transparent,#4bd6b455,#8b6cff55,transparent);
 filter:blur(22px);transform:rotate(-8deg);animation:aurora 7s ease-in-out infinite alternate}
@keyframes aurora{to{transform:translateX(18%) rotate(8deg);opacity:.55}}
.light-string{position:absolute;top:92px;left:0;width:100%;height:20px;border-top:2px solid #f6d88a88}
.light-string i{display:inline-block;width:10px;height:10px;border-radius:50%;margin:0 3.7%;
 background:#ffdf73;box-shadow:0 0 15px #ffe27d;animation:twinkle .8s infinite alternate}
.star{position:absolute;color:#fff8c8;animation:twinkle 1.5s infinite alternate}
@keyframes twinkle{from{opacity:.25;transform:scale(.7)}to{opacity:1;transform:scale(1.2)}}
.snowflake{position:absolute;top:-20px;color:white;opacity:.9;animation:fall linear infinite}
@keyframes fall{to{transform:translateY(560px) translateX(35px) rotate(360deg)}}
.hill{position:absolute;bottom:0;width:120%;height:130px;left:-10%;background:#f7fbff;border-radius:50% 50% 0 0}
.house{position:absolute;bottom:95px;width:150px;height:120px;background:#8f4149;border:4px solid #fff1df;border-radius:5px}
.house:before{content:"";position:absolute;left:-18px;top:-63px;border-left:92px solid transparent;border-right:92px solid transparent;border-bottom:70px solid #34435c}
.window{position:absolute;top:25px;width:30px;height:35px;background:#ffe18b;box-shadow:0 0 18px #ffd66d;border:3px solid #fff}
.door{position:absolute;bottom:0;left:60px;width:32px;height:58px;background:#4b2937}
.tree{position:absolute;bottom:55px;left:50%;transform:translateX(-50%);width:0;height:0;
 border-left:90px solid transparent;border-right:90px solid transparent;border-bottom:260px solid #08734e;filter:drop-shadow(0 0 12px #1e9b67)}
.tree:before{content:"";position:absolute;left:-65px;top:65px;border-left:65px solid transparent;border-right:65px solid transparent;border-bottom:190px solid #0b8b5c}
.tree:after{content:"";position:absolute;left:-12px;top:255px;width:24px;height:55px;background:#70472c}
.star-top{position:absolute;top:-20px;left:-18px;color:#ffe27d;font-size:40px;text-shadow:0 0 20px gold}
.ball{position:absolute;width:13px;height:13px;border-radius:50%;background:#ff5d6c;box-shadow:0 0 12px currentColor}
.ball.b2{background:#ffd95c}.ball.b3{background:#65caff}
.ground-gift{position:absolute;bottom:45px;width:48px;height:45px;background:#d8324b;border:2px solid #fff}
.ground-gift:before{content:"";position:absolute;left:19px;height:100%;width:8px;background:#ffdb73}
.ground-gift:after{content:"";position:absolute;top:17px;width:100%;height:7px;background:#ffdb73}
.person{position:absolute;bottom:58px;width:48px;height:132px;animation:bob 1.15s ease-in-out infinite alternate;filter:drop-shadow(0 5px 4px #18304a66)}
.person.child{transform:scale(.78);transform-origin:bottom}
.person.adult{transform:scale(1.08);transform-origin:bottom}
.person .head{position:absolute;top:0;left:8px;width:32px;height:34px;border-radius:48% 48% 45% 45%;background:#efbd91;border:2px solid #855b49;z-index:3}
.person .hat{position:absolute;top:-11px;left:5px;width:38px;height:20px;background:#d92e45;border-radius:50% 50% 5px 5px;z-index:4}
.person .hat:after{content:' ';position:absolute;right:-4px;top:-5px;width:11px;height:11px;border-radius:50%;background:#fff}
.person .eyes{position:absolute;z-index:6;top:12px;left:14px;width:4px;height:4px;border-radius:50%;background:#30252a;box-shadow:13px 0 #30252a}
.person .nose{position:absolute;z-index:6;top:19px;left:22px;width:5px;height:5px;border-radius:50%;background:#d98d72}
.person .mouth{position:absolute;z-index:7;top:25px;left:20px;width:11px;height:4px;border-bottom:2px solid #8c343d;border-radius:0 0 50% 50%}
.person.talking .mouth{top:23px;height:9px;background:#6f1e2a;border:2px solid #8c343d;border-radius:50%}
.person .body{position:absolute;top:34px;left:5px;width:39px;height:49px;border-radius:13px 13px 8px 8px;background:#3177bf;border:2px solid #ffffff88}
.person .scarf{position:absolute;top:39px;left:4px;width:42px;height:9px;background:#f5ce65;border-radius:8px;z-index:2}
.person .arm{position:absolute;top:43px;left:-9px;width:25px;height:9px;background:#3177bf;border-radius:8px;transform:rotate(-35deg);transform-origin:right;animation:wave .55s infinite alternate;z-index:1}
.person .arm.right{left:34px;transform:rotate(25deg);animation-delay:.2s}
.person .leg{position:absolute;top:79px;left:13px;width:9px;height:31px;background:#26364a;border-radius:5px;transform:rotate(5deg)}
.person .leg.second{left:29px;transform:rotate(-5deg)}
.person .shoe{position:absolute;top:105px;left:8px;width:17px;height:8px;border-radius:8px;background:#291f27}
.person .shoe.second{left:27px}
.speech{position:absolute;bottom:190px;left:50%;transform:translateX(-50%);padding:6px 10px;border-radius:14px 14px 14px 3px;background:#fff9df;color:#17304b;font-size:12px;font-weight:700;white-space:nowrap;box-shadow:0 3px 12px #0004;animation:chat 2.2s ease-in-out infinite}
@keyframes chat{0%,100%{opacity:.7;transform:translate(-50%,4px)}50%{opacity:1;transform:translate(-50%,-5px)}}
@keyframes bob{to{translate:0 -9px}}
@keyframes wave{to{transform:rotate(-78deg)}}
.santa-flight{position:absolute;top:120px;left:-390px;width:390px;height:205px;animation:fly 13s linear infinite;filter:drop-shadow(0 10px 9px #09172b99);z-index:8}
@keyframes fly{to{left:110%}}
.sleigh{position:absolute;left:90px;top:113px;width:210px;height:48px;border-radius:15px 15px 65px 65px;background:linear-gradient(180deg,#e94c4c,#8c172d);border:5px solid #ffd66d;transform:skewX(-8deg)}
.sleigh:before{content:'';position:absolute;left:-20px;bottom:-14px;width:245px;height:13px;border:5px solid #f8d16b;border-top:0;border-radius:0 0 60% 60%}
.sleigh:after{content:'✦  ✦  ✦';position:absolute;left:55px;top:8px;color:#ffe9a0;font-size:17px}
.santa-body{position:absolute;left:190px;top:38px;width:56px;height:83px;background:#c82038;border:3px solid #fff0d9;border-radius:18px 18px 10px 10px;z-index:3}
.santa-head{position:absolute;left:199px;top:4px;width:48px;height:49px;border-radius:50%;background:#efc49c;border:3px solid #fff;z-index:4}
.santa-eyes{position:absolute;left:210px;top:21px;width:5px;height:5px;border-radius:50%;background:#28202a;z-index:7;box-shadow:16px 0 #28202a}
.santa-nose{position:absolute;left:220px;top:29px;width:8px;height:7px;border-radius:50%;background:#d98d72;z-index:8}
.santa-beard{position:absolute;left:194px;top:31px;width:57px;height:42px;background:#fff;border-radius:12px 12px 25px 25px;z-index:5;clip-path:polygon(0 0,100% 0,88% 72%,70% 100%,50% 76%,28% 100%,10% 72%)}
.santa-mouth{position:absolute;left:218px;top:41px;width:12px;height:4px;border-bottom:2px solid #a63d48;border-radius:50%;z-index:9}
.santa-talking .santa-mouth{height:9px;background:#a63d48;border-radius:50%}
.santa-hat{position:absolute;left:193px;top:-7px;width:58px;height:25px;background:#d51f39;border:3px solid #fff;border-radius:50% 50% 8px 8px;z-index:6}
.santa-hat:after{content:'';position:absolute;right:-8px;top:-9px;width:16px;height:16px;border-radius:50%;background:#fff}
.santa-belt{position:absolute;left:190px;top:88px;width:56px;height:9px;background:#24252b;z-index:6;border-top:2px solid #f6d16b}
.santa-arm{position:absolute;left:174px;top:55px;width:28px;height:13px;border-radius:10px;background:#c82038;transform:rotate(-35deg);z-index:3}
.santa-arm:after{content:'';position:absolute;left:-5px;top:-2px;width:14px;height:16px;background:#fff;border-radius:50%}
.santa-leg{position:absolute;left:198px;top:111px;width:13px;height:28px;background:#24252b;border-radius:5px}
.santa-leg.two{left:226px}
.santa-label{position:absolute;left:244px;top:45px;color:#fff4d4;font-weight:bold;font-size:13px;text-shadow:0 2px 5px #742}
.reindeer-team{position:absolute;left:0;top:35px;font-size:56px;letter-spacing:-15px;white-space:nowrap}
.sleigh-rope{position:absolute;left:70px;top:103px;width:40px;border-top:3px dashed #f5d17a;transform:rotate(-12deg)}
.snowman{position:absolute;bottom:45px;right:16%;font-size:95px;animation:bob 1.5s infinite alternate}
.caption{position:absolute;top:22px;left:20px;right:20px;text-align:center;text-shadow:0 2px 8px #06172c}
.caption h2{font-size:clamp(22px,4vw,36px);margin:0 0 8px;color:#ffe6a6}
.caption p{font-size:16px;margin:0;color:#fff}
.badge{position:absolute;bottom:14px;left:50%;transform:translateX(-50%);padding:8px 16px;
 background:#0a2039d9;border:1px solid #f6d58b;border-radius:30px;font-size:12px;white-space:nowrap}
.movie-controls{position:absolute;z-index:20;top:18px;right:18px;display:flex;gap:8px}
.movie-controls button{border:1px solid #ffe19a;border-radius:22px;padding:9px 13px;
 background:#102b49eF;color:#fff;font-weight:bold;cursor:pointer;box-shadow:0 3px 12px #0005}
.movie-subtitle{position:absolute;z-index:18;bottom:58px;left:8%;width:84%;text-align:center;
 padding:10px 14px;background:#07152ee8;border:1px solid #f5d78b;border-radius:14px;
 color:#fff8e8;font-size:clamp(14px,2vw,19px);font-weight:bold;min-height:42px}
.firework{position:absolute;font-size:38px;animation:pop 1.5s infinite alternate}
@keyframes pop{from{transform:scale(.5);opacity:.3}to{transform:scale(1.35);opacity:1}}
@media(max-width:600px){.world{height:460px}.house{transform:scale(.68);transform-origin:bottom}.tree{transform:translateX(-50%) scale(.72);transform-origin:bottom}.santa-flight{transform:scale(.78);transform-origin:top left}.person{transform:scale(.72);transform-origin:bottom}.person.adult{transform:scale(.78);transform-origin:bottom}.speech{font-size:9px;padding:4px 6px}}
</style>
</head>
<body>
<audio id="humanMovieAudio" preload="auto"></audio>
<div class="world" id="world">
 <div class="moon"></div>
 <div class="aurora"></div>
 <div class="light-string"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
 <div id="stars"></div>
 <div id="snow"></div>
 <div class="caption"><h2 id="title"></h2><p id="subtitle"></p></div>
 <div class="movie-controls">
   <button id="playStory" type="button">▶ Play Movie</button>
   <button id="stopStory" type="button">■ Stop</button>
 </div>
 <div class="movie-subtitle" id="movieSubtitle">Press “Play Movie” to start the continuous Christmas adventure.</div>
 <div class="house" style="left:7%"><div class="window" style="left:22px"></div><div class="window" style="right:22px"></div><div class="door"></div></div>
 <div class="house" style="right:7%;transform:scale(.82);transform-origin:bottom"><div class="window" style="left:22px"></div><div class="window" style="right:22px"></div><div class="door"></div></div>
 <div class="tree" id="tree"><div class="star-top">★</div>
   <i class="ball" style="left:-45px;top:85px"></i><i class="ball b2" style="left:35px;top:125px"></i>
   <i class="ball b3" style="left:-15px;top:175px"></i><i class="ball" style="left:55px;top:205px"></i>
 </div>
 <div class="ground-gift" style="left:39%"></div><div class="ground-gift" style="left:57%;background:#2675b9"></div>
 <div class="hill"></div>
 <div id="characters"></div>
 <div class="badge">❄️ LET IT SNOW • SHARE JOY • SPREAD LOVE ❄️</div>
</div>
<script>
const scene = __SCENE__;
const movieAudioData = scene.audio ? "data:" + (scene.audioMime || "audio/mpeg") + ";base64," + scene.audio : "";
document.getElementById('title').textContent=scene.title;
document.getElementById('subtitle').textContent=scene.subtitle;
const world=document.getElementById('world');
const chars=document.getElementById('characters');

function addPerson(x, type, color, delay, speechText){
  const person=document.createElement('div');
  person.className='person '+type;
  person.dataset.voiceName = speechText || 'Friend';
  person.style.left=x+'%';
  person.style.animationDelay=delay+'s';
  person.innerHTML='<div class="hat"></div><div class="head"></div>'+
    '<div class="eyes"></div><div class="nose"></div><div class="mouth"></div>'+
    '<div class="body" style="background:'+color+'"></div><div class="scarf"></div>'+
    '<div class="arm"></div><div class="arm right"></div>'+
    '<div class="leg"></div><div class="leg second"></div>'+
    '<div class="shoe"></div><div class="shoe second"></div>';
  chars.appendChild(person);
  if(speechText){
    const bubble=document.createElement('div');
    bubble.className='speech'; bubble.textContent=speechText;
    person.appendChild(bubble);
  }
}
function addHappyFamilies(){
  const people=[
    [17,'adult','#2879a8','Look at the snow!'],
    [25,'child','#e34d58','Wheee!'],
    [33,'child','#e7a52f','That is so fun!'],
    [42,'adult','#8a5ab5','Merry Christmas!'],
    [54,'child','#269b79','Let us sing!'],
    [63,'child','#d65b91','I love the lights!'],
    [73,'adult','#2879a8','Beautiful evening!'],
    [82,'child','#e34d58','Santa is coming!']
  ];
  people.forEach((p,i)=>addPerson(p[0],p[1],p[2],i*.16,p[3]));
}
function addSantaSleigh(){
  const flight=document.createElement('div');
  flight.className='santa-flight';
  flight.innerHTML=
    '<div class="reindeer-team">🦌🦌🦌</div><div class="sleigh-rope"></div>'+
    '<div class="sleigh"></div><div class="santa-body"></div>'+
    '<div class="santa-head"></div><div class="santa-eyes"></div><div class="santa-nose"></div>'+
    '<div class="santa-beard"></div><div class="santa-mouth"></div>'+
    '<div class="santa-hat"></div><div class="santa-belt"></div>'+
    '<div class="santa-arm"></div><div class="santa-leg"></div>'+
    '<div class="santa-leg two"></div><div class="santa-label">HO HO HO!</div>';
  chars.appendChild(flight);
}

const movieScenes = [
 {title:"The Christmas Countdown Begins",subtitle:"The city wakes up to Christmas excitement!",kind:"city"},
 {title:"Christmas Shopping Day",subtitle:"Families shop for toys, gifts, ribbons and decorations!",kind:"shopping"},
 {title:"Making Christmas Decorations",subtitle:"Children make paper snowflakes, stars and handmade ornaments!",kind:"decorations"},
 {title:"Sweet Christmas Baking",subtitle:"Families bake cookies, gingerbread and Christmas sweets!",kind:"baking"},
 {title:"Wrapping Gifts with Love",subtitle:"Colourful presents are wrapped and placed under the tree!",kind:"wrapping"},
 {title:"Lighting Up Every Street",subtitle:"Neighbours hang bright lights and decorate their rooftops!",kind:"lights"},
 {title:"The Christmas Market",subtitle:"Food stalls, toy shops, music and rides fill the town square!",kind:"market"},
 {title:"The City Christmas Parade",subtitle:"Dancers, drummers and musicians fill the busy streets!",kind:"parade"},
 {title:"The Village Gets Ready",subtitle:"Village families cook, decorate and share food with neighbours!",kind:"village"},
 {title:"Christmas Song Rehearsal",subtitle:"Children practise songs beside the giant Christmas tree!",kind:"choir"},
 {title:"Snow Fun with Family",subtitle:"Children build snowmen, play and take happy pictures!",kind:"children"},
 {title:"Christmas Eve",subtitle:"The homes glow, sweets are ready and presents wait under the tree!",kind:"lights"},
 {title:"Santa Flies Over the City",subtitle:"Bells ring as Santa and his reindeer fly above the rooftops!",kind:"sleigh"},
 {title:"Santa Arrives in the Village",subtitle:"Families cheer as Santa arrives with presents!",kind:"gifts"},
 {title:"The Grand Christmas Celebration",subtitle:"The city and village celebrate together with music and fireworks!",kind:"finale"}
];

function drawScene(kind){
 chars.innerHTML='';
 world.classList.remove('warm','blue','fireworks');
 if(kind==='warm')world.classList.add('warm');
 if(kind==='blue')world.classList.add('blue');
 if(kind==='fireworks')world.classList.add('fireworks');

 // A crowded town square, market and village: lots of people and activity.
 const families=[
  [5,'adult','#2879a8'],[12,'child','#e34d58'],[19,'child','#e7a52f'],
  [27,'adult','#8a5ab5'],[35,'child','#269b79'],[43,'child','#d65b91'],
  [52,'adult','#2879a8'],[60,'child','#e34d58'],[68,'child','#e7a52f'],
  [76,'adult','#8a5ab5'],[84,'child','#269b79'],[92,'adult','#d65b91']
 ];
 families.forEach((p,i)=>addPerson(p[0],p[1],p[2],i*.09,
   kind==='city'?'Look at the city lights!':kind==='market'?'Merry Christmas!':
   kind==='village'?'Welcome to our village!':kind==='sleigh'?'Santa is here!':'Let us celebrate!'));

 if(kind==='city'||kind==='market'){
   for(let i=0;i<5;i++){
    const building=document.createElement('div');
    building.style.cssText=`position:absolute;bottom:90px;left:${i*19+2}%;width:15%;height:${150+(i%3)*35}px;background:${['#294a70','#713e56','#345a65'][i%3]};border:3px solid #f7dca0;box-shadow:0 0 18px #ffc75e55`;
    for(let w=0;w<6;w++){const win=document.createElement('i');win.style.cssText=`position:absolute;left:${8+(w%3)*28}%;top:${12+Math.floor(w/3)*35}%;width:13px;height:19px;background:#ffe28a;box-shadow:0 0 12px #ffdb67`;building.appendChild(win);}
    chars.appendChild(building);
   }
   ['🎡','🎠','🎪','🍭','🎁'].forEach((v,i)=>{const el=document.createElement('div');el.style.cssText=`position:absolute;bottom:${105+(i%2)*20}px;left:${8+i*19}%;font-size:38px;z-index:4`;el.textContent=v;chars.appendChild(el);});
 }
 if(kind==='market'||kind==='village'){
   ['🎄','🍪','☕','🎁','🔔'].forEach((v,i)=>{const el=document.createElement('div');el.style.cssText=`position:absolute;bottom:110px;left:${10+i*19}%;font-size:42px;z-index:5`;el.textContent=v;chars.appendChild(el);});
 }
 const props={shopping:['🛍️','🎁','🧸','🎀','🛒'],decorations:['✂️','⭐','❄️','🎨','🔔'],baking:['🍪','🧁','🍬','🥧','🍭'],wrapping:['🎁','🎀','📦','✨','🎁'],lights:['💡','✨','🎄','🔔','⭐'],parade:['🥁','🎺','🎈','🎉','🎄']};
 if(props[kind])props[kind].forEach((v,i)=>{const el=document.createElement('div');el.style.cssText=`position:absolute;bottom:${112+(i%2)*28}px;left:${7+i*19}%;font-size:40px;z-index:6;animation:bob 1.2s infinite alternate`;el.textContent=v;chars.appendChild(el);});
 if(kind==='children'){
   const snowman=document.createElement('div');snowman.className='snowman';snowman.textContent='☃️';chars.appendChild(snowman);
   ['❄️','⛄','❄️'].forEach((v,i)=>{const el=document.createElement('div');el.style.cssText=`position:absolute;bottom:155px;left:${34+i*12}%;font-size:30px`;el.textContent=v;chars.appendChild(el);});
 }
 if(kind==='sleigh'||kind==='gifts'||kind==='finale')addSantaSleigh();
 if(kind==='gifts'||kind==='finale'){
   ['🎁','🎁','🎀','🎁'].forEach((v,i)=>{const el=document.createElement('div');el.style.cssText=`position:absolute;bottom:58px;left:${35+i*8}%;font-size:42px;z-index:6`;el.textContent=v;chars.appendChild(el);});
 }
 if(kind==='choir'||kind==='finale'){
   const notes=document.createElement('div');notes.style.cssText='position:absolute;top:190px;left:43%;font-size:42px;animation:bob 1s infinite alternate';notes.textContent='🎵 🎶 🎵 🎶';chars.appendChild(notes);
 }
 if(kind==='finale'){
   ['🎆','✨','🎇','✨','🎆','🎇'].forEach((v,i)=>{const f=document.createElement('div');f.className='firework';f.style.left=(5+i*16)+'%';f.style.top=(115+(i%3)*50)+'px';f.textContent=v;chars.appendChild(f);});
 }
}

const storyLines = [
 [['Narrator','Christmas is getting closer! The city is busy and every shop is preparing for the happiest day of the year.','parent'],['Child','Look at all those Christmas lights in the shop windows!','child'],['Parent','Tomorrow we begin decorating our home. Let the Christmas fun begin!','parent']],
 [['Narrator','Families head into town to buy presents, ribbons, toys and decorations.','parent'],['Child','I found a gift for Grandma! Can we wrap it in shiny red paper?','child'],['Parent','Giving a gift with love is the best part.','parent']],
 [['Narrator','Children make paper snowflakes, golden stars and colourful ornaments.','parent'],['Child','I made this star for the top of our tree!','child'],['Parent','Wonderful! Let us decorate together!','parent']],
 [['Narrator','The kitchen is full of delicious smells. Everyone is baking cookies and gingerbread.','parent'],['Child','Can I decorate the cookies with sprinkles?','child'],['Parent','Yes! We will share some with our neighbours.','parent']],
 [['Narrator','The family wraps presents and places them beneath the tree.','parent'],['Child','This present is for my best friend!','child'],['Parent','The best gifts are given with kindness.','parent']],
 [['Narrator','Neighbours hang bright lights across balconies, rooftops and streets.','parent'],['Child','Switch them on! I want to see the whole street sparkle!','child'],['Parent','Three, two, one… Merry Christmas!','parent']],
 [['Narrator','The Christmas market opens. Music plays and families visit the food stalls.','parent'],['Child','There are toys, sweets and music everywhere!','child'],['Parent','Tonight the whole town is celebrating!','parent']],
 [['Narrator','A colourful parade moves through the city with dancers and musicians.','parent'],['Child','I can hear the drums! Let us wave!','child'],['Parent','Look at everyone smiling!','parent']],
 [['Narrator','The village is preparing too. Families cook, decorate and share food.','parent'],['Child','Our village is shining just like the city!','child'],['Parent','Christmas brings everyone together.','parent']],
 [['Narrator','Children gather for one last song rehearsal beside the tree.','parent'],['Child','Ready everyone? Let us sing together!','child'],['Parent','Beautiful singing!','parent']],
 [['Narrator','Children play in the snow, build snowmen and take family pictures.','parent'],['Child','Our snowman needs a Christmas hat!','child'],['Parent','Let us make happy memories!','parent']],
 [['Narrator','Christmas Eve arrives. Homes glow, sweets are ready and presents are waiting.','parent'],['Child','Everything is ready! Where is Santa?','child'],['Parent','Listen… can you hear those bells?','parent']],
 [['Narrator','Santa and his reindeer appear above the sparkling city rooftops.','parent'],['Santa','Ho ho ho! Merry Christmas, everyone!','santa'],['Child','Santa! We can see you!','child']],
 [['Narrator','Santa lands in the village square. Children cheer and families welcome him.','parent'],['Santa','Keep sharing kindness and caring for one another!','santa'],['Child','Thank you, Santa!','child']],
 [['Narrator','The city and village celebrate as one. Music fills the streets and fireworks light the sky!','parent'],['Santa','Are you ready, everyone? Let us hear your Christmas cheer!','santa'],['EVERYONE','MERRY CHRISTMAS! ENJOY THIS BEAUTIFUL DAY!','crowd'],['EVERYONE','LAUGH, SING, SHARE AND SPREAD LOVE!','crowd'],['EVERYONE','WISHING YOU JOY, PEACE AND HAPPINESS!','crowd'],['EVERYONE','HAVE THE BEST CHRISTMAS EVER! MERRY CHRISTMAS!','crowd']]
];

function findSpeaker(kind){
 const people=[...document.querySelectorAll('.person')];
 if(kind==='crowd')return people;
 if(kind==='santa')return document.querySelector('.santa-flight');
 if(kind==='parent')return people.find(p=>p.classList.contains('adult'))||people[0];
 return people.find(p=>p.classList.contains('child'))||people[0];
}
function setSpeaker(target,on){
 const previous=Array.isArray(activeSpeaker)?activeSpeaker:(activeSpeaker?[activeSpeaker]:[]);
 previous.forEach(el=>el.classList.remove('talking','santa-talking'));
 activeSpeaker=on?target:null;
 const current=Array.isArray(activeSpeaker)?activeSpeaker:(activeSpeaker?[activeSpeaker]:[]);
 current.forEach(el=>el.classList.add(el.classList.contains('santa-flight')?'santa-talking':'talking'));
}
let activeSpeaker=null, movieRunning=false, lineIndex=0, chapterIndex=0;
function showChapter(i){
 const chapter=movieScenes[i];
 document.getElementById('title').textContent=chapter.title;
 document.getElementById('subtitle').textContent=chapter.subtitle;
 drawScene(chapter.kind);
}
function finishMovie(){
 movieRunning=false;setSpeaker(null,false);
 document.getElementById('title').textContent='🎄 MERRY CHRISTMAS! 🎄';
 document.getElementById('subtitle').textContent='ENJOY THIS DAY • SHARE JOY • SPREAD LOVE';
 document.getElementById('movieSubtitle').textContent='🎆 THE END — EVERYONE WISHES YOU A VERY MERRY CHRISTMAS! 🎆';
}
function playNextLine(){
 if(!movieRunning)return;
 const chapter=storyLines[chapterIndex];
 if(lineIndex>=chapter.length){
   chapterIndex++;lineIndex=0;
   if(chapterIndex>=movieScenes.length){finishMovie();return;}
   showChapter(chapterIndex);
 }
 const line=storyLines[chapterIndex][lineIndex++];
 const target=findSpeaker(line[2]);setSpeaker(target,true);
 document.getElementById('movieSubtitle').textContent=line[0]+': “'+line[1]+'”';
 // The movie uses only the uploaded human soundtrack/voice-over.
 // No browser speech synthesis is called.
 const estimatedDuration=Math.max(2800, line[1].split(/\s+/).length*360);
 setTimeout(()=>{if(!movieRunning)return;setSpeaker(null,false);playNextLine();},estimatedDuration);
}
document.getElementById('playStory').addEventListener('click',()=>{
 movieRunning=true;chapterIndex=0;lineIndex=0;showChapter(0);
 document.getElementById('movieSubtitle').textContent='The Christmas movie is starting…';
 if(movieAudioData){
   const audio=document.getElementById('humanMovieAudio');
   if(audio){audio.volume=1;audio.src=movieAudioData;audio.play().catch(()=>{document.getElementById('movieSubtitle').textContent='Tap Play Movie again to allow the human audio soundtrack.';});}
 }
 playNextLine();
});
document.getElementById('stopStory').addEventListener('click',()=>{
 movieRunning=false;setSpeaker(null,false);
 const audio=document.getElementById('humanMovieAudio');if(audio){audio.pause();audio.currentTime=0;}
 document.getElementById('movieSubtitle').textContent='Movie stopped. Press Play Movie to start from the beginning.';
});
drawScene('city');
world.classList.remove('warm','blue','fireworks');
for(let i=0;i<65;i++){
  const s=document.createElement('span');s.className='snowflake';s.textContent='❄';
  s.style.left=Math.random()*100+'%';s.style.animationDuration=(5+Math.random()*8)+'s';
  s.style.animationDelay=(-Math.random()*10)+'s';s.style.fontSize=(8+Math.random()*13)+'px';
  document.getElementById('snow').appendChild(s);
}
for(let i=0;i<28;i++){
  const s=document.createElement('span');s.className='star';s.textContent='✦';
  s.style.left=Math.random()*100+'%';s.style.top=(Math.random()*58)+'%';
  s.style.animationDelay=(Math.random()*2)+'s';s.style.fontSize=(8+Math.random()*12)+'px';
  document.getElementById('stars').appendChild(s);
}
</script>
</body>
</html>
""".replace("__SCENE__", scene_json)

components.html(html_app, height=525, scrolling=False)

st.markdown(f"### {scene['title']}")
st.write(scene["story"])
st.caption("🎬 Movie mode: inside the animated scene, press “Play story” to hear Santa, parents and children speak with animated mouth movements. Voices depend on the voices installed in your browser/device.")

st.markdown("### 🎬 One continuous Christmas movie")
st.write(
    "The movie automatically travels through a busy city, a Christmas market, "
    "a lively village, Santa's flight, the gift celebration, a giant sing-along "
    "and a fireworks finale. It is one story, not separate scene buttons."
)
st.caption(
    "For natural human voices, upload a real human-recorded voice-over/dialogue soundtrack "
    "in the sidebar. Include a loud group chorus at the very end saying: "
    "Merry Christmas! Enjoy this beautiful day! Laugh, sing, share and spread love! "
    "Have the best Christmas ever! Without a recording, characters show subtitles and "
    "mouth animation but remain silent. No robotic browser text-to-speech is used."
)

st.markdown("---")

# ----------------------------- HUMAN SOUNDTRACK --------------------------
st.markdown("## 🎙️ Human-recorded movie soundtrack")
st.write(
    "Test the recording with the audio player below. The movie also attempts to play it after you press Play Movie; some browsers block audio inside embedded animations."
)
if audio_b64:
    st.success(f"Human soundtrack loaded: {audio_file.name}")
    st.write("Test your human recording here:")
    st.audio(audio_file, format=audio_mime)
else:
    st.warning(
        "No human voice recording uploaded. Add a real recorded voice-over/dialogue track "
        "in the sidebar. A human voice cannot be produced from text alone in this offline project."
    )

with st.expander("📜 Read the complete Jingle Bells lyrics", expanded=False):
    st.markdown(
        f"<div class='lyrics'>{html.escape(LYRICS)}</div>",
        unsafe_allow_html=True,
    )

st.markdown("---")
st.markdown(
    """
    <div class="footer">
      <div style="font-size:2rem">🎄 🎅 🎁 ❄️ 🦌</div>
      <h2 style="font-family:'Mountains of Christmas',cursive">Merry Christmas!</h2>
      May your home be filled with laughter, your heart with kindness,
      and your days with magic. ❤️
    </div>
    """,
    unsafe_allow_html=True,
)

