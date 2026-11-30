  var CONTACTS = [
    { k:"E-mail", v:"alvinho.leal@live.com", href:"mailto:alvinho.leal@live.com" },
    { k:"WhatsApp", v:"(81) 99372-7854", href:"https://wa.me/5581993727854" },
    { k:"LinkedIn", v:"/in/alvaro-leal", href:"https://linkedin.com/in/alvaro-leal" },
    { k:"GitHub", v:"@alvarolealdel", href:"https://github.com/alvarolealdel" }
  ];
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c];});}
  function fill(id, items, tpl){ var el = document.getElementById(id); if (el) el.innerHTML = items.map(tpl).join(""); }

  fill("contactList", CONTACTS, function(c){
    return '<a class="crow" href="'+c.href+'" target="_blank" rel="noopener"><span><span class="k">'+esc(c.k)+'</span><br><span class="v">'+esc(c.v)+'</span></span><span class="arr">↗</span></a>';
  });

  document.getElementById("yr").textContent = new Date().getFullYear();

  (function(){
    var r = document.documentElement, KEY = "alvaroTheme";
    try { var saved = localStorage.getItem(KEY); if (saved === "light" || saved === "dark") r.setAttribute("data-theme", saved); } catch (e) {}
    document.getElementById("theme").addEventListener("click", function(){
      var cur = r.getAttribute("data-theme");
      if (!cur) cur = (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) ? "dark" : "light";
      var next = cur === "dark" ? "light" : "dark";
      r.setAttribute("data-theme", next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
    });
  })();
