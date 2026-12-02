import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
page_title="Important Question ❤️",
page_icon="💌",
layout="centered"
)

st.markdown("""
<style>
.stApp {
background-color: #fff0f3;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="
text-align: center;
color: #800f2f;
font-family: Georgia, serif;
">
💌 Quick Question...
</h1>
""", unsafe_allow_html=True)

interactive_card = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* {
box-sizing: border-box;
}

body {
background-color: #fff0f3;
font-family: Georgia, serif;
display: flex;
align-items: center;
justify-content: center;
height: 360px;
margin: 0;
overflow: hidden;
text-align: center;
}

.card {
background: white;
padding: 30px 20px;
border-radius: 20px;
box-shadow: 0 8px 24px rgba(128, 15, 47, 0.12);
width: 95%;
max-width: 400px;
}

h2 {
color: #590d22;
margin-bottom: 25px;
font-size: 25px;
}

.btn-group {
display: flex;
gap: 20px;
justify-content: center;
align-items: center;
height: 55px;
}

button {
padding: 12px 25px;
font-size: 17px;
font-family: Georgia, serif;
border: none;
border-radius: 12px;
cursor: pointer;
transition: transform 0.2s ease;
touch-action: manipulation;
}

#yesBtn {
background-color: #c9184a;
color: white;
font-weight: bold;
box-shadow: 0 4px 12px rgba(201, 24, 74, 0.3);
}

#yesBtn:hover {
transform: scale(1.08);
background-color: #a4133c;
}

#noBtn {
background-color: #e5e5e5;
color: #666;
position: relative;
}

#loveMessage {
display: none;
color: #800f2f;
font-size: 20px;
margin-top: 15px;
line-height: 1.6;
}

.heart {
font-size: 30px;
animation: heartbeat 1s infinite;
}

@keyframes heartbeat {
0%, 100% { transform: scale(1); }
50% { transform: scale(1.2); }
}
</style>
</head>

<body>

<div class="card" id="mainCard">

<h2 id="question">
Do you love me? ❤️
</h2>

<div class="btn-group" id="buttons">
<button id="yesBtn" onclick="sayYes()">
Yes! 💖
</button>

<button id="noBtn">
No
</button>
</div>

<div id="loveMessage">
<div class="heart">❤️</div>
<b>I knew it!! </b>
<br><br>
Guess what? I love you more
</div>

</div>

<script>
const noBtn = document.getElementById("noBtn");

function dodge() {
const card = document.getElementById("mainCard");
const rect = card.getBoundingClientRect();

const padding = 10;

const maxX = Math.max(
padding,
window.innerWidth - noBtn.offsetWidth - padding
);

const maxY = Math.max(
padding,
window.innerHeight - noBtn.offsetHeight - padding
);

const randomX = Math.floor(
Math.random() * (maxX - padding + 1) + padding
);

const randomY = Math.floor(
Math.random() * (maxY - padding + 1) + padding
);

noBtn.style.position = "fixed";
noBtn.style.left = randomX + "px";
noBtn.style.top = randomY + "px";
noBtn.style.zIndex = "1000";
}

noBtn.addEventListener("mouseenter", dodge);
noBtn.addEventListener("touchstart", function(event) {
event.preventDefault();
dodge();
});

function sayYes() {
document.getElementById("question").style.display = "none";
document.getElementById("buttons").style.display = "none";
noBtn.style.display = "none";

document.getElementById("loveMessage").style.display = "block";
}
</script>

</body>
</html>
"""

components.html(interactive_card, height=380, scrolling=False)
