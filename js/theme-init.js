// Tungi rejim: kompas-ui.js yuklamaydigan sahifalar uchun (2026-12-04). <head> da sinxron, miltillamaydi.
(function () { try { var t = localStorage.getItem("kompas_theme") || (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"); document.documentElement.setAttribute("data-theme", t); } catch (e) {} })();
