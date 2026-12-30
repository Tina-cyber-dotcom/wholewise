<!DOCTYPE html>
<html><head><title>WholeWise</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&family=Playfair+Display:wght@700&display=swap" rel="stylesheet">
<style>
body{font-family:'Fredoka',sans-serif;margin:0;background:#E8DCCB;color:#2E241B}
.phone{max-width:420px;margin:auto;background:#FBF6EE;min-height:100vh;padding:22px 20px 90px;box-sizing:border-box}
.top{display:flex;justify-content:space-between;font-size:14px}
h1{font-family:'Playfair Display',serif;font-size:38px;line-height:1.1;margin:18px 0 8px;color:#3B2416}
.small{color:#8A7A6A;font-size:15px}
.hero{width:100%;height:260px;object-fit:cover;border-radius:28px;margin:18px 0;filter:saturate(1.5)}
.btn{background:#3B2416;color:white;border:0;width:100%;padding:17px;border-radius:30px;font-family:'Fredoka';font-size:18px;cursor:pointer}
input{font-family:'Fredoka';width:100%;box-sizing:border-box;padding:15px 18px;border:0;border-radius:25px;background:white;margin:16px 0;font-size:16px;outline:none}
.cats{display:flex;gap:10px;overflow:auto;padding:5px 0}
.cat{background:white;padding:10px 18px;border-radius:20px;white-space:nowrap}
.cat:first-child{background:#3B2416;color:white}
h2{font-size:22px;margin:24px 0 12px}
.row{display:flex;gap:14px;overflow:auto;padding-bottom:8px}
.card{background:white;min-width:165px;border-radius:22px;padding:10px;box-shadow:0 8px 20px #0001}
.card img{width:100%;height:130px;object-fit:cover;border-radius:16px;filter:saturate(1.6)}
.card h3{margin:10px 4px 2px;font-size:17px}
.card p{margin:2px 4px;color:#8A7A6A;font-size:13px}
.price{display:flex;justify-content:space-between;align-items:center;margin:8px 4px}
.plus{background:#3B2416;color:white;width:30px;height:30px;border-radius:50%;display:grid;place-items:center}
.special{background:white;border-radius:22px;padding:12px;display:flex;gap:14px;align-items:center;margin-top:10px}
.special img{width:95px;height:85px;object-fit:cover;border-radius:16px;filter:saturate(1.6)}
.nav{position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:100%;max-width:420px;background:white;display:flex;justify-content:space-around;padding:16px 0;font-size:14px;border-radius:24px 24px 0 0;text-align:center}
</style></head>
<body>
<div class="phone">
<div class="top"><span>9:41</span><span>Skip →</span></div>
<h1>Eat Wise,<br>Good Mood ✨</h1>
<p class="small">Discover the best food, made for you.</p>
<img class="hero" src="https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800">
<button class="btn" onclick="document.getElementById('home').scrollIntoView({behavior:'smooth'})">Get Started →</button>
<div id="home">
<h1 style="font-size:30px">Good Morning,<br>Foodie 🤎</h1>
<input id="search" placeholder="🔍 Search your favourite food..." onkeyup="searchFood()">
<div class="cats"><div class="cat">🍽️ All</div><div class="cat">🔥 Choma</div><div class="cat">🍚 Pilau</div><div class="cat">🍕 Pizza</div><div class="cat">🍍 Fruits</div></div>
<h2>Popular Now</h2>
<div class="row">
<div class="card"><img src="https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=500"><h3>Nyama Choma</h3><p>Smoky & juicy</p><div class="price"><b>KSh 450</b><span class="plus">+</span></div></div>
<div class="card"><img src="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"><h3>Pilau</h3><p>Spiced rice & beef</p><div class="price"><b>KSh 300</b><span class="plus">+</span></div></div>
<div class="card"><img src="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=500"><h3>Pizza</h3><p>Cheesy & hot</p><div class="price"><b>KSh 800</b><span class="plus">+</span></div></div>
<div class="card"><img src="https://images.unsplash.com/photo-1553279768-865429fa0078?w=500"><h3>Mango</h3><p>Golden & juicy</p><div class="price"><b>KSh 100</b><span class="plus">+</span></div></div>
</div>
<h2>Special For You</h2>
<div class="special card" style="min-width:auto"><img src="https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=500"><div><h3>Chapati & Stew</h3><p>Soft, layered, tear it, dip it 🤤</p><b>KSh 250</b></div></div>
<div class="special card" style="min-width:auto"><img src="https://images.unsplash.com/photo-1550258987-190a2d41a8ba?w=500"><div><h3>Pineapple</h3><p>Sweet, tangy, fresh</p><b>KSh 150</b></div></div>
</div></div>
<div class="nav"><span>🏠<br>Home</span><span>🛒<br>Order</span><span>❤️<br>Favourite</span><span>👤<br>Profile</span></div>
<script>
function searchFood(){let w=document.getElementById('search').value.toLowerCase();document.querySelectorAll('.card').forEach(c=>{c.style.display=c.innerText.toLowerCase().includes(w)?'':'none';});}
</script>
</body></html>