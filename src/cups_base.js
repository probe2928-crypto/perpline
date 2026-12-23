
(function(){var C=window.__CUP,RM=matchMedia('(prefers-reduced-motion:reduce)').matches,fine=matchMedia('(pointer:fine)').matches;
var cv=document.querySelector('.ch canvas');
if(cv&&!RM){var c=cv.getContext('2d'),W,H,P=[],dpr=Math.min(2,devicePixelRatio||1);
 function rs(){W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;c.setTransform(dpr,0,0,dpr,0,0);}rs();addEventListener('resize',rs);
 for(var i=0;i<80;i++)P.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.8+.4,s:Math.random()*.45+.12,a:Math.random()*6.28});
 var vis=true;new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(cv);
 (function t(){if(vis){c.clearRect(0,0,W,H);P.forEach(function(p){p.y-=p.s;p.a+=.02;if(p.y<-5){p.y=H+5;p.x=Math.random()*W;}c.globalAlpha=.3+.35*Math.sin(p.a);c.fillStyle=C.dot;c.beginPath();c.arc(p.x,p.y,p.r,0,6.283);c.fill();});}requestAnimationFrame(t);})();}
var cd=document.getElementById('cd'),cl=document.getElementById('cdL');function pad(n){return(n<10?'0':'')+n}
function tick(){var n=Date.now(),s=Date.parse(C.start),e=Date.parse(C.end),t,l;if(n<s){t=s-n;l='Cup starts in';}else if(n<e){t=e-n;l='Cup ends in';}else{t=0;l='Cup finished';}
 var d=Math.floor(t/864e5),h=Math.floor(t%864e5/36e5),m=Math.floor(t%36e5/6e4),x=Math.floor(t%6e4/1e3);cl.textContent=l;
 cd.innerHTML=[[d,'days'],[pad(h),'hrs'],[pad(m),'min'],[pad(x),'sec']].map(function(a){return'<div><b>'+a[0]+'</b><small>'+a[1]+'</small></div>'}).join('');}
tick();setInterval(tick,1000);
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.count!==undefined)cu(e.target);});},{threshold:.15});
document.querySelectorAll('.rv,[data-count],.lad,.cf .g div').forEach(function(el){io.observe(el)});
function cu(el){var to=+el.dataset.count,pre=el.dataset.pre||'',suf=el.dataset.suf||'',t0=null;if(RM){el.innerHTML=pre+to.toLocaleString('en-US')+suf;return;}
 (function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1600),v=Math.round(to*(1-Math.pow(1-p,3)));el.innerHTML=pre+v.toLocaleString('en-US')+suf;if(p<1)requestAnimationFrame(f);})(performance.now());}
if(fine&&!RM){document.querySelectorAll('.tile').forEach(function(t){t.addEventListener('mousemove',function(e){var r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;t.style.setProperty('--mx',x*100+'%');t.style.setProperty('--my',y*100+'%');t.style.transform='perspective(900px) rotateX('+((.5-y)*6)+'deg) rotateY('+((x-.5)*8)+'deg)';});t.addEventListener('mouseleave',function(){t.style.transform='';});});
 document.querySelectorAll('.yb').forEach(function(b){b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.15)+'px,'+((e.clientY-r.top-r.height/2)*.25)+'px)';});b.addEventListener('mouseleave',function(){b.style.transform='';});});
 }
var cp=document.getElementById('cpy');if(cp)cp.addEventListener('click',function(){var t=document.getElementById('tmpl').innerText;try{navigator.clipboard.writeText(t);cp.textContent='Copied ✓';setTimeout(function(){cp.textContent='Copy message'},1800);}catch(e){}});

if(C.heats){var now=Date.now();document.querySelectorAll('.heat').forEach(function(h,k){var a=Date.parse(C.heats[k][0]+'T00:00:00Z'),b=Date.parse(C.heats[k][1]+'T00:00:00Z'),st=h.querySelector('.st'),p=now<a?0:now>=b?100:(now-a)/(b-a)*100;h.querySelector('.tl').style.setProperty('--p',p+'%');if(now>=b){st.textContent='Finished';}else if(now>=a){st.textContent='Live now';st.classList.add('live');}});}

var ch=document.querySelector('.ch');if(ch&&fine&&!RM)ch.addEventListener('mousemove',function(e){var r=ch.getBoundingClientRect();ch.style.setProperty('--sx',(e.clientX-r.left)+'px');ch.style.setProperty('--sy',(e.clientY-r.top)+'px');});
})();
