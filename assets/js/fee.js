/* 신인 GFC 수수료 예시: 막대 → 지폐 묶음 그래프 */
(function(){
 var BASE=['#C9E6E2','#8EBDB7','#3E6B65'], GOLD=['#C9FBF4','#6FF2E1','#0D9488'];
 function bills(w,h,up,base){
  var bh=20,sk=14,n=Math.max(2,Math.floor((h-sk)/bh)),H=n*bh+sk+2,nb=base?Math.max(2,Math.floor((base-sk)/bh)):0,s='';
  for(var i=0;i<n;i++){
   var lower=(!up)||i<nb, p=lower?BASE:GOLD, band=lower?'#E0B85C':'#0B1F24';
   var yb=H-1-i*bh, yt=yb-bh+2, dx=(i%2?4:-2), x0=8+dx, x1=w-8-sk+dx, bx=(x0+x1)/2-11;
   s+='<rect x="'+x0+'" y="'+yt+'" width="'+(x1-x0)+'" height="'+(bh-2)+'" fill="'+p[1]+'"/>';
   for(var k=3;k<bh-2;k+=3)s+='<line x1="'+x0+'" x2="'+x1+'" y1="'+(yt+k)+'" y2="'+(yt+k)+'" stroke="'+p[2]+'" stroke-opacity=".45"/>';
   s+='<path d="M'+x1+' '+yt+' L'+(x1+sk)+' '+(yt-sk*.6)+' L'+(x1+sk)+' '+(yb-2-sk*.6)+' L'+x1+' '+(yb-2)+' Z" fill="'+p[2]+'"/>';
   s+='<rect x="'+bx+'" y="'+yt+'" width="22" height="'+(bh-2)+'" fill="'+band+'"/>';
   if(i===n-1){s+='<path d="M'+x0+' '+yt+' L'+(x0+sk)+' '+(yt-sk*.6)+' L'+(x1+sk)+' '+(yt-sk*.6)+' L'+x1+' '+yt+' Z" fill="'+p[0]+'"/>';
    s+='<path d="M'+bx+' '+yt+' L'+(bx+sk)+' '+(yt-sk*.6)+' L'+(bx+22+sk)+' '+(yt-sk*.6)+' L'+(bx+22)+' '+yt+' Z" fill="'+band+'" opacity=".85"/>';}
  }
  return {svg:'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+H+'" viewBox="0 0 '+w+' '+H+'" aria-hidden="true">'+s+'</svg>',H:H,L:n*bh+1};
 }
 function draw(){
  document.querySelectorAll('.fee').forEach(function(fee){
   var bs=fee.querySelectorAll('.bar b'); if(bs.length<2)return;
   var bars=fee.querySelector('.bars'), w=Math.min(170,Math.round(bars.clientWidth*.3));
   bs.forEach(function(b){if(!b.dataset.p)b.dataset.p=b.style.height;b.style.height=b.dataset.p;});
   var h1=bs[0].getBoundingClientRect().height, h2=bs[1].getBoundingClientRect().height;
   var r1=bills(w,h1,false,0), r2=bills(w,h2,true,h1);
   [[bs[0],r1],[bs[1],r2]].forEach(function(x){var b=x[0],i=b.querySelector('i');var o=b.querySelector('svg');if(o)o.remove();b.insertAdjacentHTML('afterbegin',x[1].svg);b.classList.add('billed');b.style.height=x[1].H+'px';});
   var ln=bars.querySelector('.fee-ln')||bars.appendChild(Object.assign(document.createElement('div'),{className:'fee-ln'}));
   ln.style.bottom=r1.L+'px';
   var br=bs[1].parentNode.querySelector('.fee-br')||bs[1].parentNode.appendChild(Object.assign(document.createElement('div'),{className:'fee-br'}));
   br.style.bottom=r1.L+'px'; br.style.height=Math.max(0,r2.H-r1.L)+'px';
   var rise=fee.querySelector('.rise'); if(rise){rise.style.height=Math.max(60,r1.L-6)+'px';}
  });
 }
 if(document.readyState!=='loading')draw();else document.addEventListener('DOMContentLoaded',draw);
 window.addEventListener('load',draw);
 var t;window.addEventListener('resize',function(){clearTimeout(t);t=setTimeout(draw,150);});
})();
