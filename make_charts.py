const doc = require('docx');
const {Document, Packer, Paragraph, TextRun, Tab, TabStopType, LeaderType, Table, TableRow, TableCell,
  WidthType, BorderStyle, ShadingType, AlignmentType, Footer, PageNumber, PageBreak, ImageRun, FootnoteReferenceRun, VerticalAlign} = doc;
const fs = require('fs');
const NAVY="1A2744", COPPER="C48259", TINT="D4C5B5", OFF="F5F4F1", CHAR="3A3A3A", WHITE="FFFFFF", NAVYMID="2E3D5F", GREEN="1B7F3B", RED="C0392B";
const GARA="Garamond", TITLE="Georgia";
const noBorder={style:BorderStyle.NONE,size:0,color:"FFFFFF"};
function run(t,{bold=false,color=CHAR,size=24,font=GARA,italics=false,caps=false}={}){return new TextRun({text:t,bold,color,size,font,italics,allCaps:caps});}
const P=(c,o={})=>new Paragraph({children:c,...o});
const CN=AlignmentType.CENTER;

// KPI band
const tiles=[["New Deals Created","32","June 2026","MoM +28% · YoY +1,500%"],["Open Active Deals","18","of June's 32","MoM +64% · YoY n/m"],
  ["Open Pipeline Value","$677K","active June deals","MoM +39% · YoY n/m"],["Avg. Deal Size","$39.8K","valued deals","MoM -18% · YoY n/m"]];
const TW=9360, tileW=Math.floor(TW/4);
function tileCell([label,val,sub,delta]){return new TableCell({width:{size:tileW,type:WidthType.DXA},
  shading:{type:ShadingType.CLEAR,fill:OFF,color:"auto"},margins:{top:56,bottom:56,left:130,right:130},
  borders:{top:{style:BorderStyle.SINGLE,size:2,color:TINT},bottom:{style:BorderStyle.SINGLE,size:2,color:TINT},
           left:{style:BorderStyle.SINGLE,size:18,color:COPPER},right:{style:BorderStyle.SINGLE,size:2,color:TINT}},
  children:[P([run(label,{bold:true,color:NAVYMID,size:15,caps:true})],{spacing:{after:46}}),
    P([run(val,{bold:true,color:NAVY,size:38,font:TITLE})],{spacing:{after:24}}),
    P([run(sub,{color:CHAR,size:15,italics:true})],{spacing:{after:26}}),
    P([run(delta,{bold:true,color:NAVYMID,size:13})])]});}
const kpiTable=new Table({columnWidths:[tileW,tileW,tileW,tileW],width:{size:TW,type:WidthType.DXA},
  borders:{top:noBorder,bottom:noBorder,left:noBorder,right:noBorder,insideHorizontal:noBorder,insideVertical:{style:BorderStyle.SINGLE,size:8,color:WHITE}},
  rows:[new TableRow({cantSplit:true,children:tiles.map(tileCell)})]});

// detail table
const COLS=[1800,1080,1080,1080,1080,1080,1080,1080];
const border={style:BorderStyle.SINGLE,size:4,color:TINT};
function hc(t,w,align,fn){const rs=[run(t,{bold:true,color:WHITE,size:18})];if(fn)rs.push(new FootnoteReferenceRun(fn));return new TableCell({width:{size:w,type:WidthType.DXA},shading:{type:ShadingType.CLEAR,fill:NAVY,color:"auto"},verticalAlign:VerticalAlign.CENTER,
  margins:{top:70,bottom:70,left:80,right:80},children:[P(rs,align?{alignment:align}:{})]});}
function bc(t,w,fill,{bold=false,color=CHAR,align,fn,size=18,italics=false}={}){const rs=[run(t,{bold,color,size,italics})];if(fn)rs.push(new FootnoteReferenceRun(fn));return new TableCell({width:{size:w,type:WidthType.DXA},
  shading:{type:ShadingType.CLEAR,fill:fill,color:"auto"},verticalAlign:VerticalAlign.CENTER,margins:{top:70,bottom:70,left:80,right:80},
  children:[P(rs,align?{alignment:align}:{})]});}
const rows=[
  ["New Deals (#)","32","2","25","227","2","+1,500%","+28%"],
  ["New Deals ($)","$834K","$108K","$775K","$6.33M","$108K","+670%","+8%"],
  ["Avg. Deal ($)","$26,062","$54,188","$31,008","$27,900","$54,188","-52%","-16%"],
  ["Open Deals (#)","16","n/a","n/a","n/a","n/a","n/a","n/a"],
  ["Open Deals ($)","$630,196","n/a","n/a","n/a","n/a","n/a","n/a"],
];
const drows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Metric",COLS[0]),hc("Jun-26",COLS[1],CN),hc("Jun-25",COLS[2],CN),hc("May-26",COLS[3],CN),hc("Jun-26 YTD",COLS[4],CN),hc("Jun-25 YTD",COLS[5],CN),hc("YoY",COLS[6],CN),hc("MoM",COLS[7],CN)]})];
rows.forEach((r,i)=>{const fill=i%2===0?OFF:WHITE;const yoyc=r[6].charAt(0)==="+"?GREEN:(r[6].charAt(0)==="-"?RED:NAVY);const momc=r[7].charAt(0)==="+"?GREEN:(r[7].charAt(0)==="-"?RED:NAVY);const lf={"New Deals ($)":2,"Open Deals (#)":3,"Open Deals ($)":4}[r[0]];drows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],COLS[0],fill,{bold:true,color:NAVY,fn:lf}),
  bc(r[1],COLS[1],fill,{color:NAVY,align:CN}),
  bc(r[2],COLS[2],fill,{color:NAVYMID,align:CN}),
  bc(r[3],COLS[3],fill,{color:NAVYMID,align:CN}),
  bc(r[4],COLS[4],fill,{color:NAVYMID,align:CN}),
  bc(r[5],COLS[5],fill,{color:NAVYMID,align:CN}),
  bc(r[6],COLS[6],fill,{color:yoyc,bold:true,align:CN}),
  bc(r[7],COLS[7],fill,{color:momc,bold:true,align:CN})]}));});
