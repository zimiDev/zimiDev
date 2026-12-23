import { readFileSync, mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const themes = {
  dark: { bg:'#0b0d10', border:'#30363d', title:'#f2efe9', muted:'#a0a7b1', accent:'#e3a044', snake:'#ffcc7a', head:'#fff2c7', shades:['#21262d','#4b351c','#835820','#be8230','#e3a044'] },
  light:{ bg:'#fffdf8', border:'#e7dfd0', title:'#25211c', muted:'#736657', accent:'#9b621a', snake:'#a96818', head:'#f3b456', shades:['#ece7dd','#f5deb2','#e8ba69','#c48731','#8a5318'] },
};
const LEVELS = ['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE'];
const DAY = 86400000;
const dateNum = s => Date.parse(s+'T00:00:00Z');
const esc = s => String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]));

async function fetchCalendar() {
  if (!process.env.GH_TOKEN) throw new Error('GH_TOKEN is required for live generation');
  const query = 'query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount contributionLevel}}}}}}';
  const response = await fetch('https://api.github.com/graphql',{
    method:'POST', headers:{Authorization:'Bearer '+process.env.GH_TOKEN,'Content-Type':'application/json','User-Agent':'zimiDev-contribution-snake'},
    body:JSON.stringify({query,variables:{login:'zimiDev'}})
  });
  if (!response.ok) throw new Error('GitHub API response: '+response.status);
  const json = await response.json();
  if (json.errors?.length) throw new Error(JSON.stringify(json.errors));
  const days = json.data?.user?.contributionsCollection?.contributionCalendar?.weeks?.flatMap(w=>w.contributionDays) ?? [];
  return days.map(d=>({date:d.date,count:d.contributionCount,level:LEVELS.indexOf(d.contributionLevel)}))
    .filter(d=>d.date<=new Date().toISOString().slice(0,10));
}

