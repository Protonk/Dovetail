import {bars, perform, read, slot, wrap} from "./album.js";
import {score} from "./score.js";
import {Transport} from "./sound.js";

const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const use = name => '<svg aria-hidden="true"><use href="#' + name + '"/></svg>';
const changeIcon = (element, icon) => element.querySelector("use").setAttribute("href", "#" + icon);
const state = {a:6, b:1, late:false, bpm:120};
const ids = ["a", "b"];
const step = 360 / 7;
const decks = {};
let playing = null;
let meterTimer;
let noticeTimer;

function xy(degrees, r) {
  const angle = degrees * Math.PI / 180;
  return [180 + r*Math.sin(angle), 180 - r*Math.cos(angle)].map(n => n.toFixed(3));
}

function segment(i, inner=125) {
  const middle = i*step;
  const from = middle - step/2 + .58, to = middle + step/2 - .58;
  return [
    "M",xy(from,176), "A176,176 0 0 1",xy(to,176),
    "L",xy(to,inner), "A",inner,inner,"0 0 0",xy(from,inner), "Z"
  ].join(" ");
}

function buildDeck(id) {
  const root = $("#" + id);
  const bar = "bar " + id.toUpperCase();
  const pad = "face-" + id;
  const sectors = Array.from({length:7}, (_, i) => {
    const angle = i * step;
    const [x,y] = xy(angle,148);
    return `<g role="button" aria-label="${bar}, bass on beat ${i+1}" class="segment" data-slot="${i+1}" tabindex="-1">
      <path class="pad" fill="url(#${pad})" d="${segment(i)}"/>
      <text class="num" x="${x}" y="${y}" dy=".345em">${i+1}</text>
      <path class="mark" d="M${xy(angle,166)} L${xy(angle,171)}"/>
      <path d="${segment(i,56)}" fill="transparent"/>
    </g>`;
  }).join("");
  const ticks = Array.from({length:98}, (_, i) => {
    const a = i * step / 14;
    return `M${xy(a,i%7===0?114:118)} L${xy(a,121)}`;
  }).join("");
  root.innerHTML = `<div class="platter">
    <svg class="ring" role="group" aria-label="Bass position for ${bar}" viewBox="0 0 360 360">
      <defs>
        <linearGradient id="${pad}" x1="0" x2=".3" y1="0" y2="1">
          <stop stop-color="#42464b"/><stop offset="1" stop-color="#2d3035"/>
        </linearGradient>
      </defs>
      <circle cx="180" cy="180" r="123" fill="#191b1f"/>
      <path d="${ticks}" stroke-width="1.25" stroke="#969696"/>
      ${sectors}
    </svg>
    <div class="record"></div><div class="arm" aria-hidden="true"></div>
    <button class="label" aria-label="Play ${bar} alone" title="Play ${bar} alone">
      <b>${id.toUpperCase()}</b>${use("play")}
    </button>
  </div>
  <div class="nudges">
    <button aria-label="Move ${bar} bass one beat earlier">${use("left")}</button>
    <output></output>
    <button aria-label="Move ${bar} bass one beat later">${use("right")}</button>
  </div>`;
  const pads = all("#"+id+" .segment");
  const label = root.querySelector(".label");
  pads.forEach((el,i) => {
    el.addEventListener("click", () => setSlot(id, i+1));
    el.addEventListener("keydown", e => {
      const value = {ArrowLeft:i, ArrowDown:i, ArrowRight:i+2, ArrowUp:i+2,
        Home:1, End:7, " ":i+1, Enter:i+1}[e.key];
      if (value === undefined) return;
      e.preventDefault();
      setSlot(id, slot(value));
      pads[state[id]-1].focus({preventScroll:true});
    });
  });
  label.addEventListener("click", () => listen(id));
  all("#"+id+" .nudges button").forEach((el,i) =>
    el.addEventListener("click", () => setSlot(id,slot(state[id]+(i?1:-1)))));
  decks[id] = {root, label, pads, output:root.querySelector("output"), arm:root.querySelector(".arm")};
}

const transport = new Transport(onBeat, stopUI, err => {
  console.error(err);
  $("#error").textContent = "Audio couldn’t start. Check your sound settings and tap Play again.";
  $("#error").hidden = false;
});

function stopUI() {
  playing = null;
  clearTimeout(meterTimer);
  for (const id of ids) {
    decks[id].root.classList.remove("audible");
    decks[id].pads.forEach(el => el.classList.remove("lit"));
    meter(id, 0);
  }
  all(".strip i").forEach(el => el.classList.remove("tick"));
  showPlaying();
}