const detailTable=new Table({columnWidths:COLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:drows});
const convRows=[
  ["Closed Won (#)","14","14","22","113","94","0%","-36%"],
  ["Closed Won ($)","$375K","$384K","$711K","$3.19M","$3.18M","-2%","-47%"],
  ["Avg. Deal ($)","$26,815","$27,449","$32,308","$28,264","$33,814","-2%","-17%"],
  ["Closed Lost (#)","1","8","13","84","43","-88%","-92%"],
  ["Closed Lost ($)","$75K","$140K","$385K","$2.55M","$810K","-47%","-81%"],
  ["Avg. Deal ($)","$75,000","$17,542","$29,652","$30,388","$18,826","n/m","n/m"],
  ["Stalled Deals (#)","20","0","44","116","0","n/m","-55%"],
  ["Stalled ($)","$442K","$0","$1.83M","$4.02M","$0","n/m","-76%"],
  ["Avg. Deal ($)","$22,113","n/a","$41,491","$34,657","n/a","n/m","-47%"],
  ["Close Rate","17%","n/m","25%","n/m","n/m","n/m","-34%"],
  ["Adj. Win Rate","40%","64%","28%","36%","69%","-37%","+44%"],
];
const cdrows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Metric",COLS[0]),hc("Jun-26",COLS[1],CN),hc("Jun-25",COLS[2],CN),hc("May-26",COLS[3],CN),hc("Jun-26 YTD",COLS[4],CN),hc("Jun-25 YTD",COLS[5],CN),hc("YoY",COLS[6],CN),hc("MoM",COLS[7],CN)]})];
const lowerBetterMap={"Closed Lost (#)":true,"Closed Lost ($)":true,"Stalled Deals (#)":true,"Stalled ($)":true};
const chg=(v,lb)=>{const c=v.charAt(0);if(c!=="+"&&c!=="-")return NAVY;const good=lb?(c==="-"):(c==="+");return good?GREEN:RED;};
const convFills=[OFF,OFF,OFF,WHITE,WHITE,WHITE,OFF,OFF,OFF,WHITE,WHITE];
const avgSet={"Avg. Deal ($)":true};
const amtSet={"Closed Won ($)":true,"Closed Lost ($)":true,"Stalled ($)":true};
convRows.forEach((r,i)=>{const fill=convFills[i];const isAvg=avgSet[r[0]];const isSub=isAvg||amtSet[r[0]];const lf={"Stalled Deals (#)":7,"Close Rate":8,"Adj. Win Rate":9}[r[0]];const lb=lowerBetterMap[r[0]]||false;const mcol=(v)=>isAvg?NAVY:chg(v,lb);cdrows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],COLS[0],fill,isSub?{italics:true,color:NAVYMID}:{bold:true,color:NAVY,fn:lf}),
  bc(r[1],COLS[1],fill,{color:NAVY,align:CN}),
  bc(r[2],COLS[2],fill,{color:NAVYMID,align:CN}),
  bc(r[3],COLS[3],fill,{color:NAVYMID,align:CN}),
  bc(r[4],COLS[4],fill,{color:NAVYMID,align:CN}),
  bc(r[5],COLS[5],fill,{color:NAVYMID,align:CN}),
  bc(r[6],COLS[6],fill,{color:mcol(r[6]),bold:!isSub,align:CN}),
  bc(r[7],COLS[7],fill,{color:mcol(r[7]),bold:!isSub,align:CN})]}));});
const convTable=new Table({columnWidths:COLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:cdrows});
const funRows=[
  ["Field Measure Scheduled","2","1","5","0","+100%","n/m"],
  ["Design & Estimation","4","2","10","0","+100%","n/m"],
  ["Proposal Sent","10","7","28","0","+43%","n/m"],
  ["Revision","2","1","6","0","+100%","n/m"],
  ["Qualified Stalled Deal","3","0","42","0","n/m","n/m"],
  ["Stalled & Ghosted","1","5","20","0","-80%","n/m"],
  ["Closed Won","10","6","87","1","+67%","+900%"],
  ["Closed Lost","0","3","29","1","-100%","-100%"],
  ["Total Created","32","25","227","2","+28%","+1,500%"],
];
const frows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Stage",COLS[0]),hc("Jun 2026",COLS[1],CN),hc("May 2026",COLS[2],CN),hc("YTD 2026",COLS[3],CN),hc("Jun 2025",COLS[4],CN),hc("MoM",COLS[5],CN),hc("YoY",COLS[6],CN)]})];
funRows.forEach((r,i)=>{const isTotal=(i===funRows.length-1);const fill=isTotal?OFF:(i%2===0?OFF:WHITE);frows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],COLS[0],fill,{bold:true,color:NAVY}),
  bc(r[1],COLS[1],fill,{bold:isTotal,color:NAVY,align:CN}),
  bc(r[2],COLS[2],fill,{bold:isTotal,color:isTotal?NAVY:NAVYMID,align:CN}),
  bc(r[3],COLS[3],fill,{bold:isTotal,color:isTotal?NAVY:NAVYMID,align:CN}),
  bc(r[4],COLS[4],fill,{bold:isTotal,color:isTotal?NAVY:NAVYMID,align:CN}),
  bc(r[5],COLS[5],fill,{bold:isTotal,color:NAVY,align:CN}),
  bc(r[6],COLS[6],fill,{bold:isTotal,color:NAVY,align:CN})]}));});
