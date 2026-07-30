import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

NAVY='#1A2744'; COPPER='#C48259'; NAVYMID='#2E3D5F'; NAVYLIGHT='#6B7A99'; CHAR='#3A3A3A'; TINT='#D4C5B5'

# ===== SHARED CHART STYLE (must stay identical in make_trends_chart.py) =====
plt.rcParams.update({'font.family':'serif','font.serif':['DejaVu Serif'],'font.size':10,'text.color':CHAR,
  'axes.edgecolor':'#C9C4BA','axes.labelcolor':CHAR,'xtick.color':CHAR,'ytick.color':CHAR})
FIGSIZE=(7.4,3.125); DPI=170
LBL=10   # data labels (numbers on bars / lines / segments)
KEY=10   # legend / key text
TICK=10  # x-axis category labels
AX=9     # x-axis titles
BEN=9    # benchmark annotations
MARGINS=dict(left=0.04,right=0.96,top=0.86,bottom=0.24)
# ===========================================================================

months=['Feb-26','Mar-26','Apr-26','May-26','Jun-26']

def seg_labels(ax,lost,qs,gh):
    for i in range(len(lost)):
        segs=[(lost[i],lost[i]/2.0,NAVY),(qs[i],lost[i]+qs[i]/2.0,COPPER),(gh[i],lost[i]+qs[i]+gh[i]/2.0,NAVYLIGHT)]
        for val,yc,col in segs:
            if val>0:
                ax.text(i,yc,str(val),ha='center',va='center',color=col,fontweight='bold',fontsize=LBL,
                        bbox=dict(boxstyle='round,pad=0.14',fc='white',ec='none',alpha=0.92),zorder=5)

