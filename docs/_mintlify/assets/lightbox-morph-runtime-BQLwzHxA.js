import{a as e}from"./rolldown-runtime-BWaJ3C7D.js";import{tr as t}from"./initial-vendor-DBTi5pi3.js";import{a as n,c as r,d as i,f as a,h as o,i as s,l as c,m as l,n as u,o as d,p as f,r as p,s as m,t as h,u as g}from"./image-zoom-qpCAADn7.js";import{t as _}from"./is-firefox-B1fzz3Cv.js";import{d as v,n as y,s as b}from"./lightbox-css-vars-5Fe5KFj-.js";var x=e(t(),1),S=1e3,C=50,w=0,T=0,E=!1,D=!1,O,k=!1,A=-1/0,j,M=!1,N=``;function P(){w===0&&!D&&O===void 0&&ee()}function F(){D=!0}function I(e){e.cancelable&&e.preventDefault()}function L(e){e.touches.length>0||(D=!1,P())}function R(e){k!==e&&(k=e,document.removeEventListener(`wheel`,z,{capture:!0}),document.addEventListener(`wheel`,z,{capture:!0,passive:e}))}function z(e){clearTimeout(O),O=setTimeout(B,S);let t=e.timeStamp-A;A=e.timeStamp,j!==void 0&&(e.timeStamp-j<C&&(M=!0),j=void 0),k||(w===0&&e.target!==document.documentElement&&(!M||t>=C)?R(!0):(e.cancelable&&e.preventDefault(),e.stopPropagation()))}function B(){O=void 0,P()}function V(){if(E)return;E=!0,D=!1;let e=document.documentElement;N=e.style.overscrollBehaviorX,e.style.overscrollBehaviorX=`none`,document.addEventListener(`touchstart`,F,{capture:!0,passive:!0}),document.addEventListener(`touchmove`,I,{capture:!0,passive:!1}),document.addEventListener(`touchend`,L,{capture:!0,passive:!0}),document.addEventListener(`touchcancel`,L,{capture:!0,passive:!0}),document.addEventListener(`wheel`,z,{capture:!0,passive:!1})}function ee(){E&&(E=!1,k=!1,j=void 0,M=!1,clearTimeout(O),O=void 0,document.documentElement.style.overscrollBehaviorX=N,document.removeEventListener(`touchstart`,F,{capture:!0}),document.removeEventListener(`touchmove`,I,{capture:!0}),document.removeEventListener(`touchend`,L,{capture:!0}),document.removeEventListener(`touchcancel`,L,{capture:!0}),document.removeEventListener(`wheel`,z,{capture:!0}))}function te(e){if(typeof document>`u`)return()=>{};w+=1,V(),e===`close`&&(j=performance.now()),R(!1);let t=T,n=!1;return()=>{n||t!==T||(n=!0,--w,P())}}var H=e=>Number(e.toFixed(4)),U=(e,t,n)=>e+(t-e)*n;function ne(e){let[t=0,n=t,r=t,i=n]=e.trim().split(/\s+/).map(e=>Number.parseFloat(e)).filter(e=>Number.isFinite(e)&&e>=0);return[t,n,r,i]}function re(e,t){return t>0?e/t:0}function ie(e,t,n,r){let{w0:i,h0:a,w:o,h:s,w1:c,h1:l}=r,u=Math.min(i,a),d=Math.min(c,l),f=Math.min(o,s),p=o>0?o:1,m=s>0?s:1,h=e.map((e,r)=>U(re(e,u),re(t[r],d),n)*f),g=h.map(e=>H(e*c/p)),_=h.map(e=>H(e*l/m));return`${g.map(e=>`${e}px`).join(` `)} / ${_.map(e=>`${e}px`).join(` `)}`}var W=`data-ramka-vt-composited`,G=`data-ramka-vt-composited-css`,K={group:`ramka-vt-cm-group`,radius:`ramka-vt-cm-radius`,old:`ramka-vt-cm-old`,new:`ramka-vt-cm-new`},ae=16;function q(e,t){return`${e}-${t}`}var J=null,oe=0,Y=null,se=null;function ce(){if(oe=0,J)for(;J.cssRules.length>0;)J.deleteRule(J.cssRules.length-1)}function le(){typeof document<`u`&&o()&&(Y!=null&&(clearTimeout(Y),Y=null),J?oe>=ae&&ce():(J=new CSSStyleSheet,document.adoptedStyleSheets=[...document.adoptedStyleSheets,J],oe=0))}function ue(){return oe>=ae&&ce(),oe++}function de(){J&&J.cssRules.length!==0&&(Y!=null&&clearTimeout(Y),Y=setTimeout(()=>{Y=null,document.documentElement.hasAttribute(G)||document.documentElement.hasAttribute(b.viewTransition)||ce()},1500))}function fe(e){if(o()){J||le();for(let t of e)J.insertRule(t,J.cssRules.length)}else se?.release(),se=l(e.join(`
`),`data-ramka-vt-composited-css`)}var pe=`inset: 0 auto auto 0 !important;`,X=`::view-transition-group(${s})`,me=`::view-transition-old(${s})`,he=`::view-transition-new(${s})`;function ge(){return typeof window<`u`&&window.__RAMKA_VT_COMPOSITED__!==!1}function _e(){return typeof window<`u`&&`GestureEvent`in window}function ve(e,t,n,r){let i=n===`borderRadius`?`border-radius`:`transform`;return`@keyframes ${e} {
${t.map((e,a)=>{let o=r&&(a===0||a===t.length-1)?` ${r}`:``;return`${(e.offset*100).toFixed(3)}% { ${i}: ${String(e[n])};${o} }`}).join(`
`)}
}`}function ye(){f(`data-ramka-vt-composited-style`,()=>`
:root[${W}]${X} {
  animation: none !important;
  transform-origin: 0 0 !important;
}
:root[${W}]:not([${b.crossfade}])${me},
:root[${W}]:not([${b.crossfade}])${he} {
  width: auto !important;
  height: auto !important;
  ${pe}
  transform-origin: 0 0 !important;
  animation: none !important;
}
`)}function be(){let e=`
  animation-duration: var(${y.vtDuration}, ${h.default.duration}ms) !important;
  animation-timing-function: linear !important;
  animation-delay: 0s !important;
  animation-fill-mode: both !important;`,t=e=>{let t=`:root[${G}="${e}"]`,n=`${t}:not([${b.crossfade}])`;return`
${t}${X} {
  animation-name: ${q(K.group,e)}, ${q(K.radius,e)} !important;
}
${n}${me} {
  animation-name: ${q(K.old,e)} !important;
}
${n}${he} {
  animation-name: ${q(K.new,e)} !important;
}`};f(`data-ramka-vt-composited-css-static`,()=>`
:root[${G}]${X} {
  transform-origin: 0 0 !important;${e}
}
:root[${G}]:not([${b.crossfade}])${me},
:root[${G}]:not([${b.crossfade}])${he} {
  ${pe}
  transform-origin: 0 0 !important;${e}
}
${Array.from({length:ae},(e,n)=>t(n)).join(`
`)}
`)}var Z=.001;function xe(e){if(typeof e!=`string`)return null;let t=e.trim(),n=/^matrix\(([^)]+)\)$/.exec(t);if(n){let e=n[1].split(`,`).map(e=>Number.parseFloat(e));if(e.length!==6||e.some(e=>!Number.isFinite(e)))return null;let[t,r,i,a,o,s]=e;return Math.abs(r)>Z||Math.abs(i)>Z||t<=0||a<=0?null:{sx:t,sy:a,tx:o,ty:s}}if(n=/^matrix3d\(([^)]+)\)$/.exec(t),n){let e=n[1].split(`,`).map(e=>Number.parseFloat(e));return e.length!==16||e.some(e=>!Number.isFinite(e))||[e[1],e[2],e[3],e[4],e[6],e[7],e[8],e[9],e[11],e[14]].some(e=>Math.abs(e)>Z)||Math.abs(e[10]-1)>Z||Math.abs(e[15]-1)>Z||e[0]<=0||e[5]<=0?null:{sx:e[0],sy:e[5],tx:e[12],ty:e[13]}}return null}function Q(e){if(typeof e!=`string`)return null;let t=Number.parseFloat(e);return Number.isFinite(t)&&t>0?t:null}var Se=1.5;function Ce(e,t,n,r){if(!r.isConnected||Math.abs(e.sx-1)>Z||Math.abs(e.sy-1)>Z)return null;let i;try{i=r.getBoundingClientRect()}catch{return null}return!(i.width>0&&i.height>0)||Math.abs(i.width-t)>Se||Math.abs(i.height-n)>Se||Math.abs(i.left-e.tx)<=Se&&Math.abs(i.top-e.ty)<=Se?null:{sx:1,sy:1,tx:i.left,ty:i.top}}var $=e=>Number(e.toFixed(4));function we(e,t,n){ge()&&e.ready&&e.ready.then(()=>Te(e,t,n??null)).catch(()=>{})}function Te(e,t,n){let r=document.documentElement,i=r.hasAttribute(b.crossfade);if(typeof document.getAnimations!=`function`)return;let a=document.getAnimations().filter(e=>e.effect?.pseudoElement===X).find(e=>(e.animationName??``).startsWith(`-ua-view-transition-group-anim`));if(!a||!a.effect)return;let o=a.effect,s=[];try{s=o.getKeyframes()}catch{s=[]}let c=s.find(e=>(e.computedOffset??e.offset??0)===0);if(!c)return;let l=xe(c.transform),u=Q(c.width),d=Q(c.height);if(!l||u==null||d==null)return;let f=o.getComputedTiming(),m=typeof f.duration==`number`?f.duration:NaN;if(!Number.isFinite(m)||m<=0)return;let{duration:h,ease:g}=p(),v=a.currentTime,y=typeof v==`number`&&Number.isFinite(v)?Math.max(0,Math.min(v,m)):0,x=s.find(e=>(e.computedOffset??e.offset)===1),S=x?xe(x.transform):null,C=x?Q(x.width):null,w=x?Q(x.height):null;if(!S||C==null||w==null){a.pause(),a.currentTime=m;let e=getComputedStyle(r,X);if(S=xe(e.transform),C=Q(e.width),w=Q(e.height),!S||C==null||w==null){a.currentTime=0,a.play();return}}if(n&&_e()){let e=r.getAttribute(b.viewTransition);e===`opening`?l=Ce(l,u,d,n)??l:e===`closing`&&(S=Ce(S,C,w,n)??S)}let T=getComputedStyle(r,X),E=T.transformOrigin.split(` `).map(e=>Number.parseFloat(e)),D=Number.parseFloat(T.width),O=Number.parseFloat(T.height),k=Number.isFinite(E[0])&&Number.isFinite(D)&&D>0?E[0]/D:.5,A=Number.isFinite(E[1])&&Number.isFinite(O)&&O>0?E[1]/O:.5;a.cancel();let j=_e();j||(ye(),r.setAttribute(W,``));let M=ne(t?.from??``),N=ne(t?.to??``),P=[...M,...N].some(e=>e>0),F=Math.min(120,Math.max(24,Math.round(h/8))),I=[],L=[],R=[],z=[],B=(e,t,n)=>e+(t-e)*n,V=l,ee=S,te=e=>{let t=B(u,C,e),n=B(d,w,e),r=B(V.sx,ee.sx,e),i=B(V.sy,ee.sy,e),a=B(V.tx,ee.tx,e),o=B(V.ty,ee.ty,e),s=t*r,c=n*i,l=a+k*t*(1-r),f=o+A*n*(1-i),p=null;P&&(p=ie(M,N,e,{w0:u,h0:d,w:t,h:n,w1:C,h1:w}));let m=(e,r)=>{let i=Math.max(t/e,n/r),a=(t-i*e)/2*C/t,o=(n-i*r)/2*w/n;return`translate(${$(a)}px, ${$(o)}px) scale(${$(i*C/t)}, ${$(i*w/n)})`};return{group:`translate(${$(l)}px, ${$(f)}px) scale(${$(s/C)}, ${$(c/w)})`,radius:p,old:m(u,d),new:m(C,w)}};for(let e=0;e<=F;e++){let t=e/F,n=te(g(t));I.push({offset:t,transform:n.group}),P&&L.push({offset:t,borderRadius:n.radius}),i||(R.push({offset:t,transform:n.old}),z.push({offset:t,transform:n.new}))}let H=e=>({duration:h,easing:`linear`,fill:`both`,pseudoElement:e}),U=[];if(j){be();let e=ue(),t=[ve(q(K.group,e),I,`transform`),ve(q(K.radius,e),P?L:[],`borderRadius`)];i||t.push(ve(q(K.old,e),R,`transform`,`width: ${$(u)}px; height: ${$(d)}px;`),ve(q(K.new,e),z,`transform`,`width: ${$(C)}px; height: ${$(w)}px;`)),fe(t),r.setAttribute(G,String(e))}else{try{U.push(r.animate(I,H(X))),P&&U.push(r.animate(L,H(X))),i||(U.push(r.animate(R,H(me))),U.push(r.animate(z,H(he))))}catch{for(let e of U)e.cancel();r.removeAttribute(W),a.currentTime=0,a.play();return}let e=document.timeline?.currentTime,t=_()&&typeof e==`number`;for(let n of U)t?n.startTime=e-y:y>0&&(n.currentTime=y)}e.finished.finally(()=>{for(let e of U)e.cancel();r.removeAttribute(W),r.removeAttribute(G),de()})}function Ee(e){let t=e.trim();return t!==``&&t.toLowerCase()!==`none`}function De(e){let t=e.style;if(t&&Ee(t.getPropertyValue(`view-transition-name`)))return!0;let n=e.styleSheet;if(n&&Oe(n))return!0;let r=e.cssRules;if(r){for(let e of Array.from(r))if(De(e))return!0}return!1}function Oe(e){let t;try{t=e.cssRules}catch{return!1}for(let e of Array.from(t))if(De(e))return!0;return!1}function ke(e){for(let t of e)if(Oe(t))return!0;return!1}var Ae=null;function je(e){return`${e.styleSheets.length}/${e.adoptedStyleSheets?.length??0}`}function Me(e=document){if(e.querySelector(`[style*="view-transition-name"]`))return!0;let t=je(e);if(Ae&&Ae.key===t)return Ae.result;let n=ke(Array.from(e.styleSheets))||ke(e.adoptedStyleSheets??[]);return Ae={key:t,result:n},n}function Ne(e){return document.startViewTransition(e)}var Pe=8,Fe=1e3;function Ie(){let e=typeof window<`u`?window.visualViewport:null;return{innerW:window.innerWidth,innerH:window.innerHeight,vvH:e?.height??null,scrollX:Math.round(window.scrollX),scrollY:Math.round(window.scrollY)}}function Le(e){return`${e.innerW}x${e.innerH}|vv:${e.vvH??`n`}|s:${e.scrollX},${e.scrollY}`}function Re(e){return e.vvH==null||Math.abs(e.innerH-e.vvH)<=1}function ze(){return typeof navigator<`u`&&/jsdom/i.test(navigator.userAgent)?Promise.resolve():new Promise(e=>{let t=performance.now(),n=Le(Ie()),r=0,i=()=>{let a=Ie(),o=Le(a),s=Re(a),c=performance.now()-t;o===n&&s?r+=1:(n=o,r=0),r>=Pe||c>=Fe&&s||c>=Fe*1.5?e():requestAnimationFrame(i)};requestAnimationFrame(i)})}function Be(){return typeof navigator<`u`&&/jsdom/i.test(navigator.userAgent)?!1:g()}function Ve(e,t=200){if(!e)return Promise.resolve();let n=e.tagName===`IMG`?e:e.querySelector(`img`);return!n||!(`decode`in n)||n.complete&&n.naturalWidth>0?Promise.resolve():new Promise(e=>{let r=!1,i=()=>{r||(r=!0,e())};n.decode().then(i,i),setTimeout(i,t)})}function He(e){if(!e)return null;let t=e.tagName===`IMG`?e:e.querySelector(`img`);return!t||!(`decode`in t)||t.complete&&t.naturalWidth>0?null:t}function Ue(e){if(!e)return!1;let t=e.getBoundingClientRect();return t.width>0&&t.height>0}function We(e,t){return e===`both`?!0:t===`opening`?e===`open`:e===`close`}function Ge(e){let t=[],n=``,r=0;for(let i of e)i===`(`?r+=1:i===`)`&&(r=Math.max(0,r-1)),/\s/.test(i)&&r===0?(n&&t.push(n),n=``):n+=i;return n&&t.push(n),t}var Ke=1e9;function qe(e,t,n){let r=e.trim().toLowerCase();if(!r)return 0;if(/infinity/i.test(r))return Ke;if(r.endsWith(`%`)){let e=Number.parseFloat(r);return Number.isFinite(e)?Math.max(0,n*e/100):Ke}let i=Number.parseFloat(r);if(!Number.isFinite(i))return Ke;if(r.endsWith(`rem`)){let e=Number.parseFloat(getComputedStyle(document.documentElement).fontSize)||16;return Math.max(0,i*e)}if(r.endsWith(`em`)){let e=Number.parseFloat(getComputedStyle(t).fontSize)||16;return Math.max(0,i*e)}return Math.max(0,i)}function Je(e){return Math.round(e*100)/100}function Ye(e){let t=getComputedStyle(e).borderRadius.trim();if(!t)return`0px`;let{width:n,height:r}=e.getBoundingClientRect();if(!(n>0&&r>0))return`0px`;let i=Ge(t.split(`/`)[0].trim());if(i.length===0)return`0px`;let[a,o=a,s=a,c=o]=i,[l,u,d,f]=[a,o,s,c].map(t=>qe(t,e,n)),p=Math.min(1,n/(l+u),n/(f+d),r/(u+d),r/(l+f)),[m,h,g,_]=[l,u,d,f].map(e=>Je(e*p)),v;return v=_===h?g===m?h===m?[m]:[m,h]:[m,h,g]:[m,h,g,_],v.map(e=>`${e}px`).join(` `)}function Xe(e,t){e.setAttribute(b.viewTransitionPreset,u(t)?t:`default`)}var Ze=.5,Qe=1;function $e(e){let t=e.offsetWidth,n=e.offsetHeight;if(!(t>0&&n>0))return{horizontal:!1,vertical:!1};let r=document.documentElement.clientWidth,i=document.documentElement.clientHeight;return{horizontal:t>=r-Ze,vertical:n>=i-Ze}}function et(e){if(!_())return null;let t=$e(e);if(!t.horizontal&&!t.vertical)return null;let n=e.closest(`[${v.slide}]`)??e,r=n.style.paddingLeft,i=n.style.paddingRight,a=n.style.paddingTop,o=n.style.paddingBottom,s=getComputedStyle(n),c=Qe;return t.horizontal&&(n.style.paddingLeft=`${(parseFloat(s.paddingLeft)||0)+c}px`,n.style.paddingRight=`${(parseFloat(s.paddingRight)||0)+c}px`),t.vertical&&(n.style.paddingTop=`${(parseFloat(s.paddingTop)||0)+c}px`,n.style.paddingBottom=`${(parseFloat(s.paddingBottom)||0)+c}px`),e.offsetWidth,()=>{n.style.paddingLeft=r,n.style.paddingRight=i,n.style.paddingTop=a,n.style.paddingBottom=o}}var tt=0;function nt(e,t,n){let r=Me();return e.setAttribute(b.viewTransition,t),Xe(e,n.preset),n.useCrossfade&&e.setAttribute(b.crossfade,``),r&&e.setAttribute(b.viewTransitionIsolate,``),le(),++tt}function rt(e){e.style.setProperty(`view-transition-name`,s,`important`)}function it(e){e.style.removeProperty(`view-transition-name`)}function at(e,t){t===tt&&(e.removeAttribute(b.viewTransition),e.removeAttribute(b.crossfade),e.removeAttribute(b.viewTransitionPreset),e.removeAttribute(b.viewTransitionIsolate))}function ot(e){let t=async()=>{let{decodeMaxWait:t,onBeforeOpenRef:i,beforeOpenAbortRef:a,triggerAt:o,triggerMorphElementsRef:s,activeItemElementRef:l,itemMorphElementsRef:u,openingTriggerIndexRef:f,openingTriggerElementRef:p,closeGenRef:h,commitPrepare:g,commitReveal:_,commitAbortPrepare:v}=e(),y=document.documentElement,b=h.current,S=te(`open`),C=new AbortController;a.current=C;let w=f.current,T=p.current??o(w)?.element,E=T?c(T,s.current):null,D=We(T?.dataset.crossfade,`opening`),O=E?Ye(E):null;(0,x.flushSync)(g);let k=!1;if(t>0){let n=l.current,i=n?r(n,u.current):null;if(He(i)&&(await Ve(i,t),k=!0,e().closeGenRef.current!==b)){a.current===C&&(a.current=null),S();return}}let A=i.current;if(A){let t=l.current,n=m(t,u.current,e().destinationMorphElementRef.current);try{await A({destination:n,signal:C.signal}),k=!0}catch{a.current===C&&(a.current=null),e().closeGenRef.current===b&&(0,x.flushSync)(v),S();return}if(a.current===C&&(a.current=null),e().closeGenRef.current!==b){S();return}if(C.signal.aborted){(0,x.flushSync)(v),S();return}}else a.current===C&&(a.current=null);if(Be()&&(await ze(),k=!0,e().closeGenRef.current!==b)||d()&&(await n(k?1:2),e().closeGenRef.current!==b)){S();return}let j=l.current,M=m(j,u.current,e().destinationMorphElementRef.current),N=!!E&&Ue(M),P=N?Ye(M):null,F=nt(y,`opening`,{useCrossfade:!N||D,preset:e().transitionPreset});N&&rt(E);let I=null,L=Ne(()=>{N&&it(E),(0,x.flushSync)(_);let t=l.current;if(N){let n=m(t,u.current,e().destinationMorphElementRef.current);n&&(rt(n),I=et(n))}t&&t.setAttribute(`data-skip-fade`,``)});N&&we(L,{from:O,to:P},E),L.finished.finally(()=>{if(S(),I?.(),I=null,e().closeGenRef.current!==b)return;let t=e(),n=t.activeItemElementRef.current,r=m(n,t.itemMorphElementsRef.current,t.destinationMorphElementRef.current);r&&it(r),at(y,F),t.scrollTriggerOnOpenComplete(),t.onOpenComplete()})},o=()=>{let t=e().closeGenRef.current,n=te(`close`);d()?requestAnimationFrame(()=>{e().closeGenRef.current===t?s(t,n):n()}):s(t,n)},s=(t,n)=>{let{scrollTriggerIntoView:r,triggerAt:o,resolveCloseTriggerIndex:s,triggerMorphElementsRef:l,activeItemElementRef:u,itemMorphElementsRef:d,destinationMorphElementRef:f,commitClose:p}=e(),h=document.documentElement,g=u.current,v=m(g,d.current,f.current),y=o(s()),b=y?.element,S=b?c(b,l.current):null,C=!!S&&!!v,w=!C||y?.standIn||We(b?.dataset.crossfade,`closing`),T=C?Ye(v):null,E=C?Ye(S):null,D=nt(h,`closing`,{useCrossfade:w,preset:e().transitionPreset});if(_()){let t=e().activeZoomRef.current;t&&t.getZoom()>1&&t.reset(!0)}let O=null;C&&(O=et(v),rt(v));let k=Ne(()=>{O?.(),O=null,C&&it(v),(0,x.flushSync)(p);let e=i(r,`onClose`);e&&a(b,e),C&&rt(S)});C&&we(k,{from:T,to:E},S),k.finished.finally(()=>{n(),O?.(),O=null,C&&it(S),at(h,D),e().closeGenRef.current===t&&e().onCloseComplete(b)})};return{open:t,close:o}}var st=`data-ramka-lightbox-vt-styles`;function ct(){let e=b.viewTransition,t=b.viewTransitionIsolate,n=b.crossfade,r=y,i=h.default,a=`::view-transition-group(${s})`,o=`::view-transition-old(${s})`,c=`::view-transition-new(${s})`,l=`var(${r.vtDuration}, ${i.duration}ms)`,u=`var(${r.vtEasing}, ${i.cssEasing})`,d=`var(${r.vtCrossfadeCloseEasing}, ${i.cssCrossfadeCloseEasing})`,f=`var(${r.vtRootEasing}, ${i.cssRootEasing})`,p=`calc(${l} * 0.48)`;return`
/* Isolate the lightbox morph from the rest of the page. startViewTransition
   captures the WHOLE document, so any consumer element carrying its own
   view-transition-name would be lifted into a separate group and painted on
   the VT layer over the backdrop. Neutralize every name while the morph runs;
   the morph target re-declares its name inline with !important, which
   outranks this author-!important rule on specificity.

   Armed via its own attribute \u2014 NOT ${e} \u2014 and only when the page actually
   declares foreign names (see vt-name-isolation.ts). Flipping a root
   attribute that a universal descendant rule keys on invalidates style for
   the entire document \u2014 at 20k elements that's a ~120ms restyle at capture
   and another ~60ms at teardown, in every engine. Pages with no names to
   neutralize (the overwhelmingly common case) skip that bill entirely. */
:root[${t}] * {
  view-transition-name: none !important;
}

${Object.entries(h).map(([e,t])=>`
:root[${b.viewTransitionPreset}="${e}"]::view-transition {
  ${r.vtDuration}: ${t.duration}ms;
  ${r.vtEasing}: ${t.cssEasing};
  ${r.vtCrossfadeCloseEasing}: ${t.cssCrossfadeCloseEasing};
  ${r.vtRootEasing}: ${t.cssRootEasing};
}`).join(`
`)}

/* Hard-cut snapshot opacities, by phase (see the hard-cut rules below and
   applyMorphState for the rationale). Published on the ::view-transition
   pseudo instead of inline on <html> \u2014 see the preset-timing comment above.
   Under crossfade the opacity vars are inert anyway (the crossfade rules
   override the consuming 'opacity' declarations with 'revert !important'),
   so they can be keyed on the phase attribute alone. */
:root[${e}]::view-transition {
  ${r.morphOldOpacity}: 1;
}

:root[${e}="opening"]::view-transition {
  ${r.morphNewOpacity}: 1;
}

:root[${e}="closing"]::view-transition {
  ${r.morphNewOpacity}: 0;
}

/* The morph-target hide rule (opacity zero plus its during-VT transition
   kill) is NOT in this sheet: it must exist before any morph runs \u2014 a page
   that server-renders an open lightbox has a morph target but no transition
   yet \u2014 so Lightbox.Trigger delivers it eagerly. See morph-target-hide.ts. */

@media (prefers-reduced-motion: no-preference) {
  /* Root snapshot cross-fade \u2014 the page-behind transition. Kept as a SINGLE
     root group: WebKit rasterizes each named group on the CPU. Lightbox
     chrome (thumbnails, zoom controls) fades with this snapshot \u2014 never as
     its own fullscreen named group. */
  :root[${e}]::view-transition-old(root),
  :root[${e}]::view-transition-new(root) {
    animation-duration: ${l};
    animation-timing-function: ${f};
  }

  /* The group owns clipping for the whole transition. Its border-radius is
     animated only by the composited morph (passed in as values, never via
     vars on <html> \u2014 those restyle the whole document in WebKit); the stock
     fallback morph keeps square corners. */
  ${a} {
    overflow: hidden;
    animation-duration: ${l};
    animation-timing-function: ${u};
    animation-fill-mode: both;
    z-index: 2;
  }

  /* Hard-cut default (Trigger omits crossfade). Cover keeps same-image crops
     coherent; kill the UA dissolve and drive opacity from library vars. */
  ${o},
  ${c} {
    object-fit: cover;
    width: 100%;
    height: 100%;
    animation: none !important;
    mix-blend-mode: normal;
  }

  ${o} {
    opacity: var(${r.morphOldOpacity}, 1);
  }

  ${c} {
    opacity: var(${r.morphNewOpacity}, 0);
  }

  /* Dissolve path (Trigger crossfade): restore the UA fade, plus-lighter
     blend, fill so circular triggers don't balloon under cover. Re-timed to
     the preset vars so the dissolve runs on the morph's clock (the UA
     default would end at 250ms, mid-morph). Open uses the morph ease-out so
     the destination appears promptly while the group grows; close uses a
     modest ease-out (not the morph curve \u2014 that flashes a stretched trigger
     in the first frames, and a strong ease-in holds the item too long).
     Both phases share one complementary 1\u21920 / 0\u21921 pair on a shorter window
     so the outgoing snapshot is gone before the size settle (a face or +N
     overlay must not ghost until t=1). Do not delay one snapshot relative
     to the other \u2014 that leaves a window where opacities no longer sum to 1.

     Fill-mode both: the UA fades run with fill none, so a finished fade
     snaps the old snapshot back to its base opacity of 1 \u2014 and the
     composited group replacement can outlive the fades by a frame (its
     animations attach one style flush later), which painted a fully-opaque
     trigger snapshot blended over the item for that frame. Holding the end
     state closes the gap. */
  :root[${n}]${o},
  :root[${n}]${c} {
    object-fit: fill;
    mix-blend-mode: plus-lighter;
    animation: revert !important;
    animation-duration: ${p} !important;
    animation-timing-function: ${u} !important;
    animation-fill-mode: both !important;
    opacity: revert;
  }

  :root[${e}="closing"][${n}]${o},
  :root[${e}="closing"][${n}]${c} {
    animation-timing-function: ${d} !important;
  }
}
`}function lt(){f(st,ct,!0)}var ut=8,dt=2;function ft(e,t,n){let r=0,i=0,a=null,o=()=>{if(t.aborted)return;r+=1;let s=e()?.getBoundingClientRect();s&&(i=a&&s.top===a.top&&s.left===a.left&&s.width===a.width&&s.height===a.height?i+1:0,a=s),i>=dt||r>=ut?n():requestAnimationFrame(o)};requestAnimationFrame(o)}export{ot as createViewTransitionMorph,lt as ensureVtStructuralStyles,ft as waitForStableTrigger};