const funTable=new Table({columnWidths:COLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:frows});
const velRows=[
  ["Field Measure Scheduled","24"],
  ["Design & Estimation","124"],
  ["Proposal Sent","83"],
  ["Revision","62"],
  ["Qualified Stalled Deal","131"],
  ["Stalled & Ghosted","56"],
];
const VCOLS=[6000,3360];
const vrows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Stage",VCOLS[0]),hc("Avg. Days in Stage",VCOLS[1],CN)]})];
velRows.forEach((r,i)=>{const fill=i%2===0?OFF:WHITE;vrows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],VCOLS[0],fill,{bold:true,color:NAVY}),
  bc(r[1],VCOLS[1],fill,{color:NAVY,align:CN})]}));});
const velTable=new Table({columnWidths:VCOLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:vrows});
const velSumRows=[
  ["Average Sales Cycle","49","n/m","99","60","n/m","n/m","-51%"],
  ["Average Deal Age (Open)","107","n/a","n/a","n/a","n/a","n/a","n/a"],
  ["Sales Velocity","$18.4K","n/m","$7.9K","$14.2K","n/m","n/m","+131%"],
];
const velLowerBetter={"Average Sales Cycle":true,"Average Deal Age (Open)":true};
const velFn={"Average Sales Cycle":22,"Average Deal Age (Open)":23,"Sales Velocity":24};
const velFills=[OFF,WHITE,OFF];
const vsrows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Metric",COLS[0]),hc("Jun-26",COLS[1],CN),hc("Jun-25",COLS[2],CN),hc("May-26",COLS[3],CN),hc("Jun-26 YTD",COLS[4],CN),hc("Jun-25 YTD",COLS[5],CN),hc("YoY",COLS[6],CN),hc("MoM",COLS[7],CN)]})];
velSumRows.forEach((r,i)=>{const fill=velFills[i];const lb=velLowerBetter[r[0]]||false;vsrows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],COLS[0],fill,{bold:true,color:NAVY,fn:velFn[r[0]]}),
  bc(r[1],COLS[1],fill,{color:NAVY,align:CN}),
  bc(r[2],COLS[2],fill,{color:NAVYMID,align:CN}),
  bc(r[3],COLS[3],fill,{color:NAVYMID,align:CN}),
  bc(r[4],COLS[4],fill,{color:NAVYMID,align:CN}),
  bc(r[5],COLS[5],fill,{color:NAVYMID,align:CN}),
  bc(r[6],COLS[6],fill,{color:chg(r[6],lb),bold:true,align:CN}),
  bc(r[7],COLS[7],fill,{color:chg(r[7],lb),bold:true,align:CN})]}));});
const velSumTable=new Table({columnWidths:COLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:vsrows});

// hanging-indent bullet
function bullet(text){return new Paragraph({indent:{left:300,hanging:300},tabStops:[{type:TabStopType.LEFT,position:300}],
  spacing:{after:34},children:[run("–",{bold:true,color:COPPER,size:18}),new TextRun({children:[new Tab()]}),run(text,{color:CHAR,size:18,italics:true})]});}

const k=[];
// per-chart summary line (italic, sits under a chart title)
const chartSub=(t)=>k.push(P([run(t,{italics:true,color:NAVYMID,size:20})],{spacing:{after:80},keepNext:true}));
function sectionHead(title,descriptor,fnRef,brk){
  const dp=[run(descriptor,{color:NAVYMID,size:25})];
  if(fnRef) dp.push(new FootnoteReferenceRun(fnRef));
  const topts={spacing:{after:20}};
  if(brk) topts.pageBreakBefore=true;
  k.push(P([run(title,{bold:true,color:NAVY,size:42,font:TITLE})],topts));
  k.push(P(dp,{spacing:{after:200},border:{bottom:{style:BorderStyle.SINGLE,size:8,color:COPPER,space:6}}}));
}
sectionHead("Pipeline Volume & Coverage","Summary & Key Metrics");
k.push(P([run("In June 2026, the Residential pipeline added ",{}),run("32 new deals",{bold:true,color:NAVY}),
  run(" (",{}),run("227 year-to-date",{bold:true,color:NAVY}),run("). Of June’s 32, ",{}),
  run("16 remain in an active open stage",{bold:true,color:NAVY}),
  run("; the other 16 have progressed to Closed Won (11), Closed Lost (1), or stalled stages (4). Those 16 active deals carry about ",{}),
  run("$630K",{bold:true,color:NAVY}),run(" in recorded value. A prior-year comparison of the open-pipeline figures is not yet meaningful, as the pipeline began recording deals only in mid-2025.",{})],{spacing:{after:140}}));
k.push(detailTable);

