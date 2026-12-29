// Static scientific plates for the DualSM neutron and pion notes.
// Run with Node.js >= 18. No internet connection or third-party module required.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const W=1440,H=928;
const navy='#112E40', grey='#4C6270', teal='#00776D', bronze='#AF4A19',
violet='#654397', red='#A73750', muted='#6A7E86', grid='#CED9D8',
paper='#FFFDF9', faint='#F2F5F1', sea='#E5F4F0', peach='#FBEDE2', lilac='#F0EBF6';
const body='DejaVu Sans', face='DejaVu Serif', mono='DejaVu Sans Mono';
const p={e:0.51099895069,mu:105.6583755,tau:1776.93,pi:139.57039,K:493.677,
         D:1869.66,Ds:1968.35,B:5279.41,Bc:6274.47,n:939.56542194};
const k=(p.e+p.mu+p.tau)/6, hx=Math.sqrt(p.mu**2+p.K**2-p.pi**2), delta=p.pi**2-p.mu**2;
let es, out, j, titles;
const L=(a,b)=>es?a:b;
function num(v,d=0){return v.toFixed(d).replace('.',es?',':'.')}
const esc=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function rich(t){return esc(t).replace(/\[([^\]]+)\]/g,'<tspan font-size="70%" baseline-shift="sub">$1</tspan>');}
function add(t){out.push(t)}
function line(x1,y1,x2,y2,c=grid,w=1.6,dash=''){
  add('<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+c+'" stroke-width="'+w+'"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>');
}
function rect(x,y,w,h,fill=paper,r=0,stroke='none',sw=1.5){
  add('<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>');
}
function pathD(d,color=navy,sw=2,fill='none',dash=''){
  add('<path d="'+d+'" stroke="'+color+'" stroke-width="'+sw+'" fill="'+fill+'" stroke-linejoin="round" stroke-linecap="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>');
}
function circ(x,y,r,fill,stroke='none',sw=1){
  add('<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>');
}
function diamond(x,y,r,c,outline=paper,sw=2){pathD('M '+x+' '+(y-r)+' l '+r+' '+r+' -'+r+' '+r+' -'+r+' -'+r+' Z',outline,sw,c)}
function text(x,y,t,z=22,c=navy,weight=400,anchor='start',font=body,spacing=0){
  add('<text id="line-'+(++j)+'" x="'+x+'" y="'+y+'" font-size="'+z+'" font-family="'+font+'" fill="'+c+'" font-weight="'+weight+'" text-anchor="'+anchor+'" letter-spacing="'+spacing+'">'+rich(t)+'</text>');
}
const mid=(x,y,t,z,c,w,f)=>text(x,y,t,z,c,w,'middle',f);
const end=(x,y,t,z,c,w,f)=>text(x,y,t,z,c,w,'end',f);
const cap=(x,y,t,c=grey,z=16)=>text(x,y,t,z,c,700,'start',body,1.5);
function arrow(x1,y1,x2,y2,c=navy,w=3,tip=12){
  const u=Math.atan2(y2-y1,x2-x1),a=Math.cos(u),b=Math.sin(u);
  line(x1,y1,x2-tip*a,y2-tip*b,c,w);
  pathD('M'+x2+' '+y2+'L'+(x2-tip*a-0.45*tip*b)+' '+(y2-tip*b+0.45*tip*a)+'L'+(x2-tip*a+0.45*tip*b)+' '+(y2-tip*b-0.45*tip*a)+'Z',c,1,c)
}
function start(i,section,title,sub,desc,accent=teal){
  j=0;out=[];titles.push(title);
  add('<?xml version="1.0" encoding="UTF-8"?>');
  add('<svg xmlns="http://www.w3.org/2000/svg" xml:lang="'+(es?'es':'en')+'" width="1440" height="928" viewBox="0 0 1440 928" role="img" aria-labelledby="heading summary">');
  add('<title id="heading">'+esc(title)+'</title><desc id="summary">'+esc(desc)+'</desc>');
  rect(0,0,W,H,paper);rect(64,46,22,22,accent);
  text(100,65,'DualSM',24,navy,700);
  line(222,46,222,70,grid,2);cap(246,64,section,accent,16);
  end(1376,65,'0'+i+'   /   07',19,grey,700,mono);
  line(64,89,1376,89,grid,1.6);
  text(64,151,title,45,navy,700,'start',face);
  text(65,195,sub,22,grey);
}
function bottom(label,description,source,c=teal){
  line(64,764,1376,764,grid,1.8);
  rect(64,793,5,62,c);
  text(87,814,label,23,navy,700);
  text(87,850,description,20,grey);
  text(64,899,source,15,grey);
  end(1376,899,'DualSM   /   '+L('Diciembre de 2026','December 2026'),15,grey);
}
function finish(name){
  add('</svg>');
  const d=path.join(__dirname,es?'es':'en','svg');
  fs.mkdirSync(d,{recursive:true});
  fs.writeFileSync(path.join(d,name+'.svg'),out.join('\n')+'\n');
}
function axes(x,y,w,h,xt,yt,xlab,ylab,xmax=1,ymax=1){
  const xp=v=>x+w*v/xmax, yp=v=>y+h*(1-v/ymax);
  for(const [v,t] of yt){line(x,yp(v),x+w,yp(v),grid,v===0?2:1.2);end(x-15,yp(v)+6,t,18,grey)}
  for(const [v,t] of xt){line(xp(v),y+h,xp(v),y+h+7,grey,1.6);mid(xp(v),y+h+32,t,18,grey)}
  line(x,y,x,y+h,grey,1.6);line(x,y+h,x+w,y+h,grey,1.6);
  text(x,y-20,ylab,20,grey,600);mid(x+w/2,y+h+73,xlab,20,grey,600);
  return [xp,yp];
}
function curve(X,Y,fun,c,width=5,step=200,begin=0,stop=1){
  let d='';for(let i=0;i<=step;i++){let t=begin+(stop-begin)*i/step;d+=(i===0?'M':' L')+X(t).toFixed(3)+' '+Y(fun(t)).toFixed(3)}
  pathD(d,c,width)
}

function spectrum(){
  start(1,L('DATOS  /  EL PLEGADO DE 2013','DATA  /  THE 2013 FOLD'),
        L('El espectro visto desde el neutrón','The spectrum relative to the neutron'),
        L('Masas medidas en MeV/c². La fila propuesta agrupa un leptón con dos mesones cargados.',
          'Measured masses in MeV/c². Each proposed row groups one lepton with two charged mesons.'),
        L('Eje logarítmico para las filas de electrón, tau y muón. El neutrón queda entre el kaón y el tau.',
          'Logarithmic axis for the electron, tau and muon rows. The neutron falls between the kaon and the tau.'));
  const left=228,right=1348;
  const X=m=>left+(right-left)*Math.log(m/0.34)/Math.log(10000/0.34);
  const xn=X(p.n);
  circ(78,245,8,teal);text(99,252,L('Leptón','Lepton'),19,navy);
  diamond(270,245,11,bronze);text(291,252,L('Mesón','Meson'),19,navy);
  line(466,230,466,259,violet,3,'6 4');text(485,252,L('Neutrón','Neutron'),19);
  end(1375,252,L('Escala logarítmica','Logarithmic scale'),18,grey);
  const rows=[[342,'b   u',L('Fondo','Bottom')],[489,'d   c',L('Encanto','Charm')],[636,'s   t',L('Ligera','Light')]];
  rect(57,416,1325,146,faint,4);
  for(const v of [1,10,100,1000,10000]){
    const x=X(v);line(x,278,x,708,grid,1.5);
    mid(x,739,v===10000?'10 000':v===1000?'1 000':v,18,grey);
  }
  for(const v of [0.5,2,3,5,20,30,50,200,300,500,2000,3000,5000]){
    const x=X(v);line(x,702,x,711,muted,1.4);
  }
  line(left,707,right,707,grey,1.6);end(left-24,739,'MeV/c²',18,grey,700);
  for(const [y,q,label] of rows){
    text(70,y-6,label,21,navy,700);text(70,y+24,'('+q.split('   ').join(', ')+')',20,grey,400,'start',mono);
    line(left,y,right,y,'#A7BBB9',1.8);
  }
  line(xn,292,xn,705,violet,3.4,'9 6');
  rect(xn-113,262,158,38,lilac,5);mid(xn-34,289,'n   '+num(p.n,3),20,violet,700);
  function point(name,m,y,isMeson,tx,ty,anchor,dec){
    const c=isMeson?bronze:teal,x=X(m),pad=ty<y?8:-19;
    const px=anchor=='end'?tx+10:anchor=='start'?tx-10:tx;
    pathD('M'+x+' '+y+' L'+px+' '+(ty+pad),c,1.8);
    if(isMeson) diamond(x,y,11,c);else circ(x,y,9,c,paper,2);
    text(tx,ty,name+'  '+num(m,dec),20,c,700,anchor);
  }
  point('e',p.e,342,false,305,310,'start',3);
  point('B',p.B,330,true,1259,301,'end',2);
  point('B[c]',p.Bc,353,true,1297,398,'middle',2);
  point('τ',p.tau,514,false,1160,551,'middle',2);
  point('D',p.D,464,true,1165,442,'middle',2);
  point('D[s]',p.Ds,489,true,1213,518,'start',2);
  point('μ',p.mu,636,false,X(p.mu)-21,600,'end',3);
  point('π',p.pi,636,true,X(p.pi)+23,691,'start',3);
  point('K',p.K,636,true,X(p.K)+34,600,'end',3);
  bottom(L('El neutrón queda entre el kaón y el tau.','The neutron lies between the kaon and the tau.'),
         L('Las filas indican la propuesta de emparejamiento. Las masas por sí solas no prueban una supercarga.',
           'The rows show the proposed pairing. Establishing a supercharge requires a current measurement.'),
         L('Rivero, Folding a Pattern (2013), p. 2   ·   PDG 2026 y CODATA 2022   ·   Valores centrales redondeados',
           'Rivero, Folding a Pattern (2013), p. 2   ·   PDG 2026 and CODATA 2022   ·   Rounded central values'));
  finish('01-spectrum');
}

function koide(){
  start(2,L('ESCALAS  /  COMPARACIÓN CINEMÁTICA','SCALES  /  KINEMATIC COMPARISON'),
      L('Tres veces la escala de Koide','Three times the Koide scale'),
      L('Definimos μ[K] = (m[e] + m[μ] + m[τ]) / 6 con las masas de los leptones cargados.',
        'Define μ[K] = (m[e] + m[μ] + m[τ]) / 6 using the charged lepton masses.'),
      L('Comparación del neutrón con tres veces la escala leptónica, con una ampliación de la diferencia.',
        'The neutron compared with three times the lepton scale, with a magnified view of their difference.'),violet);
  let x=236, X=m=>x+m*1.03;
  cap(64,260,L('MASA EN MeV/c²','MASS IN MeV/c²'),grey);
  const block=k*1.03;
  for(let i=0;i<3;i++){
    rect(x+i*block,291,block-2,62,i===1?'#C3E5DE':'#D7EEE9');
    mid(x+(i+.5)*block,331,'μ[K]   '+num(k,3),22,teal,700);
  }
  end(202,330,'3 μ[K]',25,teal,700);
  rect(x,383,p.n*1.03,40,lilac);line(x,403,X(p.n),403,violet,4);
  circ(X(p.n),403,7,violet);end(202,411,L('Neutrón','Neutron'),23,violet,700);
  line(x,277,x,445,muted,1.6);line(x,445,X(1000),445,grid);
  for(let v=0;v<=1000;v+=200){line(X(v),445,X(v),455,grey,1.2);mid(X(v),477,v,17,grey)}
  text(1224,330,num(3*k,3),23,teal,700);
  text(1224,411,num(p.n,3),23,violet,700);
  line(64,510,1376,510,grid,1.4);
  cap(64,551,L('AMPLIACIÓN DE LOS EXTREMOS','MAGNIFIED ENDPOINTS'),violet);
  const Z=v=>x+(v-939)*350;
  for(let v=939;v<=942;v++){
    line(Z(v),639,Z(v),676,muted,1.5);mid(Z(v),702,v,19,grey);
  }
  line(Z(939),654,Z(942),654,grey,1.7);
  const a=Z(p.n), b=Z(3*k);
  line(a,602,a,665,violet,3);circ(a,654,8,violet);
  line(b,602,b,665,teal,3);circ(b,654,8,teal);
  mid(a,591,'n    '+num(p.n,3),22,violet,700);
  mid(b,591,'3 μ[K]    '+num(3*k,3),22,teal,700);
  arrow((a+b)/2-147,615,a+6,615,grey,2,10);arrow((a+b)/2+147,615,b-6,615,grey,2,10);
  mid((a+b)/2,623,'Δ = +'+num(3*k-p.n,3)+' MeV/c²',22,navy,700);
  line(b-15.75,654,b+15.75,654,teal,3);
  for(let d of [-15.75,15.75]) line(b+d,643,b+d,665,teal,2.4);
  mid(752,738,L('La barra en 3 μ[K] corresponde a ±0,045 MeV/c², dominada por el tau.',
                 'The error bar on 3 μ[K] is ±0.045 MeV/c², dominated by the tau.'),17,grey);
  bottom(L('La escala leptónica triplicada supera la masa del neutrón en un 0,21 %.',
           'Three times the lepton scale exceeds the neutron mass by 0.21%.'),
         L('La proximidad motiva la comparación. El modelo no deriva una igualdad entre ambas cantidades.',
           'The proximity motivates the comparison. The model does not derive equality of the two scales.'),
         L('Rivero, arXiv:2407.05397, §VI   ·   PDG 2026 y CODATA 2022   ·   μ[K] se define aquí mediante la suma.',
           'Rivero, arXiv:2407.05397, §VI   ·   PDG 2026 and CODATA 2022   ·   μ[K] is defined here from the sum.'),violet);
  finish('02-koide-neutron');
}

function charges(){
  start(3,L('TEORÍA DE SEIS SABORES  /  RUPTURA','SIX-FLAVOUR THEORY  /  BREAKING'),
        L('¿Qué adquiere masa?','What acquires mass?'),
        L('Q[L] y Q[B] generan transformaciones. Las masas pertenecen a los estados que relacionan.',
          'Q[L] and Q[B] generate transformations. The masses belong to the states they connect.'),
        L('Primero M rompe la simetría generada por Q L. La fuente auxiliar rompe la restante en el modelo externo.',
          'M first breaks the symmetry generated by Q L. The external auxiliary source breaks the remaining one.'),bronze);
  const a=155,b=652,c=1120;
  [a,b,c].forEach((x,i)=>{
    const y=256;
    text(x-54,y,[L('01   ORIGEN','01   PARENT'),L('02   MASA DEL ADJUNTO','02   ADJOINT MASS'),L('03   FUENTE EXTERNA','03   EXTERNAL SOURCE')][i],16,grey,700,'start',body,1.1);
    text(x-54,y+57,['M = ρ = 0','M ≠ 0,   ρ = 0','ρ = M s ≠ 0'][i],31,navy,700,'start',face);
  });
  arrow(374,300,552,300,muted,2.4);arrow(885,300,1021,300,muted,2.4);
  line(64,345,1376,345,grid);
  function stage(x,y,yes,caption){
    if(yes){circ(x,y,12,teal);circ(x,y,4.4,paper)}
    else{circ(x,y,11.5,paper,bronze,3.8);line(x-8,y+8,x+8,y-8,bronze,3.4)}
    text(x+28,y+7,caption,20,yes?teal:bronze,700)
  }
  for(const [y,label,isB] of [[399,'Q[L]',false],[481,'Q[B]',true]]){
    text(70,y+10,label,32,navy,700,'start',face);
    stage(182,y,true,L('Conservada','Conserved'));
    stage(605,y,isB,isB?L('Conservada','Conserved'):L('Ruptura explícita','Explicit breaking'));
    stage(1075,y,false,L('Ruptura explícita','Explicit breaking'));
    line(380,y,556,y,grid,2,'4 7');line(847,y,1026,y,grid,2,'4 7')
  }
  line(64,531,1376,531,grid);
  cap(68,575,L('ESTADOS COLOREADOS','COLOURED STATES'),bronze);
  text(69,625,L('Masa del gluino','Gluino mass'),21,grey);
  text(69,691,L('Masa del squark','Squark mass'),21,grey);
  text(323,627,'|M₃| = 3 a |s|',28,navy,700,'start',face);
  text(323,693,'m[sq] = √8 a |s|',28,navy,700,'start',face);
  text(69,736,L('a = g²(T) / (16π²)   ·   Orden dominante a acoplamiento débil.',
                'a = g²(T) / (16π²)   ·   Leading order at weak coupling.'),17,grey);
  line(674,560,674,736,grid);
  cap(713,575,L('SI LA FUENTE ES DINÁMICA','IF THE SOURCE IS DYNAMICAL'),teal);
  text(713,621,L('Q[B] sigue siendo una simetría de la acción.','Q[B] remains a symmetry of the action.'),21,navy);
  text(713,654,L('El vacío la rompe espontáneamente.','The vacuum breaks it spontaneously.'),21,navy);
  text(713,718,'m[G] = 0',33,teal,700,'start',face);
  text(906,717,L('Goldstino en SUSY global','Goldstino in global SUSY'),21,teal,700);
  bottom(L('El Goldstino y el neutrón tienen números bariónicos distintos.',
           'The Goldstino and the neutron carry different baryon numbers.'),
         L('La masa del polo, la escala de ruptura √F y la masa del neutrón son tres magnitudes distintas.',
           'The pole mass, the breaking scale √F and the neutron mass are three distinct quantities.'),
         L('Two supercharges and the neutron pole, §§1, 4 y 6   ·   M y s tienen dimensión de masa.',
           'Two supercharges and the neutron pole, §§1, 4 and 6   ·   M and s have dimensions of mass.'),bronze);
  finish('03-supercharges');
}

function neutron(){
  start(4,L('TEORÍA DE SEIS SABORES  /  NEUTRÓN','SIX-FLAVOUR THEORY  /  NEUTRON'),
        L('Dos fuentes para el mismo neutrón','Two sources for one neutron'),
        L('La masa responde a dos cambios de escala. El número bariónico de las fuentes permanece igual a uno.',
          'The mass responds to two scale changes. Both sources keep baryon number one.'),
        L('Las dos quiralidades comparten un polo de neutrón. Las respuestas a s y M pesan cuatro y tres séptimos.',
          'Both chiralities share the neutron pole. The responses to s and M carry weights four and three sevenths.'),violet);
  cap(65,261,L('A   /   OPERADORES','A   /   OPERATORS'),violet);
  cap(735,261,L('B   /   RESPUESTA RELATIVA','B   /   RELATIVE RESPONSE'),violet);
  line(690,239,690,732,grid);
  rect(142,292,470,72,faint,12);
  mid(377,337,L('H   ·   Escalar con sabor udd','H   ·   Scalar with udd flavour'),24,navy,700);
  pathD('M377 364 V388 H216 V445',teal,3.8);
  pathD('M377 364 V388 H537 V445',bronze,3.8);
  arrow(216,424,216,461,teal,3.8);arrow(537,424,537,461,bronze,3.8);
  text(238,433,'Q[L]',26,teal,700);text(557,433,'Q[B]†',26,bronze,700);
  rect(92,465,248,78,sea,8);rect(413,465,248,78,peach,8);
  mid(216,496,L('Fuente izquierda','Left source'),19,teal,700);
  mid(537,496,L('Fuente derecha','Right source'),19,bronze,700);
  mid(216,528,'(u[L] d[L]) d[L]',23,navy,400,face);
  mid(537,528,'(u[L] d[L]) d[R]',23,navy,400,face);
  pathD('M216 543 V574 H377',teal,3.8);pathD('M537 543 V574 H377',bronze,3.8);
  arrow(377,574,377,603,violet,3.8);
  rect(196,607,362,67,lilac,33);
  mid(377,650,L('Polo del neutrón','Neutron pole'),25,violet,700);
  mid(377,714,L('Tras eliminar los compañeros de color pesados.','After integrating out heavy coloured partners.'),18,grey);
  const x0=999, dx=72;
  text(736,314,L('Derivada de ln m[n], dividida por C₆','Derivative of ln m[n], divided by C₆'),22,navy,700);
  text(736,347,'C₆ = 1 − Σ σ[qn] / m[n]',20,grey);
  for(let f=-1;f<=4;f++){
    const x=x0+dx*f;
    line(x,379,x,637,f===0?navy:grid,f===0?2.1:1.2,f===0?'':'5 5');
    mid(x,665,f===0?'0':(f<0?'−1':f)+'/7',17,grey)
  }
  for(const [i,t,v,clr] of [[0,'ln |s|',4,teal],[1,'ln M',3,bronze],[2,L('ln M,  F fijo','ln M, fixed F'),-1,violet]]){
    const y=417+i*90;
    text(738,y+7,t,20,navy,600);
    rect(x0+dx*Math.min(v,0),y-21,Math.abs(v)*dx,42,clr,3);
    if(v>0) text(x0+v*dx+12,y+8,'+'+v+'/7',22,clr,700);
    else mid(x0-dx/2,y+7,'−1/7',19,'#ffffff',700)
  }
  text(737,706,L('A F fijo, s disminuye cuando M aumenta.','At fixed F, s falls when M increases.'),20,navy);
  text(737,735,L('Las dos primeras filas mantienen fija la otra escala.','The first two rows hold the other scale fixed.'),17,grey);
  bottom(L('La razón 4 a 3 compara sensibilidades de la masa.',
           'The ratio 4 to 3 compares mass sensitivities.'),
         L('Supone seis quarks ligeros frente al umbral y una sola fuente de ruptura. La masa absoluta requiere datos de QCD.',
           'It requires six quarks below the threshold and a single breaking source. The absolute mass needs QCD input.'),
         'Two supercharges and the neutron pole, §§2, 5–6   ·   '+L('Orden dominante','Leading order'),violet);
  finish('04-neutron-response');
}

function pole(t){
  const m=1-t, lam=t, h=(Math.hypot(lam,2*m)+lam)/2;
  const l=m*m/h, cross=lam/(h+l), diag=2*m/(h+l);
  return {h,l,cross,diag};
}
function breaking(){
  start(5,L('MODELO DEL PLEGADO  /  DOS SABORES','FOLD MODEL  /  TWO FLAVOURS'),
          L('La ruptura precede al cero de masa','Breaking begins before a mass vanishes'),
          L('Trayectoria ilustrativa en el modelo auxiliar del pión. Se varían m = (1 − t)m[★] y λ = t m[★].',
            'Illustrative path in the auxiliary pion model. Vary m = (1 − t)m[★] and λ = t m[★].'),
          L('Dos masas iguales se separan. La corriente de Q L se rompe para t positivo y el polo ligero llega a cero en t igual a uno.',
            'Two equal masses split. Q L is broken at positive t and the light pole reaches zero at t equal to one.'));
  const ticks=[[0,'0'],[1/3,'⅓'],[2/3,'⅔'],[1,'1']];
  const nums=[0,.25,.5,.75,1].map(n=>[n,n===0?'0':n===1?'1':num(n,2)]);
  const xl=L('Parámetro de ruptura  t','Breaking parameter  t');
  cap(67,254,L('A   /   DOS MASAS DE DIRAC','A   /   TWO DIRAC MASSES'),teal);
  cap(786,254,L('B   /   DIVERGENCIA REDUCIDA','B   /   REDUCED DIVERGENCE'),bronze);
  const [X,Y]=axes(138,337,520,305,ticks,nums,xl,L('Masa / m[★]','Mass / m[★]'));
  const [U,V]=axes(850,337,505,305,ticks,nums,xl,L('Magnitud / m[★]²','Magnitude / m[★]²'));
  for(const [x,y] of [[X,Y],[U,V]]){
    line(x(2/3),y(1),x(2/3),y(0),muted,1.7,'4 7')
  }
  curve(X,Y,t=>pole(t).h,bronze,5.8);curve(X,Y,t=>pole(t).l,teal,5.8);
  curve(U,V,t=>t*t,bronze,5.8);
  line(U(0),V(0),U(1),V(0),teal,4,'11 8');
  for(const t of [0,2/3,1]){
    circ(X(t),Y(pole(t).h),7.5,t===0?navy:bronze,paper,2);
    if(t) circ(X(t),Y(pole(t).l),7.5,teal,paper,2);
    circ(U(t),V(t*t),7.5,bronze,paper,2);
  }
  mid(448,367,L('h   ·   pesada','h   ·   heavy'),20,bronze,700);
  mid(321,569,L('ℓ   ·   ligera','ℓ   ·   light'),20,teal,700);
  text(922,404,'Q[L]  ·  λ² / m[★]² = t²',22,bronze,700);
  text(1102,615,L('Q[B]     conservada','Q[B]     conserved'),19,teal,700);
  line(744,234,744,730,grid);
  bottom(L('Para todo t > 0 se rompe Q[L]. La masa ligera llega a cero sólo al final.',
           'Q[L] is broken for every t > 0. The light mass reaches zero only at the end.'),
         L('Relaciones exactas a nivel de árbol     h − ℓ = λ     ·     hℓ = m²     ·     m[★] fija las unidades del gráfico.',
           'Exact tree-level relations     h − ℓ = λ     ·     hℓ = m²     ·     m[★] sets the units of the plot.'),
         L('La ruptura de la supercarga, §3, ecs. (3)–(7)   ·   La divergencia se refiere al canal cruzado.',
           'Breaking the meson–lepton supercharge, §3, Eqs. (3)–(7)   ·   Divergence of the crossed transition.'));
  finish('05-spectrum-flow');
}

function transitions(){
  start(6,L('MODELO DEL PLEGADO  /  CORRIENTES','FOLD MODEL  /  CURRENTS'),
        L('El intercambio de compañeros','How the partners switch'),
        L('Para Q[L], el grosor de cada línea indica el peso de la transición, |R|². Cada par de salidas suma uno.',
          'For Q[L], line thickness shows the transition weight |R|². The two outgoing weights sum to one.'),
        L('El canal diagonal pierde peso y el cruzado lo gana hasta conectar el escalar pesado con el fermión ligero.',
          'Diagonal weight moves to the crossed channel until the heavy scalar connects to the light fermion.'),violet);
  let rows=[0,2/3,1];
  for(let i=0;i<3;i++){
    const t=rows[i],P=pole(t), cx=276+444*i, left=cx-104, right=cx+104;
    if(i>0) line(cx-222,236,cx-222,644,grid,1.5);
    mid(cx,268,['t → 0⁺','t = 2/3','t = 1'][i],27,navy,700,face);
    mid(left,318,L('ESCALAR','SCALAR'),15,grey,700);
    mid(right,318,L('FERMIÓN','FERMION'),15,grey,700);
    const y0=382,y1=532,dir=P.diag**2,cross=P.cross**2;
    if(dir>1e-8){
      for(const y of [y0,y1])line(left,y,right,y,teal,13*dir)
    }
    if(cross>1e-8){
      const crossPath=(y,z)=>'M'+left+' '+y+' C '+(cx-25)+' '+y+' '+(cx+25)+' '+z+' '+right+' '+z;
      pathD(crossPath(y0,y1),violet,13*cross);
      pathD(crossPath(y1,y0),paper,13*cross+7);
      pathD(crossPath(y1,y0),violet,13*cross);
    }
    for(const [y,state] of [[y0,'ℓ'],[y1,'h']]){
      diamond(left,y,16,navy,paper,3);circ(right,y,13,navy,paper,3);
      let label=i===2?(state==='ℓ'?'π⁺':'K⁺'):'S['+state+']';
      end(left-28,y+9,label,25,navy,700);
      text(right+26,y+8,'f['+state+']',25,navy,700)
    }
    mid(cx,603,num(100*dir,0)+' %  '+L('directo','direct'),20,teal,700);
    mid(cx,637,num(100*cross,0)+' %  '+L('cruzado','crossed'),20,violet,700);
  }
  rect(65,672,1310,68,faint,6);
  text(85,716,'Q[B]†',25,teal,700);
  text(184,715,L('El otro canal se mantiene diagonal.','The other channel stays diagonal.'),21,navy);
  mid(815,715,L('Peso cruzado de Q[L]','Q[L] crossed weight'),19,grey);
  mid(1176,716,'(h − ℓ)² / (h + ℓ)²',25,violet,700,face);
  bottom(L('En t = 1, Q[L] conecta K⁺ con el fermión ligero y π⁺ con el pesado.',
           'At t = 1, Q[L] connects K⁺ to the light fermion and π⁺ to the heavy one.'),
         L('π y K son etiquetas de sabor del modelo. En t = 0 la base degenerada se elige por continuidad.',
           'π and K label model flavours. At t = 0 the degenerate basis is chosen by continuity.'),
         L('La ruptura de la supercarga, §3, ec. (6)   ·   ℓ y h indican masa ligera y pesada.',
           'Breaking the meson–lepton supercharge, §3, Eq. (6)   ·   ℓ and h denote light and heavy masses.'),violet);
  finish('06-transition-weights');
}

function extra(){
  start(7,L('MODELO DEL PLEGADO  /  PRUEBA CONDICIONAL','FOLD MODEL  /  CONDITIONAL TEST'),
    L('El estado cargado que exige el modelo','The extra charged state the model requires'),
    L('Hipótesis adicional. Los dos escalares reciben el mismo incremento Δ en su masa al cuadrado.',
      'Additional assumption. Both scalar squared masses receive the same shift Δ.'),
    L('Al identificar el estado ligero con el muón, la rama simple requiere otro fermión entre el muón y el kaón.',
      'With the light fermion identified as the muon, the simple model needs another fermion below the kaon.'),red);
  cap(67,254,L('A   /   LA MISMA DIFERENCIA EN AMBAS PAREJAS','A   /   THE SAME DIFFERENCE IN BOTH PAIRS'),red);
  rect(65,278,618,97,faint,6);rect(713,278,661,97,faint,6);
  mid(374,340,'m[π]² − m[μ]²  =  Δ',32,navy,700,face);
  mid(1043,340,'m[K]² − m[ℓ′]²  =  Δ',32,navy,700,face);
  mid(720,440,'m[ℓ′]²  =  m[μ]² + m[K]² − m[π]²',32,navy,700,face);
  cap(66,508,L('B   /   MASAS EN MeV/c²','B   /   MASSES IN MeV/c²'),red);
  const x=m=>103+1.23*m, y=627;
  line(x(0),y,x(1000),y,muted,2.4);
  for(const a of [0,200,400,600,800,1000]){
    line(x(a),y-6,x(a),y+9,muted,2);mid(x(a),y+34,a===1000?'1 000':a,17,grey)
  }
  function mark(v,tx,ty,tag,c,kind){
    const xp=x(v), anchor=ty<y?ty+10:ty-26, sy=y+(v===p.K?-13:v===hx?13:0);
    pathD('M'+xp+' '+y+' L'+xp+' '+((y+anchor)/2)+' L'+tx+' '+anchor,c,1.9);
    if(kind===1) diamond(xp,sy,11,c);
    else if(kind===2) circ(xp,sy,10,paper,c,4);
    else circ(xp,y,9,c,paper,2);
    mid(tx,ty,tag+'   '+num(v,kind===2?1:2),22,c,700);
  }
  mark(p.mu,188,581,'μ',teal,0);
  mark(p.pi,316,724,'π',bronze,1);
  mark(p.K,795,581,'K',bronze,1);
  mark(hx,649,724,'ℓ′',red,2);
  mark(p.n,1236,581,'n',violet,0);
  circ(985,715,9,paper,red,3);
  text(1007,722,L('Hipótesis, sin observación','Hypothetical state'),19,red,700);
  bottom(L('Si ℓ es el muón, el modelo requiere m[μ] < m[ℓ′] < m[K].',
           'If ℓ is the muon, the model requires m[μ] < m[ℓ′] < m[K].'),
         L('El punto vacío es una consecuencia de la hipótesis. Dos desplazamientos independientes eliminan esta predicción.',
           'The open marker is a consequence of the hypothesis. Independent shifts remove this prediction.'),
         L('La ruptura de la supercarga, §3   ·   PDG 2026 y CODATA 2022   ·   Referencia de escala en el neutrón.',
           'Breaking the meson–lepton supercharge, §3   ·   PDG 2026 and CODATA 2022   ·   Neutron shown for scale.'),red);
  finish('07-extra-fermion');
}

for(const locale of ['es','en']){
  es=locale==='es';titles=[];
  spectrum(); koide(); charges(); neutron(); breaking(); transitions(); extra();
  fs.writeFileSync(path.join(__dirname,locale,'titles.json'),JSON.stringify(titles,null,2)+'\n');
}