function showPlaying() {
  $("#both span").textContent = playing === "both" ? "Stop" : "Play both";
  $("#both").setAttribute("aria-pressed",playing === "both");
  changeIcon($("#both"),playing === "both" ? "stop" : "play");
  for (const id of ids) {
    const label = decks[id].label;
    changeIcon(label, playing === id ? "stop" : "play");
    label.title = playing === id ? "Stop" : "Play bar " + id.toUpperCase() + " alone";
    label.setAttribute("aria-label", label.title);
  }
  $("#playing").textContent = !playing ? "Stopped" : playing === "both" ?
    "Playing A then B" : "Playing bar " + playing.toUpperCase();
}

function meter(id, count) {
  const tower = $("#level-" + id).children;
  for (let i=0;i<tower.length;i++) tower[i].classList.toggle("on",i<count);
}

function onBeat({id,beat,note,bass,duration}) {
  for (const other of ids) {
    const deck = decks[other];
    deck.root.classList.toggle("audible",id===other);
    deck.pads.forEach((pad,i) => pad.classList.toggle("lit", id===other && i===beat));
    meter(other, 0);
  }
  const level = bass ? 12 : note==="up" ? 9 : note ? 7 : 3;
  meter(id, level);
  clearTimeout(meterTimer);
  meterTimer = setTimeout(() => meter(id,Math.floor(level/3)), duration*380);
  $(".strip").style.setProperty("--led",id==="a"?"var(--orange)":"var(--mint)");
  all(".strip i").forEach((el,i) => el.classList.toggle("tick",i<=beat));
}

function start(which) {
  $("#error").hidden = true;
  if (playing) transport.stop();
  playing = which;
  showPlaying();
  const tracks = bars(state.a, state.b, state.late);
  transport.start(tracks.filter(bar => which==="both" || bar.id===which));
}
function listen(which) {
  if (playing === which) transport.stop();
  else start(which);
}

function setSlot(id, number) {
  if (number===state[id]) return;
  state[id] = number;
  render();
  // Never splice an old bass and a new bass into a single performance.
  if (playing && (playing === id || playing === "both")) start(playing);
}

function describe() {
  const {a,b,late} = state;
  const answer = read(a,b,late);
  const words = ["", "one beat", "two beats", "three beats"];
  const distance = wrap(b-a+3)-3;
  const shift = distance ? words[Math.abs(distance)] + (distance > 0 ? " later" : " earlier") : "";
  const title = answer ? ["Only Alice moved.", "Both moved.", "Neither moved.", "Only Bob moved."][answer.code+2]
                       : "No moves fit.";
  const explain = late ? "One beat comes from the late count. " : "";
  $("#answer").textContent = title;
  const observed = distance === 0 ?
    (late ? "Bob’s move cancels the late count. Both bars sound alike." :
     "The bars sound alike. If B were a replay of A, all four pairs of moves would fit.") :
    "The bass lands " + shift + " in B, from beat " + a + " to beat " + b + ".";
  $("#why").textContent = answer ? observed :
    "Beat " + a + " to beat " + b + " is out of reach with this count. Set a player’s move to try another pair.";
  $("#late").setAttribute("aria-checked",late);
  $("#latenote").textContent = late ? "Same sound. The drummer adds one beat." :
      "Keep the sound. Change what it tells you.";
  for (const name of ["alice","bob"]) {
    all("#"+name+" button").forEach((el,i) =>
      el.setAttribute("aria-pressed",Boolean(answer && answer[name]===Boolean(i))));
  }
  const residue = wrap(a-b+Number(late));
  $("#arithmetic").textContent = "Your bars give " + a + " − " + b + (late ? " + 1" : "") +
    " ≡ " + residue + " (mod 7). " + (answer ? "So k = " + answer.code + ". " + title :
    "No k in {−2, −1, 0, 1} fits.");
  $("#witness").textContent = answer ? "For n = 2, the reference turns at 2 and the second walk at " +
    (Number(score.takes[answer.code].start)+2) + ". " + explain + "The listener only needs the two bass positions and the count convention." :
    "This pair of bass positions has no witness among the four movements with the current count.";
}

