const { chromium } = require('playwright');
const fs = require('fs');
const [,, src, out] = process.argv;
const body = fs.readFileSync(src, 'utf8');
const pre = `#version 300 es
precision highp float;
uniform vec2 r;uniform float t;out vec4 o;
#define FC gl_FragCoord
vec3 hsv(float h,float s,float v){vec4 t=vec4(1.,2./3.,1./3.,3.);vec3 p=abs(fract(vec3(h)+t.xyz)*6.-vec3(t.w));return v*mix(vec3(t.x),clamp(p-vec3(t.x),0.,1.),s);}
mat3 rotate3D(float angle,vec3 axis){vec3 a=normalize(axis);float s=sin(angle);float c=cos(angle);float r=1.0-c;return mat3(a.x*a.x*r+c,a.y*a.x*r+a.z*s,a.z*a.x*r-a.y*s,a.x*a.y*r-a.z*s,a.y*a.y*r+c,a.z*a.y*r+a.x*s,a.x*a.z*r+a.y*s,a.y*a.z*r-a.x*s,a.z*a.z*r+c);}
void main(){o=vec4(0.,0.,0.,1.);
`;
const fsrc = pre + body + '\n}';
const html = `<canvas id=c width=320 height=180></canvas><script>
const gl=document.getElementById('c').getContext('webgl2',{preserveDrawingBuffer:true});
const vs='#version 300 es\\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const fs=${JSON.stringify(fsrc)};
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o;}
const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,vs));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(p);gl.useProgram(p);
const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
const l=gl.getAttribLocation(p,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
window.draw=function(tt){gl.uniform2f(gl.getUniformLocation(p,'r'),320,180);gl.uniform1f(gl.getUniformLocation(p,'t'),tt);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
const px=new Uint8Array(320*180*4);gl.readPixels(0,0,320,180,gl.RGBA,gl.UNSIGNED_BYTE,px);const s=new Set();let hmax=[0,0,0];for(let i=0;i<px.length;i+=4){s.add(px[i]+','+px[i+1]+','+px[i+2]);}return {distinct:s.size};}
</script>`;
(async()=>{const br=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});const pg=await br.newPage();
 const errs=[];pg.on('pageerror',e=>errs.push(e.message));await pg.setContent(html);
 if(errs.length){console.log('COMPILE ERROR:',errs.join(' | '));await br.close();return;}
 const res={};for(const tt of [0,1.5,7]){res[tt]=await pg.evaluate(x=>window.draw(x),tt);}
 await pg.locator('#c').screenshot({path:out});console.log(JSON.stringify(res));await br.close();})();
