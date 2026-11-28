const { chromium } = require('playwright');
const fs = require('fs');
const [,, src, out, times] = process.argv;
const body = fs.readFileSync(src, 'utf8');
const fsrc = '#version 300 es\nprecision highp float;\nuniform vec3 iResolution;uniform float iTime;out vec4 fragColor;\n' + body + '\nvoid main(){mainImage(fragColor,gl_FragCoord.xy);fragColor.a=1.;}';
const vsrc = '#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const html = `<canvas id=c width=320 height=180></canvas><script>
const gl=document.getElementById('c').getContext('webgl2',{preserveDrawingBuffer:true});
const VS=${JSON.stringify(vsrc)}, FS=${JSON.stringify(fsrc)};
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o;}
const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,VS));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(p);gl.useProgram(p);
const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
const l=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
window.draw=function(t){gl.uniform3f(gl.getUniformLocation(p,'iResolution'),320,180,1);gl.uniform1f(gl.getUniformLocation(p,'iTime'),t);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
const px=new Uint8Array(320*180*4);gl.readPixels(0,0,320,180,gl.RGBA,gl.UNSIGNED_BYTE,px);const s=new Set();let nz=0,wh=0;for(let i=0;i<px.length;i+=4){s.add(px[i]+','+px[i+1]+','+px[i+2]);if(px[i]+px[i+1]+px[i+2]>0)nz++;if(px[i]>=250&&px[i+1]>=250&&px[i+2]>=250)wh++;}return {distinct:s.size,nonblack:nz,white:wh};}
</script>`;
(async()=>{const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});const pg=await br.newPage();
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));await pg.setContent(html);
 if(errs.length){console.log('COMPILE ERROR:',errs.join(' | '));await br.close();return;}
 const res={};for(const t of times.split(',')){res[t]=await pg.evaluate(x=>window.draw(x),parseFloat(t));}
 await pg.locator('#c').screenshot({path:out});console.log(JSON.stringify(res));await br.close();})();
