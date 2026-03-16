
const state={mood:"study",lastResults:[]};
const moodGrid=document.getElementById("moodGrid");
const results=document.getElementById("results");
const status=document.getElementById("status");

moodGrid.addEventListener("click",(e)=>{
 const btn=e.target.closest(".mood"); if(!btn) return;
 document.querySelectorAll(".mood").forEach(x=>x.classList.remove("active"));
 btn.classList.add("active"); state.mood=btn.dataset.mood;
});

document.getElementById("findBtn").addEventListener("click",()=>getPlaces(true));
document.getElementById("demoBtn").addEventListener("click",()=>fetchPlaces(17.3850,78.4867));

function getPlaces(useGps=true){
 status.textContent="Getting location...";
 if(useGps && navigator.geolocation){
   let done=false;
   navigator.geolocation.getCurrentPosition((pos)=>{
     if(done) return; done=true;
     fetchPlaces(pos.coords.latitude,pos.coords.longitude);
   },()=>{
     if(done) return; done=true;
     status.textContent="Location failed. Using demo location.";
     fetchPlaces(17.3850,78.4867);
   },{timeout:5000});
   setTimeout(()=>{ if(!done){ done=true; status.textContent="Location timed out. Using demo location."; fetchPlaces(17.3850,78.4867);} },6000);
 } else {
   fetchPlaces(17.3850,78.4867);
 }
}

function fetchPlaces(lat,lng){
 status.textContent="Loading places...";
 fetch("/recommend",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({mood:state.mood,lat,lng})})
  .then(r=>r.json())
  .then(data=>{
    state.lastResults=data.results||[];
    renderResults(state.lastResults);
    status.textContent=`Found ${state.lastResults.length} places.`;
  })
  .catch(()=>{status.textContent="Failed to load places.";});
}

function renderResults(items){
 results.innerHTML="";
 const tpl=document.getElementById("cardTemplate");
 items.forEach(p=>{
   const node=tpl.content.cloneNode(true);
   node.querySelector(".img").src=p.image;
   node.querySelector(".name").textContent=p.name;
   node.querySelector(".desc").textContent=p.description;
   node.querySelector(".meta").textContent=`⭐ ${p.rating} • 📍 ${p.distance_km} km • ${p.address}`;
   node.querySelector(".nav").href=p.maps_url;
   node.querySelector(".open").addEventListener("click",()=>window.open(p.maps_url,"_blank"));
   results.appendChild(node);
 });
}
