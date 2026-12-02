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

  /* Guarda o idioma escolhido no switcher (lido pelo script do <head>). */
  Array.prototype.forEach.call(document.querySelectorAll(".lang a[hreflang]"), function(a){
    a.addEventListener("click", function(){ try { localStorage.setItem("alLang", a.getAttribute("data-lang")); } catch (e) {} });
  });