# ---- Chart 1: Adj Win Rate rolling 3-mo + benchmark (refreshed to current data) ----
vals=[42,39,43,37,33]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(months,vals,color=NAVY,width=0.58,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(4.45,50.6,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='right',va='bottom')
for b,v in zip(bars,vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,60); ax.set_yticks([])
ax.set_xlabel('Trailing 3 months ending (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_awr.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 1a: Monthly Adj Win Rate, trailing 12 months (Aug & Nov 2025 excluded as import) ----
ttm_months=['Jul-25','Sep-25','Oct-25','Dec-25','Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
ttm_vals=[53,48,89,85,29,40,55,37,28,40]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(ttm_months,ttm_vals,color=NAVY,width=0.66,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(9.45,51.5,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='right',va='bottom')
for b,v in zip(bars,ttm_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.6,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL-1)
ax.set_ylim(0,102); ax.set_yticks([])
ax.set_xlabel('Adjusted win rate by month  ·  Aug & Nov 2025 excluded (historical import)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK-1)
plt.savefig('chart_awr_ttm.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 1b: Monthly Adj Win Rate, trailing 6 months ----
m6_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
m6_vals=[29,40,55,37,28,40]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(m6_months,m6_vals,color=NAVY,width=0.58,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(5.45,51,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='right',va='bottom')
for b,v in zip(bars,m6_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.2,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,70); ax.set_yticks([])
ax.set_xlabel('Adjusted win rate by month (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_awr_6mo.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 2: stacked lost/stalled counts (unused in report) ----
lost=[41,48,47,44,36]; qs=[18,21,18,29,39]; gh=[0,0,0,24,30]
tot=[l+q+g for l,q,g in zip(lost,qs,gh)]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
b1=ax.bar(months,lost,color=NAVY,width=0.58,label='Closed Lost',zorder=3)
b2=ax.bar(months,qs,bottom=lost,color=COPPER,width=0.58,label='Qualified Stalled',zorder=3)
b3=ax.bar(months,gh,bottom=[l+q for l,q in zip(lost,qs)],color=NAVYLIGHT,width=0.58,label='Stalled & Ghosted',zorder=3)
seg_labels(ax,lost,qs,gh)
for i,t in enumerate(tot):
    ax.text(i,t+1.5,str(t),ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,120); ax.set_yticks([])
ax.set_xlabel('Trailing 3 months ending (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
ax.legend(frameon=False,fontsize=KEY,loc='upper center',ncol=3,bbox_to_anchor=(0.5,-0.22))
plt.savefig('chart_stall.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 3: Adj Win Rate by create cohort, rolling 3-mo + benchmark ----
vals3=[49,47,50,47,53]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(months,vals3,color=NAVY,width=0.58,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(-0.35,52.6,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='left',va='bottom')
for b,v in zip(bars,vals3):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,60); ax.set_yticks([])
ax.set_xlabel('Trailing 3 months created (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_awr_cohort.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 4: stacked lost/stalled counts by create cohort (unused in report) ----
lostc=[32,21,18,8,8]; qsc=[22,31,22,17,11]; ghc=[8,13,9,13,9]
totc=[l+q+g for l,q,g in zip(lostc,qsc,ghc)]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
ax.bar(months,lostc,color=NAVY,width=0.58,label='Closed Lost',zorder=3)
ax.bar(months,qsc,bottom=lostc,color=COPPER,width=0.58,label='Qualified Stalled',zorder=3)
ax.bar(months,ghc,bottom=[l+q for l,q in zip(lostc,qsc)],color=NAVYLIGHT,width=0.58,label='Stalled & Ghosted',zorder=3)
seg_labels(ax,lostc,qsc,ghc)
for i,t in enumerate(totc):
    ax.text(i,t+1.5,str(t),ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,120); ax.set_yticks([])
ax.set_xlabel('Trailing 3 months created (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
ax.legend(frameon=False,fontsize=KEY,loc='upper center',ncol=3,bbox_to_anchor=(0.5,-0.22))
plt.savefig('chart_stall_cohort.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 5: Cumulative Adjusted Win Rate (2026 create cohort) ----
cum_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
cum_vals=[43,47,47,48,47,49]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(cum_months,cum_vals,color=NAVY,width=0.62,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(-0.45,52.6,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='left',va='bottom')
for b,v in zip(bars,cum_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,60); ax.set_yticks([])
ax.set_xlabel('Deals created January through month shown (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.set_axisbelow(True)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_cum.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 6: Cohort Outcome Mix (create cohort, by current stage) ----
cm_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
won =[23,22,13,14,7,11]
lost=[9,14,0,6,3,1]
stal=[21,7,14,8,7,4]
opn =[6,3,3,7,8,16]
tot=[w+l+s+o for w,l,s,o in zip(won,lost,stal,opn)]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
ax.bar(cm_months,won,color=NAVY,width=0.62,label='Closed Won',zorder=3)
ax.bar(cm_months,lost,bottom=won,color=COPPER,width=0.62,label='Closed Lost',zorder=3)
b2=[w+l for w,l in zip(won,lost)]
ax.bar(cm_months,stal,bottom=b2,color=NAVYLIGHT,width=0.62,label='Stalled',zorder=3)
b3=[w+l+s for w,l,s in zip(won,lost,stal)]
ax.bar(cm_months,opn,bottom=b3,color=TINT,width=0.62,label='Still Open',zorder=3)
def seg4(ax,series_list,txtcolors):
    n=len(series_list[0])
    for i in range(n):
        base=0
        for series,tc in zip(series_list,txtcolors):
            v=series[i]
            if v>0:
                ax.text(i,base+v/2.0,str(v),ha='center',va='center',color=tc,fontweight='bold',fontsize=LBL,
                        bbox=dict(boxstyle='round,pad=0.12',fc='white',ec='none',alpha=0.92),zorder=5)
            base+=v
seg4(ax,[won,lost,stal,opn],[NAVY,COPPER,NAVYLIGHT,CHAR])
for i,t in enumerate(tot):
    ax.text(i,t+1.5,str(t),ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,max(tot)*1.18); ax.set_yticks([])
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
ax.legend(frameon=False,fontsize=KEY,loc='upper center',ncol=4,bbox_to_anchor=(0.5,-0.16))
plt.savefig('chart_cohort_mix.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 7: Created-to-Won by cohort ----
c2w_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
c2w=[39,48,43,40,28,34]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(c2w_months,c2w,color=NAVY,width=0.6,zorder=3)
for b,v in zip(bars,c2w):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,60); ax.set_yticks([])
ax.set_xlabel('Deals created in month shown (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_c2w.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 8: Same-month close rate (created and closed won in same calendar month) ----
sm_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
sm_vals=[12,9,17,23,12,22]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(sm_months,sm_vals,color=NAVY,width=0.6,zorder=3)
for b,v in zip(bars,sm_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,40); ax.set_yticks([])
ax.set_xlabel('Share of each month’s created deals that closed won that same month (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_samemonth.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 9: Trailing 3-month close rate (created and closed won within the same 3-mo window) ----
t3_months=['Mar-26','Apr-26','May-26','Jun-26']
t3_vals=[26,31,30,28]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(t3_months,t3_vals,color=NAVY,width=0.52,zorder=3)
for b,v in zip(bars,t3_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,40); ax.set_yticks([])
ax.set_xlabel('Deals created in the trailing 3 months, closed won within that window (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_t3close.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Chart 10: Trailing 6-month close rate (only the clean Jun window = Jan–Jun 2026) ----
t6_months=['Jun-26']
t6_vals=[36]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bpos=list(range(len(t6_months)))
bars=ax.bar(bpos,t6_vals,color=NAVY,width=0.6,zorder=3)
ax.set_xlim(-1.5,1.5)
for b,v in zip(bars,t6_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.0,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,40); ax.set_yticks([])
ax.set_xticks(bpos); ax.set_xticklabels(t6_months)
ax.tick_params(length=0,labelsize=TICK)
ax.set_xlabel('Deals created Jan–Jun 2026, closed won within that window',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
plt.savefig('chart_t6close.png',dpi=DPI,facecolor='white'); plt.close()

# ===== Adjusted Win Rate by create cohort, resolved-within-window (mirrors the close-rate charts) =====
# ---- Same-month adjusted win rate ----
sma_months=['Jan-26','Feb-26','Mar-26','Apr-26','May-26','Jun-26']
sma_vals=[100,100,100,89,60,70]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(sma_months,sma_vals,color=NAVY,width=0.6,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(-0.45,45,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='left',va='top')
for b,v in zip(bars,sma_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.5,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,112); ax.set_yticks([])
ax.set_xlabel('Deals created and resolved in the same calendar month (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_sm_awr.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Trailing 3-month adjusted win rate ----
t3a_months=['Mar-26','Apr-26','May-26','Jun-26']
t3a_vals=[69,67,55,55]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bars=ax.bar(t3a_months,t3a_vals,color=NAVY,width=0.52,zorder=3)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(-0.45,45,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='left',va='top')
for b,v in zip(bars,t3a_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.5,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,112); ax.set_yticks([])
ax.set_xlabel('Deals created and resolved within the trailing 3-month window (2026)',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.tick_params(length=0,labelsize=TICK)
plt.savefig('chart_t3_awr.png',dpi=DPI,facecolor='white'); plt.close()

# ---- Trailing 6-month adjusted win rate (single clean Jun window) ----
t6a_months=['Jun-26']
t6a_vals=[50]
fig,ax=plt.subplots(figsize=FIGSIZE)
fig.subplots_adjust(**MARGINS)
bpos=list(range(len(t6a_months)))
bars=ax.bar(bpos,t6a_vals,color=NAVY,width=0.6,zorder=3)
ax.set_xlim(-1.5,1.5)
ax.axhline(50,color=COPPER,linestyle=(0,(5,3)),linewidth=1.8,zorder=4)
ax.text(-1.45,45,'Benchmark  50%',color=COPPER,fontsize=BEN,fontweight='bold',ha='left',va='top')
for b,v in zip(bars,t6a_vals):
    ax.text(b.get_x()+b.get_width()/2,v+1.5,f'{v}%',ha='center',va='bottom',color=NAVY,fontweight='bold',fontsize=LBL)
ax.set_ylim(0,112); ax.set_yticks([])
ax.set_xticks(bpos); ax.set_xticklabels(t6a_months)
ax.tick_params(length=0,labelsize=TICK)
ax.set_xlabel('Deals created Jan–Jun 2026, resolved within that window',fontsize=AX,color=NAVYMID)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
plt.savefig('chart_t6_awr.png',dpi=DPI,facecolor='white'); plt.close()
print("charts done")
