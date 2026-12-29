// Optional distant geometry for this library's rigid, indexed GLBs.
// Run with Node 22+ and meshoptimizer 1.3.0. Does not modify game/art.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const assert = require("node:assert/strict");
const ROOT = path.resolve(__dirname, "..");
const project = path.join(ROOT, "game");
const source = path.join(project, "art");
const valueOf = (flag, fallback) => {
    const i = process.argv.indexOf("--" + flag);
    if (i < 0) return fallback;
    assert(process.argv[i + 1], "Missing value for " + flag);
    return process.argv[i + 1];
};
const folder = path.resolve(valueOf("out", path.join(project, "distance")));
const filter = valueOf("only", "").split(",").filter(Boolean);
const minimum = Number(valueOf("minimum", "6000"));
const reduction = Number(valueOf("ratio", ".105"));
const tolerance = Number(valueOf("tolerance", ".0175"));
assert(reduction > 0 && reduction < 1 && tolerance > 0 && minimum >= 0);
const types = {5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array};
const width = {SCALAR:1, VEC2:2, VEC3:3, VEC4:4};

function derive(file, opt, limit) {
    const raw = fs.readFileSync(file);
    assert.equal(raw.toString("ascii", 0, 4), "glTF");
    const jsonLen = raw.readUInt32LE(12);
    const gl = JSON.parse(raw.toString("utf8", 20, 20 + jsonLen));
    const oldViews = gl.bufferViews, start = 28 + jsonLen;
    const chunks = [];
    let size = 0, initial = 0, final = 0, error = 0;
    const align = () => {
        if (size % 4) {
            const extra = 4 - size % 4;
            chunks.push(Buffer.alloc(extra));
            size += extra;
        }
    };
    function get(i) {
        const a = gl.accessors[i], v = oldViews[a.bufferView];
        assert(!v.byteStride && !a.sparse);
        const off = start + (v.byteOffset || 0) + (a.byteOffset || 0);
        return new types[a.componentType](raw.buffer, raw.byteOffset + off, a.count * width[a.type]);
    }
    function put(i, values) {
        const a = gl.accessors[i], v = gl.bufferViews[a.bufferView];
        align();
        a.count = values.length / width[a.type];
        a.byteOffset = 0;
        if (a.min || a.max) {
            assert.equal(a.type,"VEC3");
            a.min=[Infinity,Infinity,Infinity];
            a.max=[-Infinity,-Infinity,-Infinity];
            for(let j=0;j<values.length;j++) {
                a.min[j%3]=Math.min(values[j],a.min[j%3]);
                a.max[j%3]=Math.max(values[j],a.max[j%3]);
            }
        }
        v.byteOffset = size;
        v.byteLength = values.byteLength;
        chunks.push(Buffer.from(values.buffer, values.byteOffset, values.byteLength));
        size += v.byteLength;
    }
    gl.bufferViews = oldViews.map(v => ({...v}));
    const seen = new Set();
    for (const mesh of gl.meshes) {
        for (const p of mesh.primitives) {
            const attrs = p.attributes;
            const pos = get(attrs.POSITION), normals = get(attrs.NORMAL), rgb = get(attrs.COLOR_0);
            const src = get(p.indices);
            let ix = new Uint32Array(src);
            initial += ix.length / 3;
            if (ix.length > 54*3) {
                const target = 3 * Math.max(32, Math.round(ix.length * reduction / 3));
                const attrs = new Float32Array(pos.length*2);
                for(let j=0; j<pos.length/3; j++) {
                    for(let k=0;k<3;k++) {
                        attrs[6*j+k] = normals[3*j+k];
                        attrs[6*j+3+k] = Math.sqrt(rgb[4*j+k]/65535.0);
                    }
                }
                const [simp, err] = opt.simplifyWithAttributes(ix, pos, 3, attrs, 6,
                    [.16,.16,.16,.72,.72,.72], null,
                    target, limit, ["Permissive","Prune","RegularizeLight"]);
                if (simp.length && Number.isFinite(err)) {
                    ix = simp;
                    error = Math.max(error,err);
                }
            }
            const [map, count] = opt.compactMesh(ix);
            final += ix.length/3;
            for (const attr of Object.values(attrs)) {
                assert(!seen.has(attr), "Expected a dedicated attribute per primitive");
                seen.add(attr);
                const a = gl.accessors[attr];
                const data = get(attr);
                const n = width[a.type];
                const values = new types[a.componentType](count*n);
                for(let i=0;i<data.length/n;i++) {
                    if (i >= map.length || map[i] >= count) continue;
                    for(let j=0;j<n;j++) values[map[i]*n+j]=data[i*n+j];
                }
                put(attr,values);
            }
            put(p.indices, new src.constructor(ix));
        }
    }
    for(const im of gl.images || []) {
        align();
        const v=gl.bufferViews[im.bufferView];
        const offset=start+v.byteOffset;
        chunks.push(raw.subarray(offset,offset+v.byteLength));
        v.byteOffset=size;
        size+=v.byteLength;
    }
    align();
    gl.buffers[0].byteLength=size;
    gl.asset.generator += " / distant mesh";
    const bytes = Buffer.from(JSON.stringify(gl));
    const json = Buffer.alloc(Math.ceil(bytes.length/4)*4,0x20);
    bytes.copy(json);
    const header = Buffer.alloc(20);
    const bin = Buffer.alloc(8);
    header.write("glTF");
    header.writeUInt32LE(2,4);
    header.writeUInt32LE(28 + size + json.length,8);
    header.writeUInt32LE(json.length,12);
    header.write("JSON",16);
    bin.writeUInt32LE(size,0);
    bin.write("BIN",4);
    return {result: Buffer.concat([header, json, bin, ...chunks]), initial, final, error};
}

async function main() {
    const moduleURL = pathToFileURL(require.resolve("meshoptimizer")).href;
    const {MeshoptSimplifier: opt} = await import(moduleURL);
    await opt.ready;
    const files=fs.readdirSync(path.join(project, "catalog")).filter(f=>f.endsWith(".json"));
    const edits=valueOf("draft","");
    let included=0, full=0, low=0;
    for(const name of files) {
        const records=JSON.parse(fs.readFileSync(path.join(project,"catalog",name)));
        for(const rec of records) {
            const code=String(rec.id).padStart(4,"0");
            if (filter.length && !filter.includes(code) && !filter.includes(String(rec.id)) && !filter.includes(rec.book)) continue;
            const filename=path.basename(rec.file);
            const draft=edits && path.join(edits,rec.file);
            const original=path.join(ROOT,rec.file);
            const input=draft && fs.existsSync(draft) ? draft : original;
            if (input===original && rec.triangles < minimum) continue;
            const out=path.join(folder,filename);
            assert(!out.startsWith(source+path.sep) && fs.realpathSync(input)!==out);
            // Narrow petals and terminal twigs need a smaller error allowance.
            const limit = process.argv.includes("--tolerance") ? tolerance : (rec.distant_error ?? tolerance);
            assert(Number.isFinite(limit) && limit>0);
            const {result, initial, final, error}=derive(input,opt,limit);
            if (initial < minimum) continue;
            included++;
            full+=initial;
            low+=final;
            fs.mkdirSync(folder,{recursive:true});
            fs.writeFileSync(out,result);
            console.log(code,rec.name,initial,"->",final,"error",error.toFixed(4));
        }
    }
    assert(included>0, "No models selected");
    console.log("DISTANT",included,full,"->",low,((1-low/full)*100).toFixed(1)+"% fewer triangles");
}
main().catch(e=>{ console.error(e);process.exitCode=1; });
