// Offline export. The working copy is intentionally separate from the source CSV.
async function makeDeck(values) {
  const deck=new PptxGenJS();
  deck.layout='LAYOUT_WIDE';
  deck.author='Vibe Video';
  deck.title='2026 年度订单量 · 模拟数据';
  const ink='101F1D',green='007D6D',paper='F7F7F1',mint='8DF2C3',grey='50685F';
  const total=sum(values), modified=values.some((v,i)=>orig[i]!==v);
  const labels=['Q1','Q2','Q3','Q4'];
  const source='模拟数据  /  monthly-orders.csv'+(modified?'  +  手动调整 '+labels.filter((v,i)=>orig[i]!==values[i]).join('、'):'');
  function add(s,t,x,y,w,h,fs,opts={}){
    s.addText(t,{x,y,w,h,fontSize:fs,color:ink,fontFace:'PingFang SC',margin:0,breakLine:false,align:'left',valign:'middle',paraSpaceAfter:0,paraSpaceBefore:0,...opts});
  }
  function rect(s,x,y,w,h,fill){s.addShape(deck.ShapeType.rect,{x,y,w,h,line:{transparency:100},fill:{color:fill}})}
  function base(page,title,foot=source){
    const s=deck.addSlide();s.background={color:paper};
    add(s,'2026    /    年度订单量',.68,.36,7,.4,15,{bold:true,color:green});
    add(s,'0'+page+'    /    05',10.51,.36,2.1,.4,14,{align:'right',fontFace:'Arial'});
    rect(s,.68,.91,11.94,.015,ink);
    add(s,title,.68,1.21,12,.8,36,{bold:true});
    rect(s,.68,6.71,11.94,.012,'BCCAC4');
    add(s,foot,.68,6.84,12,.31,12,{color:grey});
    return s;
  }
  let s=base(1,'全年订单总量');
  add(s,fmt(total)+' 单',.61,2.05,11.9,2.29,113,{color:green,bold:true});
  add(s,modified?'调整后的模拟结果，原始月表合计为 1,200 单。':'根据一至十二月的模拟订单数据汇总。',.71,4.59,11.9,.53,22);
  add(s,labels.map((q,i)=>q+'   '+fmt(values[i])+' 单').join('      /      '),.71,5.58,11.9,.55,20,{color:grey});
  s=base(2,'季度订单量对比');
  add(s,'单位  /  单',9.4,1.38,3.2,.58,16,{color:grey,align:'right'});
  s.addChart(deck.ChartType.bar,[{name:'订单量（单）',labels,values}],{
    x:.68,y:2.12,w:11.94,h:4.25,barDir:'col',catAxisLabelFontSize:17,
    catAxisLabelColor:ink,catAxisLineColor:ink,catAxisLabelFontBold:true,
    valAxisLabelColor:grey,valAxisLabelFontSize:13,valAxisLineShow:false,
    valAxisMinVal:0,valAxisMaxVal:Math.max(600,Math.ceil(Math.max(...values)*1.15/100)*100),
    valGridLine:{color:'CDD7D1',size:.7},showLegend:false,showValue:true,
    chartColors:['82BEB0','82BEB0','82BEB0',green],dataLabelPosition:'outEnd',
    dataLabelColor:ink,dataLabelFormatCode:'#,##0',dataLabelFormatBold:true,dataLabelFormatFontSize:20
  });
  function lines(sl,items){
    items.forEach(([title,body],i)=>{
      const y=2.52+i*1.32;
      rect(sl,.71,y+.04,.08,.59,i===0?green:'82BEB0');
      add(sl,title,1.02,y,2.95,.67,21,{bold:true,color:green});
      add(sl,body,3.98,y-.17,8.61,1,20);
    });
  }
  s=base(3,'下单页改版后，团队启动老客回访','模拟项目纪要  /  2026-06-30、2026-12-14');
  lines(s,[['06 月','完成下单页改版，开始记录渠道来源。'],['10 月','上线老客回访流程。'],['11 月','启动两版召回文案的对照测试。']]);
  s=base(4,'哪些结论还不能下？','模拟项目纪要  /  2026-06-30、2026-12-14');
  lines(s,[['渠道贡献','改版前缺少完整的归因记录，无法拆分新增订单来源。'],['复购率','缺少复购用户数，暂时无法判断老客回访效果。'],['获客成本','尚未提供各渠道费用，无法比较投入回报。']]);
  s=base(5,'下次复盘前，补齐三项数据','模拟项目纪要  /  2026-12-14');
  lines(s,[['01   渠道','补录各渠道投放费用，统一成本统计口径。'],['02   老客','核查复购用户数，按相同时间范围计算复购率。'],['03   文案','对比两版召回文案的转化率，记录测试样本量。']]);
  await deck.writeFile({fileName:'2026-orders-'+(modified?'adjusted':'original')+'.pptx',compression:true});
}
