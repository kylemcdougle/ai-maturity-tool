(function(){var W=window,D=document,k='g3c-count-off',q=location.search,off=false;
try{if(q.indexOf('count=off')>-1)localStorage.setItem(k,'1');if(q.indexOf('count=on')>-1)localStorage.removeItem(k);off=localStorage.getItem(k)==='1'}catch(e){}
if(off||navigator.globalPrivacyControl||D.body.classList.contains('logged-in'))return;
W.dataLayer=W.dataLayer||[];W.gtag=function(){W.dataLayer.push(arguments)};W.gtag('js',new Date());W.gtag('config','G-YFJ2YS2W5D',{allow_google_signals:false,allow_ad_personalization_signals:false});
var s=D.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-YFJ2YS2W5D';D.head.appendChild(s)})();