function render(input,mode) {
  const t = themes[mode];
  const days = [...input].sort((a,b)=>a.date.localeCompare(b.date));
  if(days.length<300 || days.length>378 || days.some(d=>!Number.isInteger(d.count)||d.count<0||!Number.isInteger(d.level)||d.level<0||d.level>4||!Number.isFinite(dateNum(d.date)))) throw new Error('Invalid calendar data');
  const startDate = new Date(dateNum(days[0].date));
  const start = dateNum(days[0].date)-startDate.getUTCDay()*DAY;
  const cols = Math.floor((dateNum(days.at(-1).date)-start)/DAY/7)+1;
  const spacing = 19, x0 = 39, y0 = 79;
  const width = Math.max(1080, x0*2+(cols-1)*spacing+15), height=246;
  const grid = days.map(d=>{
    const i = Math.round((dateNum(d.date)-start)/DAY);
    const col=Math.floor(i/7), row=i%7;
    return {...d,col,row,x:x0+col*spacing,y:y0+row*spacing};
  });
  const route = [...grid].sort((a,b)=>a.col-b.col || (a.col%2===0?a.row-b.row:b.row-a.row));
  let length=0; const positions=new Map();
  route.forEach((p,i)=>{if(i)length+=Math.hypot(p.x-route[i-1].x,p.y-route[i-1].y);positions.set(p.date,length);});
  const path=route.map((p,i)=>(i?'L':'M')+p.x+' '+p.y).join(' ');
  const duration=36;
  const travel=.95;
  const total=days.reduce((s,d)=>s+d.count,0);
  const active=days.filter(d=>d.count>0).length;
  const labels=[]; let lastMonth='';
  for(const d of grid) {
    const m=d.date.slice(0,7);
    if(m!==lastMonth && (d.row===0 || d.date.slice(8)==='01' || !lastMonth)) {
      const label=new Date(dateNum(d.date)).toLocaleString('en-US',{month:'short',timeZone:'UTC'});
      if(!labels.length || d.x-labels.at(-1).x>=45)labels.push({x:d.x,label});
      lastMonth=m;
    }
  }
  const cells=grid.map(d=>{
    const color=t.shades[d.level], empty=t.shades[0];
    const k=Math.min(.949,positions.get(d.date)/length*travel), f=(k+.001).toFixed(5), q=k.toFixed(5);
    const eat=d.level>0?'<animate attributeName="fill" values="'+color+';'+color+';'+empty+';'+empty+';'+color+'" keyTimes="0;'+q+';'+f+';.97;1" dur="'+duration+'s" repeatCount="indefinite"/>':'';
    return '<rect x="'+(d.x-7)+'" y="'+(d.y-7)+'" width="14" height="14" rx="3" fill="'+color+'"><title>'+d.date+': '+d.count+' contributions</title>'+eat+'</rect>';
  }).join('');
  const monthLabels=labels.map(d=>'<text x="'+d.x+'" y="59" text-anchor="middle">'+d.label+'</text>').join('');
  const legend=t.shades.map((c,i)=>'<rect x="'+(width-152+i*17)+'" y="216" width="13" height="13" rx="3" fill="'+c+'"/>').join('');
  const motion='<animateMotion path="'+path+'" dur="'+duration+'s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;'+travel+';1"/>';
  const snake='<g class="snake"><path d="'+path+'" fill="none" stroke="'+t.snake+'" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="43 '+(length+100)+'" stroke-dashoffset="43"><animate attributeName="stroke-dashoffset" values="43;'+(-(length-43))+';'+(-(length-43))+'" keyTimes="0;'+travel+';1" dur="'+duration+'s" repeatCount="indefinite"/></path><g><circle r="6.2" fill="'+t.head+'" stroke="'+t.accent+'" stroke-width="1.3"/><circle cx="1.8" cy="-1.7" r="1.15" fill="'+t.title+'"/>'+motion+'</g></g>';
  return '<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'" viewBox="0 0 '+width+' '+height+'" role="img" aria-labelledby="title desc">'
    +'<title id="title">zimiDev contribution snake</title><desc id="desc">'+total+' GitHub contributions over '+days.length+' calendar days. An animated snake moves through the actual contribution calendar.</desc>'
    +'<style>text{font-family:system-ui,-apple-system,Segoe UI,Arial,sans-serif}.mono{font-family:ui-monospace,monospace}@media(prefers-reduced-motion:reduce){.snake{display:none}}</style>'
    +'<rect width="'+width+'" height="'+height+'" rx="14" fill="'+t.bg+'"/><rect x=".5" y=".5" width="'+(width-1)+'" height="'+(height-1)+'" rx="13.5" fill="none" stroke="'+t.border+'"/>'
    +'<circle cx="28" cy="27" r="5" fill="'+t.accent+'"/><text x="42" y="33" fill="'+t.title+'" font-size="19" font-weight="650">Contribution snake</text>'
    +'<text x="'+(width-28)+'" y="32" text-anchor="end" font-size="15" fill="'+t.accent+'" font-weight="650">'+total+' contributions · '+active+' active days</text>'
    +'<g font-size="12" fill="'+t.muted+'">'+monthLabels+'</g>'
    +cells+snake
    +'<line x1="25" y1="203" x2="'+(width-25)+'" y2="203" stroke="'+t.border+'"/>'
    +'<text x="28" y="227" font-size="12" fill="'+t.muted+'" class="mono">'+esc(days[0].date)+' — '+esc(days.at(-1).date)+'</text>'
    +'<text x="'+(width-167)+'" y="227" text-anchor="end" font-size="12" fill="'+t.muted+'">Less</text>'+legend
    +'<text x="'+(width-55)+'" y="227" font-size="12" fill="'+t.muted+'">More</text></svg>\n';
}
const args=process.argv.slice(2);
const output=args[0]??'dist';
const data=args[1]?JSON.parse(readFileSync(args[1],'utf8')):await fetchCalendar();
mkdirSync(output,{recursive:true});
for(const mode of ['dark','light']) writeFileSync(join(output,'github-snake-'+mode+'.svg'),render(data,mode));
console.log('Rendered '+data.length+' days and '+data.reduce((n,d)=>n+d.count,0)+' contributions.');
