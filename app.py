import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="iuChangahihii:3", page_icon="🌸", layout="wide")
st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #ffe0ef 0%, #ffc1dc 55%, #fff0f7 100%); }
.block-container { padding-top: 1rem; }
h1, p { color: #b83270; }
</style>
""", unsafe_allow_html=True)
st.title("🌸 iuChangahihii:3")
st.caption("Hiệu ứng tự chạy khi mở link. Có nút Dừng nếu muốn dừng lại.")

html = r"""
<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box} body{margin:0;min-height:610px;overflow:hidden;font-family:Arial,sans-serif;background:rgba(255,255,255,.28);border:1px solid rgba(214,51,132,.18);border-radius:22px}
.toolbar{position:sticky;top:0;z-index:100000;display:flex;justify-content:center;align-items:center;gap:12px;padding:14px;background:rgba(255,245,250,.94)}
button{border:0;border-radius:999px;padding:10px 20px;font-size:15px;font-weight:700;cursor:pointer}
#stop{background:#ffe0ef;color:#a61e5c} #status{color:#9b285e;font-size:14px;min-width:110px}
#playground{position:relative;height:535px;overflow:hidden}
.toast{position:absolute;width:220px;min-height:58px;display:flex;align-items:center;justify-content:center;padding:10px;border:2px solid #ff8fbd;border-radius:13px;background:linear-gradient(135deg,#fff7fb,#ffc6df);color:#c02670;font-size:18px;font-weight:800;box-shadow:0 7px 18px rgba(173,48,105,.2);animation:pop .22s ease-out}
@keyframes
pop{from{opacity:0;transform:scale(.72) rotate(-5deg)}to{opacity:1;transform:scale(1) rotate(0)}}
.hint{text-align:center;color:#a83b70;padding:9px;font-size:13px}
</style></head><body>
<div class="toolbar"><button id="stop">Dừng hiệu ứng</button><span id="status">Đang chuẩn bị...</span></div>
<div id="playground"></div><div class="hint">Hiệu ứng tự chạy khi mở trang. Tổng cộng 200 thông báo.</div>
<script>
(() => {
 const area=document.getElementById('playground'), stopButton=document.getElementById('stop'), status=document.getElementById('status');
 let timer=null, created=0, running=false;
 function stopRun(message){if(timer!==null)clearInterval(timer);timer=null;running=false;status.textContent=message||('Đã dừng ('+created+'/200)');}
 function addToast(){
  if(!running)return;
  if(created>=200){stopRun('Hoàn thành 200/200 💗');return;}
  const toast=document.createElement('div');toast.className='toast';toast.textContent='iuChangahihii:3 💗';
  const maxX=Math.max(0,area.clientWidth-220), maxY=Math.max(0,area.clientHeight-58);
  toast.style.left=Math.floor(Math.random()*(maxX+1))+'px';toast.style.top=Math.floor(Math.random()*(maxY+1))+'px';
  area.appendChild(toast);created++;status.textContent='Đang chạy: '+created+'/200';
  window.setTimeout(()=>toast.remove(),1900);
  if(created>=200)window.setTimeout(()=>stopRun('Hoàn thành 200/200 💗'),220);
 }
 function startAutomatically(){if(running)return;running=true;created=0;area.innerHTML='';status.textContent='Đang chạy: 0/200';addToast();timer=window.setInterval(addToast,140);}
 stopButton.addEventListener('click',()=>stopRun());
 // Tự chạy ngay khi người xem mở trang.
 startAutomatically();
})();
</script></body></html>
"""
components.html(html, height=650, scrolling=False)
