{
const LOGO='__LOGO__',st=document.getElementById('ex-stories');
if(st){const who=`<div class="who"><img src="${LOGO}" alt="">el_postresuki</div>`;
const S=[
 {bg:'#7A0A1C',c:'#F7EEDD',p:'30%',h:`<img src="__HEARTC__" alt="" style="width:46%;position:relative"><b>Pedidos<br>abiertos</b><small>Agenda tu fecha<br>con 1 a 5 días</small><span class="pill">ESCRÍBENOS</span>`},
 {ph:'__F1__',c:'#F7EEDD',p:'55%',bot:1,h:`<b>Mini cake</b><small>Para 1 a 2 personas</small><span class="pill">DESDE $220</span>`},
 {bg:'#FBF6EC',c:'#7A0A1C',p:'70%',h:`<b>¿Cómo<br>pedir?</b><ol><li>1 · Mándanos mensaje</li><li>2 · Cotizamos tu idea</li><li>3 · ¡Pasa por él!</li></ol><small style="color:#3B1A14">WhatsApp 33 2384 5782</small>`},
 {ph:'__F3__',c:'#F7EEDD',p:'40%',bot:1,h:`<b>Cupcakes<br>con foto</b><span class="pill">$300</span>`},
 {bg:'#EBB7B0',c:'#7A0A1C',p:'85%',h:`<img src="__PMV__" alt="Postresuki" style="width:78%;position:relative"><b>Hora<br>dulce</b><img src="__HEARTV__" alt="" style="width:40%;position:relative"><small>Un detallito bien dulce</small>`},
 {ph:'__F2__',c:'#F7EEDD',p:'20%',bot:1,h:`<b>Pastelukis<br>de 2 pisos</b><small>Cotiza el tuyo</small>`}];
st.innerHTML=S.map(s=>`<div class="ex-st${s.bot?' bot':''}" style="background:${s.bg||'#000'};color:${s.c}">${s.ph?`<img class="ph" src="${s.ph}" alt=""><span class="shade"></span>`:''}<span class="bar" style="--p:${s.p}"></span>${s.bg&&s.bg!=='#7A0A1C'?who.replace('class="who"','class="who" style="color:#3B1A14;text-shadow:none"'):who}${s.h}</div>`).join('');}
}