function wave() {
  let lines = "";
  for (const id of ids) {
    const color = id==="a" ? "#ed5d30" : "#148272";
    for (let i=0;i<10;i++) {
      let d = "";
      for (let x=0;x<=320;x+=2) {
        const t = x/320;
        const z = t*2*Math.PI;
        const phase = (state[id]-1)*step*Math.PI/180;
        const envelope = Math.sin(Math.PI*t)**1.35;
        const y = 46 + envelope*(35+i*.55)*Math.sin(z*2.5+phase+(i-4.5)*.155) + (i-4.5)*.8;
        d += (x ? "L" : "M") + x + " " + y.toFixed(1);
      }
      lines += '<path opacity=".84" stroke="'+color+'" d="'+d+'"/>';
    }
  }
  $("#wave").innerHTML = lines;
}

function render() {
  for (const id of ids) {
    const n = state[id];
    const {pads, output, arm} = decks[id];
    pads.forEach((pad,i) => {
      pad.setAttribute("aria-pressed", i===n-1);
      pad.setAttribute("tabindex",i===n-1?"0":"-1");
    });
    output.textContent = "Beat "+n;
    arm.style.setProperty("--angle", (n-1)*step+"deg");
  }
  transport.bpm = state.bpm;
  $("#speed").textContent = state.bpm;
  $("#slower").disabled = state.bpm <= 60;
  $("#faster").disabled = state.bpm >= 180;
  $("#repeat").setAttribute("aria-pressed",transport.loop);
  $("#copybox").hidden = true;
  $("#notice").textContent = "";
  describe();
  wave();
}

function openSheet(id) {
  const d = $("#"+id);
  transport.stop();
  d.showModal();
  d.scrollTop = 0;
}
function loadSettings() {
  const p = new URLSearchParams(location.search);
  function number(name,min,max,fallback) {
    const n = Number(p.get(name));
    return Number.isInteger(n) && n>=min && n<=max ? n : fallback;
  }
  state.a = number("a",1,7,6);
  state.b = number("b",1,7,1);
  state.late = p.get("late")==="1";
  state.bpm = number("bpm",60,180,120);
  if (state.bpm%10) state.bpm = 120;
  transport.loop = p.get("loop")==="1";
}

async function share() {
  const url = new URL(location.pathname,location.href);
  url.search = new URLSearchParams({a:state.a,b:state.b,late:+state.late,bpm:state.bpm,loop:+transport.loop});
  const link = url.href;
  try {
    if (navigator.share) {
      await navigator.share({title:"Seven Beats · Dovetail",url:link});
      return;
    }
    await navigator.clipboard.writeText(link);
    $("#notice").textContent = "Link copied.";
    clearTimeout(noticeTimer);
    noticeTimer = setTimeout(()=>$("#notice").textContent="",3200);
  } catch (error) {
    if (error.name === "AbortError") return;
    $("#copybox").hidden = false;
    const field = $("#copybox input");
    field.value = link;
    field.focus();
    field.select();
  }
}

for (const id of ids) buildDeck(id);
all(".vu>div").forEach(el => el.innerHTML="<i></i>".repeat(12));
$(".strip").innerHTML="<i></i>".repeat(7);
$("#both").onclick = () => listen("both");
$("#repeat").onclick = () => {
  transport.loop = !transport.loop;
  render();
};
$("#slower").onclick = () => {state.bpm=Math.max(60,state.bpm-10);render()};
$("#faster").onclick = () => {state.bpm=Math.min(180,state.bpm+10);render()};
$("#late").onclick = () => {
  // Change the listener's premise only. No call to the audio transport.
  state.late = !state.late;
  render();
};
for (const name of ["alice","bob"]) {
  all("#"+name+" button").forEach((el,i) => el.onclick = () => {
    const pair = read(state.a,state.b,state.late) ?? {alice:false,bob:false};
    pair[name]=Boolean(i);
    setSlot("b",perform(state.a,pair.alice,pair.bob,state.late));
  });
}
$("#reset").onclick = () => {
  transport.stop();
  Object.assign(state,{a:6,b:1,late:false,bpm:120});
  transport.loop=false;
  render();
};
$("#share").onclick = share;
all("[data-open]").forEach(el => el.onclick = () => openSheet(el.dataset.open));
all("dialog").forEach(el => {
  el.querySelector(".close").onclick = () => el.close();
  el.addEventListener("click", e => {if(e.target===el) el.close()});
});
all("[data-example]").forEach(el => el.onclick = () => {
  $("#guide").close();
  const b = {equal:6,slip:1,impossible:2}[el.dataset.example];
  Object.assign(state,{a:6,b,late:false});
  render();
  start("both");
});
document.addEventListener("visibilitychange", () => {
  if (document.hidden) transport.stop();
});
window.addEventListener("pagehide", () => transport.stop());
loadSettings();
render();
showPlaying();
