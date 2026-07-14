import plotly.express as px
import plotly.graph_objects as go
BLUE="#2563eb"; PALETTE=[BLUE,"#14b8a6","#f59e0b","#8b5cf6","#ec4899","#64748b"]
def style(fig, height=330):
    fig.update_layout(height=height,margin=dict(l=8,r=8,t=16,b=8),paper_bgcolor="white",plot_bgcolor="white",font=dict(family="Inter, sans-serif",color="#475569"),legend=dict(orientation="h",y=-.18),hoverlabel=dict(bgcolor="#102a43",font_color="white"))
    fig.update_xaxes(showgrid=True,gridcolor="#edf2f7",zeroline=False); fig.update_yaxes(showgrid=False,zeroline=False); return fig
def monthly_sales_trend(df):
    d=df.groupby("Month Start",as_index=False).Sales.sum().sort_values("Month Start"); f=px.line(d,x="Month Start",y="Sales",markers=True)
    f.update_traces(line=dict(color=BLUE,width=3),marker=dict(size=6,color="white",line=dict(color=BLUE,width=2)),fill="tozeroy",fillcolor="rgba(37,99,235,.08)"); f.update_yaxes(tickprefix="$"); return style(f)
def donut(df, group, value="Sales", height=330):
    d=df.groupby(group,as_index=False)[value].sum().sort_values(value,ascending=False); f=px.pie(d,names=group,values=value,hole=.68,color_discrete_sequence=PALETTE)
    f.update_traces(textinfo="percent",textposition="outside",hovertemplate="%{label}<br>$%{value:,.0f}<br>%{percent}<extra></extra>"); f.add_annotation(text=f"<b>{value}</b>",x=.5,y=.5,showarrow=False,font=dict(size=14,color="#102a43")); return style(f,height)
def horizontal_bar(df, group, value, limit=None, height=330):
    d=df.groupby(group,as_index=False)[value].sum().sort_values(value,ascending=False); d=d.head(limit) if limit else d; d=d.sort_values(value); f=px.bar(d,x=value,y=group,orientation="h",color_discrete_sequence=[BLUE])
    f.update_traces(marker=dict(cornerradius=5),hovertemplate=f"%{{y}}<br>{value}: $%{{x:,.0f}}<extra></extra>"); f.update_xaxes(tickprefix="$" if value in {"Sales","Profit"} else ""); f.update_yaxes(tickfont=dict(size=10)); return style(f,height)
