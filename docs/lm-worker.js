/* Model za prepoznavanje radi ovdje, izvan glavne niti, da se sučelje ne zamrzava.
   Poruke: init (učitaj ONNX Runtime), model (stvori sesiju), run (jedan pogled na sliku). */
let session = null;
const DO = {
  async init(m) {
    importScripts(m.ort);
    ort.env.wasm.numThreads = 1; ort.env.wasm.proxy = false; ort.env.wasm.wasmPaths = m.base;
    if (m.wasm) { const r = await fetch(m.wasm); if (!r.ok) throw new Error("wasm"); ort.env.wasm.wasmBinary = new Uint8Array(await r.arrayBuffer()); }
    return true;
  },
  async model(m) { session = await ort.InferenceSession.create(new Uint8Array(m.buf), { executionProviders: ["wasm"], graphOptimizationLevel: "all" }); return true; },
  async run(m) {
    const o = await session.run({ [session.inputNames[0]]: new ort.Tensor("float32", m.data, m.dims) });
    return new Float32Array(o[session.outputNames[0]].data);
  }
};
self.onmessage = async e => {
  const m = e.data;
  try { self.postMessage({ id: m.id, out: await DO[m.t](m) }); }
  catch (x) { self.postMessage({ id: m.id, err: String(x && x.message || x) || "greška" }); }
};
