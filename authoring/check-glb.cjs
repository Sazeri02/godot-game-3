// npm install --prefix .scratch gltf-validator
// NODE_PATH=.scratch/node_modules node authoring/check-glb.cjs game/art
const fs = require("node:fs"), path = require("node:path");
const validator = require("gltf-validator");
let total=0, errors=0, warnings=0;
const codes = {};
async function walk(p) {
  for(const file of fs.readdirSync(p)) {
    const f=path.join(p,file);
    if(fs.statSync(f).isDirectory()) await walk(f);
    else if(file.endsWith(".glb")) {
      const r=await validator.validateBytes(new Uint8Array(fs.readFileSync(f)),{uri:file,maxIssues:30});
      const msg=r.issues.messages.filter(m=>m.severity<2);
      if(msg.length && (errors+warnings<4)) console.log(f,msg.slice(0,2));
      errors+=r.issues.numErrors;
      warnings+=r.issues.numWarnings;
      for(const m of msg) codes[m.code]=(codes[m.code]||0)+1;
      total++;
    }
  }
}
walk(process.argv[2] || "game/art").then(()=>{
  console.log({validator:validator.version(),total,errors,warnings,codes});
  if (errors || !total) process.exitCode=1;
});