sectionHead("Pipeline Volume & Coverage","Charts and Trends",undefined,true);
k.push(P([run("NEW DEAL ACTIVITY",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("New deals created each month by value (bars) and count (line), January to June 2026. Origination has cooled from a January peak of $1.54M across 59 deals to $834K across 32 deals in June.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_trends.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("AVERAGE DEAL SIZE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Average recorded value of the deals created each month. It has bounced within a roughly $24K–$33K band with no clear trend; June’s new deals averaged $26.1K, in line with January.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_avgdeal.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("TOTAL OPEN PIPELINE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("The total value of every deal in an active open stage at month-end, across all create dates: $3.75M across 84 active deals as of June 2026. Each monthly pull adds a bar, so the trend builds from June forward.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_backlog.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));


// ===== SECTION 2: Conversion & Win Rates =====
sectionHead("Conversion Rates by Resolution Date","Summary & Key Metrics",undefined,true);
k.push(P([run("Resolution date",{bold:true,color:NAVY,size:22}),run(" is the date a deal reaches a terminal outcome: Closed Won or Closed Lost (by close date), or Qualified Stalled or Stalled & Ghosted (by the date it went stalled). The metrics in this section are measured on that basis, so they capture the deals that reached an outcome during the period, regardless of when those deals were created.",{size:22})],{spacing:{after:120}}));
k.push(P([run("In June 2026, the Residential pipeline closed 15 deals: ",{}),run("14 won",{bold:true,color:NAVY}),
  run(" and ",{}),run("1 lost",{bold:true,color:NAVY}),
  run(". That headline overstates momentum: June was a light month for formal closings and a heavy one for stalls, with ",{}),run("20 deals",{bold:true,color:NAVY}),
  run(" moving into Qualified Stalled or Stalled & Ghosted, more than the 15 that closed won or lost. Counting those stalls alongside the losses, June’s ",{}),run("adjusted win rate is 40%",{bold:true,color:NAVY}),
  run(" and the adjusted loss rate is 60%.",{})],{spacing:{after:140}}));
k.push(convTable);

// ===== Resolution charts: Close & Adjusted Win Rates =====
sectionHead("Conversion Rates by Resolution Date","Charts and Trends: Close and Adjusted Win Rates",undefined,true);
k.push(P([run("CLOSE RATE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("Deals closed won each month as a share of the deals still open at month-end, resolution-date basis, January to June 2026. The rate climbs as a heavy wave of spring resolutions works down the open book, from 10% in January to 25% in May, with June at 17%.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_close_resolution.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("ADJUSTED WIN RATE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Closed Won as a share of all deals resolved each month (Closed Won, Closed Lost, and stalled deals) on a resolution-date basis, January to June 2026. It has ranged from 28% to 55%, with June at 40% as stalls outweighed the month’s single loss.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_awr_resolution.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

// ===== Resolution charts: Closed Won Activity =====
sectionHead("Conversion Rates by Resolution Date","Charts and Trends: Closed Won Activity",undefined,true);
k.push(P([run("CLOSED WON ACTIVITY",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("Deals closed won each month by value (bars) and count (line), resolution-date basis, January to June 2026. Won value peaked at $768K in February; June closed $375K across 14 deals.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_won_activity.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("AVERAGE DEAL SIZE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Average value of the deals closed won each month (value ÷ count). It swings with the small monthly deal count (from $16.5K in January to $42.6K in February), and June averaged $26.8K.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_won_avg.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

// ===== Resolution charts: Closed Lost Activity =====
sectionHead("Conversion Rates by Resolution Date","Charts and Trends: Closed Lost Activity",undefined,true);
k.push(P([run("CLOSED LOST ACTIVITY",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("Deals closed lost each month by value (bars) and count (line), resolution-date basis, January to June 2026. April was the heaviest loss month at $749K across 22 deals; June lost just one deal ($75K).");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_lost_activity.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("AVERAGE DEAL SIZE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Average value of the deals closed lost each month (value ÷ count). June’s $75.0K reflects a single lost deal; the earlier months ranged from about $22K to $39K.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_lost_avg.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

// ===== Resolution charts: Stalled Activity =====
sectionHead("Conversion Rates by Resolution Date","Charts and Trends: Stalled Activity",undefined,true);
k.push(P([run("STALLED ACTIVITY",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("Deals that went stalled (Qualified Stalled or Stalled & Ghosted) each month by value (bars) and count (line), resolution-date basis, January to June 2026. May spiked to $1.83M across 44 deals; June stalled $442K across 20 deals.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_stalled_activity.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("AVERAGE DEAL SIZE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Average value of the deals that stalled each month (value ÷ count). It ranged from $23.1K in March to $52.8K in February; June averaged $22.1K.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_stalled_avg.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));


// ===== SECTION 3: Conversion Rates by Creation Date =====
const createRows=[
  ["Closed Won (#)","11","1","7","90","1","n/m","+57%"],
  ["Closed Lost (#)","1","1","3","33","1","n/m","-67%"],
  ["Stalled Deals (#)","4","0","7","61","0","n/m","-43%"],
  ["Still Open (#)","16","0","8","43","0","n/m","+100%"],
  ["Adj. Win Rate","69%","n/m","41%","49%","n/m","n/m","+68%"],
  ["Close Rate","22%","n/m","12%","15%","n/m","n/m","+82%"],
];
const ccrows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Metric",COLS[0]),hc("Jun-26",COLS[1],CN),hc("Jun-25",COLS[2],CN),hc("May-26",COLS[3],CN),hc("Jun-26 YTD",COLS[4],CN),hc("Jun-25 YTD",COLS[5],CN),hc("YoY",COLS[6],CN),hc("MoM",COLS[7],CN)]})];
const createLowerBetter={"Closed Lost (#)":true,"Stalled Deals (#)":true};
const createNeutral={"Still Open (#)":true};
const cchg=(v,name)=>{if(createNeutral[name])return NAVY;const c=v.charAt(0);if(c!=="+"&&c!=="-")return NAVY;const lb=createLowerBetter[name]||false;const good=lb?(c==="-"):(c==="+");return good?GREEN:RED;};
const createFn={"Still Open (#)":13,"Adj. Win Rate":14,"Close Rate":15};
createRows.forEach((r,i)=>{const fill=i%2===0?OFF:WHITE;const lf=createFn[r[0]];ccrows.push(new TableRow({cantSplit:true,children:[
  bc(r[0],COLS[0],fill,{bold:true,color:NAVY,fn:lf}),
  bc(r[1],COLS[1],fill,{color:NAVY,align:CN}),
  bc(r[2],COLS[2],fill,{color:NAVYMID,align:CN}),
  bc(r[3],COLS[3],fill,{color:NAVYMID,align:CN}),
  bc(r[4],COLS[4],fill,{color:NAVYMID,align:CN}),
  bc(r[5],COLS[5],fill,{color:NAVYMID,align:CN}),
  bc(r[6],COLS[6],fill,{color:cchg(r[6],r[0]),bold:true,align:CN}),
  bc(r[7],COLS[7],fill,{color:cchg(r[7],r[0]),bold:true,align:CN})]}));});
const createTable=new Table({columnWidths:COLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:ccrows});

sectionHead("Conversion Rates by Creation Date","Summary & Key Metrics",undefined,true);
k.push(P([run("Creation date",{bold:true,color:NAVY,size:22}),run(" groups deals by the month they were created and tracks where each cohort stands today, by current stage. Where the resolution-date view measures deals as they reach an outcome, this view follows a fixed group of deals forward, filling in over time as they close, stall, or remain open. Recent cohorts still hold many unresolved deals, so their conversion rates are immature and tend to rise as the cohort ages.",{size:22})],{spacing:{after:120}}));
k.push(P([run("Of the ",{}),run("32 deals created in June 2026",{bold:true,color:NAVY}),
  run(", 11 have closed won, 1 closed lost, and 4 have stalled, while ",{}),run("16 (half the cohort) remain open",{bold:true,color:NAVY}),
  run(". Because so much of a young cohort is unresolved, its ",{}),run("69% adjusted win rate",{bold:true,color:NAVY}),
  run(" reads high, reflecting only the 16 deals that have reached an outcome so far. On a close-rate basis, ",{}),run("7 of June’s 32 created deals (22%)",{bold:true,color:NAVY}),
  run(" closed won within June itself, and across the 2026 book ",{}),run("34 of 227 (15%)",{bold:true,color:NAVY}),run(" closed in their creation month.",{})],{spacing:{after:140}}));
k.push(createTable);

sectionHead("Conversion Rates by Creation Date","Charts and Trends: Close Rates",undefined,true);
k.push(P([run("SAME-MONTH CLOSE RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(16)],{spacing:{after:36},keepNext:true}));
chartSub("Of the deals created each month, the share that closed won within that same calendar month. Fixed at month-end, so, unlike a cumulative to-date rate, it is directly comparable across cohorts and unaffected by maturity.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_samemonth.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("TRAILING 3-MONTH CLOSE RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(17)],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Of the deals created in each trailing three-month window, the share that closed won within that same window. Higher than the same-month rate because deals get up to three months to close; the most recent window reads slightly low, as its newest deals have had less time.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_t3close.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("TRAILING 6-MONTH CLOSE RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(18)],{spacing:{before:170,after:36},keepNext:true}));
chartSub("The one window with a full six months of clean data: of the 227 deals created January–June 2026, 36% closed won within that window. Earlier six-month windows aren’t shown because they reach into the mid-2025 historical import.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_t6close.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

sectionHead("Conversion Rates by Creation Date","Charts and Trends: Adjusted Win Rate",undefined,true);
k.push(P([run("SAME-MONTH ADJUSTED WIN RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(19)],{spacing:{after:36},keepNext:true}));
chartSub("Of the deals created and resolved in the same calendar month, the adjusted win rate: wins as a share of all resolved deals (wins, losses, stalls, and ghosts). Early months read 100% because the only same-month resolutions were wins; losses and stalls take longer to surface.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_sm_awr.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("TRAILING 3-MONTH ADJUSTED WIN RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(20)],{spacing:{before:170,after:36},keepNext:true}));
chartSub("The same measure over each trailing three-month window: of deals created and resolved within the window, the share won. It eases from 69% to 55% as the more recent windows take in more stalls.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_t3_awr.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("TRAILING 6-MONTH ADJUSTED WIN RATE",{bold:true,color:NAVY,size:27,caps:true}),new FootnoteReferenceRun(21)],{spacing:{before:170,after:36},keepNext:true}));
chartSub("The one clean six-month window: of the 163 deals created and resolved within January–June 2026, 50% were wins, right at the benchmark. Earlier windows aren’t shown because they reach into the mid-2025 import.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_t6_awr.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

// ===== SECTION 4: Sales Velocity =====
sectionHead("Sales Velocity","Summary & Key Metrics",undefined,true);
k.push(P([run("Sales velocity distills the pipeline into a single throughput measure: how quickly the open book is expected to convert into recorded revenue. It combines four levers: the number of open deals, the rate at which they win, the average deal value, and how long deals take to close. Improvement comes from a larger open book, a higher win rate, larger deals, or a shorter cycle. The metrics below are measured on the live 2026 pipeline; because they lean on the open book and 2026 win rates, prior-year columns are shown as n/m, as the pipeline held almost no deals before mid-2025.",{size:22,color:CHAR})],{spacing:{after:150}}));
k.push(velSumTable);

sectionHead("Sales Velocity","Charts and Trends",undefined,true);
k.push(P([run("AVERAGE SALES CYCLE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{after:36},keepNext:true}));
chartSub("Average days from deal creation to Closed Won, measured on the deals won each month, January to June 2026. It has swung between 38 and 99 days (May’s spike reflects a handful of long-cycle closings), with June back down to 49.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_cycle.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

k.push(P([run("AVERAGE OPEN DEAL AGE",{bold:true,color:NAVY,size:27,caps:true})],{spacing:{before:170,after:36},keepNext:true}));
chartSub("Average age (days since creation) of the deals currently in an open stage (Field Measure Scheduled, Design & Estimation, Proposal Sent, Revision), excluding won, lost, and stalled deals. June’s open book averages 107 days old; this seeds a month-over-month trend that will show whether the pipeline is aging or accelerating.");
k.push(P([new ImageRun({type:"png",data:fs.readFileSync("chart_openage.png"),transformation:{width:540,height:228}})],{alignment:CN,spacing:{after:0}}));

// ===== SECTION 5: Stage Bottleneck Analysis =====
sectionHead("Stage Bottleneck Analysis","Summary & Key Metrics",undefined,true);
k.push(P([run("Stage Bottleneck Analysis reads the pipeline stage by stage: the share of deals reaching each stage that went on to win (Conversion), how long winning deals took to close from that point (Cycle Time), how long the deals currently in each stage have been sitting there (Avg. Days in Stage), and how many are stuck beyond 30 days (Aged Deals). The Qualified Stalled, Stalled & Ghosted, and Closed Lost rows track recovery: whether deals are working back out of those dead stages and closing, a read on how well proactive re-engagement is paying off.",{size:22,color:CHAR})],{spacing:{after:150}}));
const BNCOLS=[2760,1650,1650,1650,1650];
const bnRow=(label,cv,cy,ds,ag,fill)=>new TableRow({cantSplit:true,children:[
  bc(label,BNCOLS[0],fill,{bold:true,color:NAVY}),
  bc(cv,BNCOLS[1],fill,{color:NAVY,align:CN}),
  bc(cy,BNCOLS[2],fill,{color:NAVYMID,align:CN}),
  bc(ds,BNCOLS[3],fill,{color:NAVYMID,align:CN}),
  bc(ag,BNCOLS[4],fill,{color:NAVYMID,align:CN})]});
const bnrows=[new TableRow({tableHeader:true,cantSplit:true,children:[
  hc("Metric",BNCOLS[0]),hc("Conversion",BNCOLS[1],CN,25),hc("Cycle Time",BNCOLS[2],CN,26),hc("Avg. Days in Stage",BNCOLS[3],CN,27),hc("Aged Deals",BNCOLS[4],CN,28)]})];
bnrows.push(bnRow("Field Measure Scheduled","34%","50","24","2",OFF));
bnrows.push(bnRow("Design & Estimation","38%","58","124","12",WHITE));
bnrows.push(bnRow("Proposal Sent","37%","39","83","26",OFF));
bnrows.push(bnRow("Revision","56%","32","62","4",WHITE));
bnrows.push(bnRow("Qualified Stalled","11%","n/a","131","n/a",OFF));
bnrows.push(bnRow("Stalled & Ghosted","0%","n/a","56","n/a",WHITE));
bnrows.push(bnRow("Closed Lost","0%","n/a","n/a","n/a",OFF));
const bnTable=new Table({columnWidths:BNCOLS,width:{size:TW,type:WidthType.DXA},
  borders:{top:border,bottom:border,left:border,right:border,insideHorizontal:border,insideVertical:border},rows:bnrows});
k.push(bnTable);

// ===== FRONT MATTER: Title Page + Table of Contents =====
const front=[];
front.push(P([run("Kitchen Concepts Plus, LLC",{bold:true,color:NAVY,size:48,font:TITLE})],{alignment:CN,spacing:{before:2400,after:180}}));
front.push(P([run(" ",{size:6})],{alignment:CN,spacing:{after:230},border:{bottom:{style:BorderStyle.SINGLE,size:12,color:COPPER,space:6}}}));
front.push(P([run("Monthly Residential Performance Report",{bold:true,color:NAVY,size:28,font:TITLE})],{alignment:CN,spacing:{after:120}}));
front.push(P([run("June 2026",{bold:true,color:COPPER,size:28,font:TITLE})],{alignment:CN,spacing:{after:0}}));
front.push(new Paragraph({children:[new PageBreak()]}));

front.push(P([run("Contents",{bold:true,color:NAVY,size:40,font:TITLE})],{spacing:{before:160,after:80},border:{bottom:{style:BorderStyle.SINGLE,size:10,color:COPPER,space:8}}}));
const tocMain=(label,pg)=>new Paragraph({tabStops:[{type:TabStopType.RIGHT,position:9360,leader:LeaderType.DOT}],spacing:{before:200,after:40},children:[run(label,{bold:true,color:NAVY,size:26}),new TextRun({children:[new Tab()]}),run(pg,{bold:true,color:NAVY,size:26})]});
const tocSub=(label,pg)=>new Paragraph({tabStops:[{type:TabStopType.RIGHT,position:9360,leader:LeaderType.DOT}],spacing:{after:30},indent:{left:360},children:[run(label,{color:NAVYMID,size:23}),new TextRun({children:[new Tab()]}),run(pg,{color:NAVYMID,size:23})]});
front.push(tocMain("Pipeline Volume & Coverage","3"));
front.push(tocSub("Summary & Key Metrics","3"));
front.push(tocSub("Charts and Trends","4"));
front.push(tocMain("Conversion Rates by Resolution Date","6"));
front.push(tocSub("Summary & Key Metrics","6"));
front.push(tocSub("Charts and Trends: Close and Adjusted Win Rates","7"));
front.push(tocSub("Charts and Trends: Closed Won Activity","8"));
front.push(tocSub("Charts and Trends: Closed Lost Activity","9"));
front.push(tocSub("Charts and Trends: Stalled Activity","10"));
front.push(tocMain("Conversion Rates by Creation Date","11"));
front.push(tocSub("Summary & Key Metrics","11"));
front.push(tocSub("Charts and Trends: Close Rates","12"));
front.push(tocSub("Charts and Trends: Adjusted Win Rate","14"));
front.push(tocMain("Sales Velocity","16"));
front.push(tocSub("Summary & Key Metrics","16"));
front.push(tocSub("Charts and Trends","17"));
front.push(tocMain("Stage Bottleneck Analysis","18"));
front.push(tocSub("Summary & Key Metrics","18"));
front.push(new Paragraph({children:[new PageBreak()]}));

const document=new Document({styles:{default:{document:{run:{font:GARA,size:24,color:CHAR}}},characterStyles:[{id:"FootnoteReference",name:"Footnote Reference",basedOn:"DefaultParagraphFont",run:{superScript:true,color:COPPER,bold:true}}]},
  footnotes:{
    2:{children:[P([run("New Deals ($) is the gross recorded value of all deals created in the period, regardless of current stage. It differs from Open Deals ($), which counts only deals created in the period that remain in an active open stage.",{size:15,color:CHAR})])]},
    3:{children:[P([run("Open Deals (#) is cohort-based: deals created in the period that remain in an active open stage (Field Measure Scheduled, Design & Estimation, Proposal Sent, or Revision), excluding Closed Won/Lost, Qualified Stalled, and Stalled & Ghosted, measured at the reporting date. Prior-period, year-to-date, and prior-year columns are shown as n/a because this open count decays as a cohort matures and is not comparable across periods. The Total Open Pipeline chart on the following page begins a month-over-month backlog that will support that comparison going forward.",{size:15,color:CHAR})])]},
    4:{children:[P([run("Open Deals ($) is the recorded value of those same open active deals, and like the count it is a cohort snapshot that decays as deals mature. Prior-period, year-to-date, and prior-year columns are therefore shown as n/a; the Total Open Pipeline chart on the following page begins a comparable month-over-month backlog.",{size:15,color:CHAR})])]},
    7:{children:[P([run("Stalled Deals counts deals that entered the Qualified Stalled or Stalled & Ghosted stages during the period, measured by the date they went stalled. This is the same resolution-date basis used for the Adjusted Win Rate below.",{size:15,color:CHAR})])]},
    8:{children:[P([run("Close Rate = deals that closed won during the period (by close date) divided by all deals still open in active stages (Field Measure Scheduled, Design & Estimation, Proposal Sent, Revision) at period-end, regardless of when those open deals were created; 84 deals were open at June month-end and 87 at May month-end. It measures the period’s won volume against the open book still in play, a different lens from the Conversion Rates by Creation Date charts, which measure wins against the deals created in the period. Year-to-date and prior-year columns are shown as n/m because cumulative wins outrun the open book (pushing the ratio past 100%) and the pipeline held almost no open deals before mid-2025.",{size:15,color:CHAR})])]},
    9:{children:[P([run("Adjusted Win Rate counts Qualified Stalled and Stalled & Ghosted as losses, on a resolution-date basis (Closed Won and Closed Lost by close date; stalled deals by the date they went stalled). Adjusted Win Rate = Closed Won / (Closed Won + Closed Lost + Qualified Stalled + Stalled & Ghosted).",{size:15,color:CHAR})])]},
    16:{children:[P([run("Same-month close rate: of all deals created in the month, the share that reached Closed Won within that same calendar month. It is fully determined by month-end, so, unlike a cumulative to-date rate, it is directly comparable across cohorts and not affected by cohort maturity.",{size:15,color:CHAR})])]},
    17:{children:[P([run("Trailing three-month close rate: of all deals created in the three-month window ending each month, the share that reached Closed Won within that same window. Like the same-month rate it measures closing speed rather than eventual outcome, and the most recent window is modestly understated because its latest-created deals have had less time to close.",{size:15,color:CHAR})])]},
    18:{children:[P([run("Trailing six-month close rate: of the 227 deals created January through June 2026, the share that reached Closed Won within that same window. Only this window is shown because any earlier six-month window reaches into the mid-2025 historical-import batches. Like the shorter windows, it measures closing speed rather than eventual outcome.",{size:15,color:CHAR})])]},
    19:{children:[P([run("Same-month adjusted win rate: among deals created and reaching a terminal outcome within the same calendar month, wins as a share of all resolved deals (Closed Won, Closed Lost, Qualified Stalled, and Stalled & Ghosted). Wins and losses are dated by close date, stalls by the date entered. Deals still open, or resolved in a later month, are excluded, so it captures only fast resolutions, which skew to wins.",{size:15,color:CHAR})])]},
    20:{children:[P([run("The same adjusted win rate over each trailing three-month window: of deals created and resolved within the window, wins as a share of all resolved deals. It measures the win rate among quick resolutions rather than the cohort’s eventual outcome, so it runs above the resolution-date trend.",{size:15,color:CHAR})])]},
    21:{children:[P([run("Trailing six-month adjusted win rate: of the 163 deals created and resolved within January through June 2026, the share won among all resolved deals (Closed Won, Closed Lost, Qualified Stalled, and Stalled & Ghosted). Only this window is shown because any earlier six-month window reaches into the mid-2025 historical import.",{size:15,color:CHAR})])]},
    13:{children:[P([run("Still Open counts deals from the cohort that remain in an active open stage (Field Measure Scheduled, Design & Estimation, Proposal Sent, or Revision) at the reporting date. A large open share marks an immature cohort whose conversion rates are not yet settled.",{size:15,color:CHAR})])]},
    14:{children:[P([run("Adjusted Win Rate is create-cohort based here: of the cohort’s resolved deals (Closed Won, Closed Lost, Qualified Stalled, and Stalled & Ghosted), the share Closed Won. Deals still open are excluded, so recent cohorts read high until they mature.",{size:15,color:CHAR})])]},
    15:{children:[P([run("Close Rate is the share of deals created in the period that closed won within that same calendar month. It is fixed at month-end, so it is directly comparable across cohorts and unaffected by cohort maturity, and it matches the same-month close-rate chart on the following page.",{size:15,color:CHAR})])]},
    22:{children:[P([run("Average Sales Cycle is the mean number of days from deal creation to Closed Won (HubSpot days-to-close), measured across the deals won in the period. Lower is faster. The 2025 columns are shown as n/m because pre-mid-2025 deals were back-filled with historical close dates that do not reflect a real selling cycle.",{size:15,color:CHAR})])]},
    23:{children:[P([run("Average Deal Age (Open) is the mean number of days the currently open deals have been in the pipeline (report date minus create date), across the 88 deals in active open stages as of the report date. Rising age signals a slowing or stagnant pipeline. It is a point-in-time snapshot, so prior periods are shown as n/a; month-over-month tracking builds from here.",{size:15,color:CHAR})])]},
    24:{children:[P([run("Sales Velocity = (open deals × win rate × average deal size) ÷ average sales cycle, expressed as recorded revenue per day. Win rate is the Adjusted Win Rate (Closed Won ÷ Closed Won + Closed Lost + stalled). June: (84 open × 40% × $26,815) ÷ 49 days ≈ $18.4K per day. It is sensitive to the cycle-length and win-rate inputs, which swing month to month.",{size:15,color:CHAR})])]},
    25:{children:[P([run("Conversion is the share of all deals that entered the stage which have since reached Closed Won. For Field Measure through Revision it is forward conversion; for Qualified Stalled, Stalled & Ghosted, and Closed Lost it is a recovery rate: deals that re-activated from a stalled or lost stage and went on to win. Closed Lost is measured on the live 2026 pipeline to exclude the mid-2025 historical import. Deals still open sit in the active-stage denominators, so those figures are floors that rise as open deals resolve.",{size:15,color:CHAR})])]},
    26:{children:[P([run("Cycle Time is the average days from when a won deal entered the stage to its close date (year-to-date 2026), across won deals that passed through the stage. It is not applicable to the stalled and lost categories, which are outcomes rather than steps toward a win.",{size:15,color:CHAR})])]},
    27:{children:[P([run("Avg. Days in Stage is a point-in-time snapshot: for the deals sitting in each stage as of the report date, the average number of days they have been there. A rising figure signals deals stagnating. The Qualified Stalled and Stalled & Ghosted rows show how long stalled deals have been sitting; Closed Lost is terminal, so n/a.",{size:15,color:CHAR})])]},
    28:{children:[P([run("Aged Deals is the count of deals currently sitting in the stage that entered it more than 30 days ago, a point-in-time snapshot of where open deals are stuck. Shown only for the active open stages.",{size:15,color:CHAR})])]},
  },
  sections:[{properties:{titlePage:true,page:{size:{width:12240,height:15840},margin:{top:1440,bottom:1440,left:1440,right:1440}}},
    footers:{default:new Footer({children:[P([new TextRun({text:"Internal  ·  Private & Confidential  ·  Page ",font:GARA,size:18,color:NAVYMID}),new TextRun({children:[PageNumber.CURRENT],font:GARA,size:18,color:NAVYMID})],
      {border:{top:{style:BorderStyle.SINGLE,size:4,color:TINT,space:6}},alignment:CN})]}),
      first:new Footer({children:[P([new TextRun({text:"Strictly Private & Confidential",font:GARA,size:18,color:NAVYMID})],{alignment:CN})]})},children:front.concat(k)}]});
Packer.toBuffer(document).then(b=>{fs.writeFileSync("AEP_Pipeline_Volume_Coverage_June2026.docx",b);console.log("written",b.length);});
