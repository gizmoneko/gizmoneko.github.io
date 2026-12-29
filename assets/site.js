"use strict";
{
  const up = document.currentScript.dataset.up;
  const all = (s, e = document) => [...e.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // short films run only while they can be seen, and never by themselves for people who want no movement
  const runs = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? e.target.play().catch(() => {}) : e.target.pause()), {threshold: .3});
  for (const v of all("video[data-loop]")) calm ? v.controls = true : runs.observe(v);

  // YouTube is loaded only when somebody presses play
  const play = (id, at = 0) => {
    const a = document.querySelector(`[data-tube="${id}"]`);
    if (!a) return false;
    const f = document.createElement("iframe");
    f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&start=${at}`;
    f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
    f.allowFullscreen = true;
    f.title = "Film on YouTube";
    a.replaceChildren(f);
    a.scrollIntoView({block: "center", behavior: calm ? "auto" : "smooth"});
    return true;
  };
  const plain = e => !(e.ctrlKey || e.metaKey || e.shiftKey || e.button);
  for (const a of all("[data-tube]")) a.onclick = e => { if (plain(e) && play(a.dataset.tube)) e.preventDefault(); };
  for (const a of all("[data-at]")) a.onclick = e => { if (plain(e) && play(a.dataset.at, parseInt(new URL(a.href).searchParams.get("t")))) e.preventDefault(); };
  for (const a of all('a[href*="youtube.com"]')) { a.target = "_blank"; a.rel = "noopener"; }

  // on a narrow screen the products scroll sideways: start at the one you are reading
  const tab = document.querySelector(".bar [aria-current]");
  if (tab) tab.parentElement.scrollLeft = tab.offsetLeft - tab.parentElement.offsetLeft - (tab.parentElement.clientWidth - tab.offsetWidth) / 2;

  // the list at the side shows where you are; on a phone it starts closed
  const list = document.querySelector(".toc details");
  if (list) {
    if (matchMedia("(max-width: 940px)").matches) list.open = false;
    const links = new Map(all(".toc a").map(a => [a.hash.slice(1), a]));
    const heads = all("main h2, main h3");
    const mark = () => {
      let now = heads[0];
      for (const h of heads) if (h.getBoundingClientRect().top < 140) now = h; else break;
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = heads.at(-1);
      for (const [id, a] of links) a.classList.toggle("on", id === now.id);
    };
    addEventListener("scroll", mark, {passive: true});
    mark();
  }

  // search over all products
  const box = document.querySelector(".find input"), hits = document.querySelector(".hits");
  let data;
  const here = document.querySelector(".bar [aria-current]")?.getAttribute("href").replace(up, "").replace("/", "");
  const names = Object.fromEntries(all(".bar nav a").map(a => [a.getAttribute("href").replace(up, "").replace("/", ""), a.textContent]));
  const look = async () => {
    const words = box.value.toLowerCase().split(/\s+/).filter(Boolean);
    hits.hidden = !words.length;
    if (!words.length) return;
    data ??= await (await fetch(up + "assets/search.json")).json();
    const found = data.map(s => {
      const title = s[2].toLowerCase(), text = s[3].toLowerCase();
      return [words.every(w => title.includes(w) || text.includes(w)) ? words.filter(w => title.includes(w)).length + 1 + (s[0] === here) * .5 : 0, s];
    }).filter(x => x[0]).sort((a, b) => b[0] - a[0]).slice(0, 9);
    hits.replaceChildren(...found.map(([, [page, id, title]]) => {
      const a = document.createElement("a"), b = document.createElement("b"), s = document.createElement("span");
      a.href = `${up}${page}/#${id}`; a.onclick = () => { hits.hidden = true; };
      b.textContent = title; s.textContent = names[page]; a.append(b, s);
      return a;
    }));
    if (!found.length) { const p = document.createElement("p"); p.textContent = "Nothing found. Try one word."; hits.append(p); }
  };
  box.oninput = look;
  box.onfocus = look;
  box.onkeydown = e => { if (e.key === "Enter") hits.querySelector("a")?.click(); if (e.key === "ArrowDown") { e.preventDefault(); hits.querySelector("a")?.focus(); } };
  document.addEventListener("keydown", e => {
    if (e.key === "Escape") { hits.hidden = true; box.blur(); }
    if (e.key === "/" && document.activeElement !== box) { e.preventDefault(); box.focus(); }
  });
  document.addEventListener("click", e => { if (!e.target.closest(".find")) hits.hidden = true; });
}
