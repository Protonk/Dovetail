// No audio is fetched or recorded. Each event starts with a new phase.
// Six short PCM buffers suffice for every possible bar at a given tempo.
const rate = 24000;
const sin = Math.sin;
const turn = 2 * Math.PI;

export function stroke(note, bass, length) {
  const samples = new Float32Array(Math.round(length * rate));
  const key = note === "down" ? 293.6647679 : 440;
  for (let i = 0; i < samples.length; i++) {
    const t = i / rate;
    const rest = (samples.length - 1 - i) / rate;
    const fade = Math.min(1, rest / .04);
    // Short woodblock on each of the seven beats.
    let value = .108 * Math.exp(-67*t) * (sin(turn*1318*t) + .35*sin(turn*2077*t));
    if (note) {
      const x = turn * key * t;
      const hit = (1 - Math.exp(-385*t)) * Math.exp(-5.8*t) * fade;
      value += .218 * hit * (sin(x) + .16*sin(1.002*x) +
        Math.exp(-4*t)*(.36*sin(2.001*x) + .12*sin(3.005*x)));
    }
    if (bass) {
      // A D2 pluck. Include D3 and upper partials for small phone speakers.
      const x = turn * (73.41619198*t + .06*(1-Math.exp(-100*t)));
      const body = (1-Math.exp(-320*t))*Math.exp(-4.8*t)*fade;
      value += .365 * body * (sin(x) + .66*sin(2*x) +
        Math.exp(-3*t)*(.43*sin(3*x) + .22*sin(4*x)));
    }
    samples[i] = value;
  }
  return samples;
}

export class Transport {
  constructor(onBeat, onEnd, onError) {
    this.onBeat = onBeat;
    this.onEnd = onEnd;
    this.onError = onError;
    this.buffers = new Map();
    this.loop = false;
    this.bpm = 120;
    this.generation = 0;
  }

  async start(bars) {
    this.stop();
    const generation = this.generation;
    try {
      // The context must be created and resumed inside the tap on iOS.
      const Context = window.AudioContext || window.webkitAudioContext;
      if (!this.ctx && navigator.audioSession) {
        try { navigator.audioSession.type = "playback"; } catch { /* Use the browser default. */ }
      }
      this.ctx ??= new Context();
      const ctx = this.ctx;
      this.bars = bars;
      await ctx.resume();
      if (generation !== this.generation) return;
      this.gain = ctx.createGain();
      this.gain.gain.value = .82;
      this.gain.connect(ctx.destination);
      this.index = 0;
      this.beats = [];
      this.next = ctx.currentTime + .045;
      this.tick();
      this.timer = setInterval(() => this.tick(), 22);
    } catch (error) {
      if (generation !== this.generation) return;
      this.stop();
      this.onError(error);
    }
  }

  // Schedule from the audio clock. JavaScript timers only refill the queue.
  tick() {
    const now = this.ctx.currentTime;
    if (now > this.next + .12 && this.index < this.bars.length*7) {
      this.stop();
      return;
    }
    while (this.next < now + .09) {
      if (this.index === this.bars.length*7) {
        if (this.loop) this.index = 0;
        else break;
      }
      const bar = this.bars[Math.floor(this.index / 7)];
      const beat = this.index % 7;
      const duration = 60 / this.bpm;
      const note = bar.notes[beat];
      const bass = bar.slot === beat + 1;
      const key = [this.bpm, note, bass].join("/");
      if (!this.buffers.has(key)) {
        const pcm = stroke(note, bass, duration);
        const buffer = this.ctx.createBuffer(1, pcm.length, rate);
        buffer.copyToChannel(pcm, 0);
        this.buffers.set(key, buffer);
      }
      const source = this.ctx.createBufferSource();
      source.buffer = this.buffers.get(key);
      source.connect(this.gain);
      source.start(this.next);
      this.beats.push({id:bar.id, beat, bass, note, time:this.next, duration});
      this.next += duration;
      this.index++;
    }
    const event = this.beats[0];
    if (event && event.time <= now) this.onBeat(this.beats.shift());
    if (this.index === this.bars.length*7 && now >= this.next && !this.loop) this.stop();
  }

  stop() {
    this.generation++;
    clearInterval(this.timer);
    if (this.gain) {
      const now = this.ctx.currentTime;
      const gain = this.gain;
      gain.gain.setTargetAtTime(0, now, .006);
      setTimeout(() => gain.disconnect(), 60);
      this.gain = null;
    }
    if (this.bars) {
      this.bars = null;
      this.onEnd();
    }
  }
}
