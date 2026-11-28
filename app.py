import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="iuChangahihii:3",
    page_icon="🌸",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #ffe0ef 0%, #ffc1dc 55%, #fff0f7 100%);
      }
      h1, p { color: #b83270; }
      .block-container { padding-top: 1.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌸 iuChangahihii:3")
st.caption("Nhấn Bắt đầu để xem 200 thông báo màu hồng xuất hiện ngẫu nhiên trên trang.")

html = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 610px;
    overflow: hidden;
    font-family: Arial, sans-serif;
    background: rgba(255,255,255,.28);
    border: 1px solid rgba(214, 51, 132, .18);
    border-radius: 22px;
  }
  .toolbar {
    position: sticky; top: 0; z-index: 100000;
    display: flex; justify-content: center; align-items: center;
    gap: 12px; padding: 16px;
    background: rgba(255,245,250,.92);
    backdrop-filter: blur(8px);
  }
  button {
    border: 0; border-radius: 999px; padding: 11px 22px;
    font-size: 15px; font-weight: 700; cursor: pointer;
  }
  #start { background: #d63384; color: white; }
  #stop { background: #ffe0ef; color: #a61e5c; }
  #status { color: #9b285e; font-size: 14px; min-width: 115px; }
  #playground { position: relative; height: 535px; overflow: hidden; }
  .toast {
    position: absolute;
    width: 220px; min-height: 58px;
    display: flex; align-items: center; justify-content: center;
    padding: 10px;
    border: 2px solid #ff8fbd; border-radius: 13px;
    background: linear-gradient(135deg, #fff7fb, #ffc6df);
    color: #c02670; font-size: 18px; font-weight: 800;
    box-shadow: 0 7px 18px rgba(173, 48, 105, .2);
    animation: pop .22s ease-out;
    user-select: none;
  }
  @keyframes pop {
    from { opacity: 0; transform: scale(.72) rotate(-5deg); }
    to { opacity: 1; transform: scale(1) rotate(0); }
  }
  .hint { text-align:center; color:#a83b70; padding: 10px; font-size: 13px; }
</style>
</head>
<body>
  <div class="toolbar">
    <button id="start">💗 Bắt đầu</button>
    <button id="stop">Dừng</button>
    <span id="status">Sẵn sàng</span>
  </div>
  <div id="playground"></div>
  <div class="hint">200 thông báo lần lượt xuất hiện ngẫu nhiên trong khung này.</div>

<script>
(() => {
  const area = document.getElementById('playground');
  const start = document.getElementById('start');
  const stop = document.getElementById('stop');
  const status = document.getElementById('status');
  let timer = null;
  let created = 0;
  let active = true;

  function stopRun() {
    if (timer !== null) clearInterval(timer);
    timer = null;
    active = false;
    status.textContent = 'Đã dừng (' + created + '/200)';
  }

  function addToast() {import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="iuChangahihii:3",
    page_icon="🌸",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #ffe0ef 0%, #ffc1dc 55%, #fff0f7 100%);
      }
      h1, p { color: #b83270; }
      .block-container { padding-top: 1.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌸 iuChangahihii:3")
st.caption("Nhấn Bắt đầu để xem 200 thông báo màu hồng xuất hiện ngẫu nhiên trên trang.")

html = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 610px;
    overflow: hidden;
    font-family: Arial, sans-serif;
    background: rgba(255,255,255,.28);
    border: 1px solid rgba(214, 51, 132, .18);
    border-radius: 22px;
  }
  .toolbar {
    position: sticky; top: 0; z-index: 100000;
    display: flex; justify-content: center; align-items: center;
    gap: 12px; padding: 16px;
    background: rgba(255,245,250,.92);
    backdrop-filter: blur(8px);
  }
  button {
    border: 0; border-radius: 999px; padding: 11px 22px;
    font-size: 15px; font-weight: 700; cursor: pointer;
  }
  #start { background: #d63384; color: white; }
  #stop { background: #ffe0ef; color: #a61e5c; }
  #status { color: #9b285e; font-size: 14px; min-width: 115px; }
  #playground { position: relative; height: 535px; overflow: hidden; }
  .toast {
    position: absolute;
    width: 220px; min-height: 58px;
    display: flex; align-items: center; justify-content: center;
    padding: 10px;
    border: 2px solid #ff8fbd; border-radius: 13px;
    background: linear-gradient(135deg, #fff7fb, #ffc6df);
    color: #c02670; font-size: 18px; font-weight: 800;
    box-shadow: 0 7px 18px rgba(173, 48, 105, .2);
    animation: pop .22s ease-out;
    user-select: none;
  }
  @keyframes pop {
    from { opacity: 0; transform: scale(.72) rotate(-5deg); }
    to { opacity: 1; transform: scale(1) rotate(0); }
  }
  .hint { text-align:center; color:#a83b70; padding: 10px; font-size: 13px; }
</style>
</head>
<body>
  <div class="toolbar">
    <button id="start">💗 Bắt đầu</button>
    <button id="stop">Dừng</button>
    <span id="status">Sẵn sàng</span>
  </div>
  <div id="playground"></div>
  <div class="hint">200 thông báo lần lượt xuất hiện ngẫu nhiên trong khung này.</div>

<script>
(() => {
  const area = document.getElementById('playground');
  const start = document.getElementById('start');
  const stop = document.getElementById('stop');
  const status = document.getElementById('status');
  let timer = null;
  let created = 0;
  let active = true;

  function stopRun() {
    if (timer !== null) clearInterval(timer);
    timer = null;
    active = false;
    status.textContent = 'Đã dừng (' + created + '/200)';
  }

  function addToast() {import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="iuChangahihii:3",
    page_icon="🌸",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #ffe0ef 0%, #ffc1dc 55%, #fff0f7 100%);
      }
      h1, p { color: #b83270; }
      .block-container { padding-top: 1.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌸 iuChangahihii:3")
st.caption("Nhấn Bắt đầu để xem 200 thông báo màu hồng xuất hiện ngẫu nhiên trên trang.")

html = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 610px;
    overflow: hidden;
    font-family: Arial, sans-serif;
    background: rgba(255,255,255,.28);
    border: 1px solid rgba(214, 51, 132, .18);
    border-radius: 22px;
  }
  .toolbar {
    position: sticky; top: 0; z-index: 100000;
    display: flex; justify-content: center; align-items: center;
    gap: 12px; padding: 16px;
    background: rgba(255,245,250,.92);
    backdrop-filter: blur(8px);
  }
  button {
    border: 0; border-radius: 999px; padding: 11px 22px;
    font-size: 15px; font-weight: 700; cursor: pointer;
  }
  #start { background: #d63384; color: white; }
  #stop { background: #ffe0ef; color: #a61e5c; }
  #status { color: #9b285e; font-size: 14px; min-width: 115px; }
  #playground { position: relative; height: 535px; overflow: hidden; }
  .toast {
    position: absolute;
    width: 220px; min-height: 58px;
    display: flex; align-items: center; justify-content: center;
    padding: 10px;
    border: 2px solid #ff8fbd; border-radius: 13px;
    background: linear-gradient(135deg, #fff7fb, #ffc6df);
    color: #c02670; font-size: 18px; font-weight: 800;
    box-shadow: 0 7px 18px rgba(173, 48, 105, .2);
    animation: pop .22s ease-out;
    user-select: none;
  }
  @keyframes pop {
    from { opacity: 0; transform: scale(.72) rotate(-5deg); }
    to { opacity: 1; transform: scale(1) rotate(0); }
  }
  .hint { text-align:center; color:#a83b70; padding: 10px; font-size: 13px; }
</style>
</head>
<body>
  <div class="toolbar">
    <button id="start">💗 Bắt đầu</button>
    <button id="stop">Dừng</button>
    <span id="status">Sẵn sàng</span>
  </div>
  <div id="playground"></div>
  <div class="hint">200 thông báo lần lượt xuất hiện ngẫu nhiên trong khung này.</div>

<script>
(() => {
  const area = document.getElementById('playground');
  const start = document.getElementById('start');
  const stop = document.getElementById('stop');
  const status = document.getElementById('status');
  let timer = null;
  let created = 0;
  let active = true;

  function stopRun() {
    if (timer !== null) clearInterval(timer);
    timer = null;
    active = false;
    status.textContent = 'Đã dừng (' + created + '/200)';
  }

  function addToast() {
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="iuChangahihii:3",
    page_icon="🌸",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp {
        background: linear-gradient(135deg, #ffe0ef 0%, #ffc1dc 55%, #fff0f7 100%);
      }
      h1, p { color: #b83270; }
      .block-container { padding-top: 1.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌸 iuChangahihii:3")
st.caption("Nhấn Bắt đầu để xem 200 thông báo màu hồng xuất hiện ngẫu nhiên trên trang.")

html = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    min-height: 610px;
    overflow: hidden;
    font-family: Arial, sans-serif;
    background: rgba(255,255,255,.28);
    border: 1px solid rgba(214, 51, 132, .18);
    border-radius: 22px;
  }
  .toolbar {
    position: sticky; top: 0; z-index: 100000;
    display: flex; justify-content: center; align-items: center;
    gap: 12px; padding: 16px;
    background: rgba(255,245,250,.92);
    backdrop-filter: blur(8px);
  }
  button {
    border: 0; border-radius: 999px; padding: 11px 22px;
    font-size: 15px; font-weight: 700; cursor: pointer;
  }
  #start { background: #d63384; color: white; }
  #stop { background: #ffe0ef; color: #a61e5c; }
  #status { color: #9b285e; font-size: 14px; min-width: 115px; }
  #playground { position: relative; height: 535px; overflow: hidden; }
  .toast {
    position: absolute;
    width: 220px; min-height: 58px;
    display: flex; align-items: center; justify-content: center;
    padding: 10px;
    border: 2px solid #ff8fbd; border-radius: 13px;
    background: linear-gradient(135deg, #fff7fb, #ffc6df);
    color: #c02670; font-size: 18px; font-weight: 800;
    box-shadow: 0 7px 18px rgba(173, 48, 105, .2);
    animation: pop .22s ease-out;
    user-select: none;
  }
  @keyframes pop {
    from { opacity: 0; transform: scale(.72) rotate(-5deg); }
    to { opacity: 1; transform: scale(1) rotate(0); }
  }
  .hint { text-align:center; color:#a83b70; padding: 10px; font-size: 13px; }
</style>
</head>
<body>
  <div class="toolbar">
    <button id="start">💗 Bắt đầu</button>
    <button id="stop">Dừng</button>
    <span id="status">Sẵn sàng</span>
  </div>
  <div id="playground"></div>
  <div class="hint">200 thông báo lần lượt xuất hiện ngẫu nhiên trong khung này.</div>

<script>
(() => {
  const area = document.getElementById('playground');
  const start = document.getElementById('start');
  const stop = document.getElementById('stop');
  const status = document.getElementById('status');
  let timer = null;
  let created = 0;
  let active = true;

  function stopRun() {
    if (timer !== null) clearInterval(timer);
    timer = null;
    active = false;
    status.textContent = 'Đã dừng (' + created + '/200)';
  }

  function addToast() {
