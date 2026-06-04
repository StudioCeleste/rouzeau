/* ============================================================
   CABINET ME LAURENCE ROUZEAU — Script partagé
   ============================================================ */

// Navigation sticky
const hd = document.getElementById('header');
addEventListener('scroll', () => hd.classList.toggle('scrolled', scrollY > 20));

// Menu mobile
const mob = document.getElementById('mob');
document.getElementById('burger').onclick = () => mob.classList.add('open');
document.getElementById('mobX').onclick = () => mob.classList.remove('open');
mob.querySelectorAll('a').forEach(a => a.onclick = () => mob.classList.remove('open'));

// Animations au scroll (IntersectionObserver)
const io = new IntersectionObserver(
  es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }),
  { threshold: .12 }
);
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Sélecteur de thème couleur
document.querySelectorAll('.theming button').forEach(b => b.onclick = () => {
  document.documentElement.dataset.theme = b.dataset.t;
  document.querySelectorAll('.theming button').forEach(x => x.classList.remove('on'));
  b.classList.add('on');
});

// Lien actif dans le menu
const p = location.pathname.split('/').pop();
document.querySelectorAll('.menu a').forEach(a => {
  if (a.getAttribute('href').startsWith(p) && p) a.classList.add('active');
});
