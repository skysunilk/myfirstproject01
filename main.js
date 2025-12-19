// mobile menu toggle
document.addEventListener('DOMContentLoaded', function(){
    var btn = document.querySelector('.menu-toggle');
    var nav = document.querySelector('.main-nav');
    if(btn && nav){
      btn.addEventListener('click', function(){
        if(nav.style.display === 'block') nav.style.display = 'none';
        else nav.style.display = 'block';
      });
    }
  });
  let slides = document.querySelectorAll(".slide");
let index = 0;

setInterval(() => {
  slides[index].classList.remove("active");
  index = (index + 1) % slides.length;
  slides[index].classList.add("active");
}, 4000);
