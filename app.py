from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='Business Intelligence | Analytics Lab', page_icon='📊', layout='wide')
ROOT = Path(__file__).parent
@st.cache_data
def load():
    w,c,r,a = [pd.read_csv(ROOT/f'{n}.csv') for n in ['web_traffic','customer_churn','regional_market','checkout_ab_test']]
    c=c.drop_duplicates().copy(); c['Region']=c.Region.fillna('Unknown'); c['TotalChargesINR']=pd.to_numeric(c.TotalChargesINR,errors='coerce'); c['TotalChargesINR']=c.TotalChargesINR.fillna(c.TotalChargesINR.median())
    w['Date']=pd.to_datetime(w.Date); a['Timestamp']=pd.to_datetime(a.Timestamp)
    for d,cols in [(w,['StartedRegistration','Registered','Bounced']),(c,['Churn']),(a,['CheckoutStarted','Converted'])]:
        for col in cols: d[col+'_flag']=d[col].eq('Yes').astype(int)
    return w,c,r,a
w,c,r,a=load()
def pct(s): return f'{s.mean():.1%}' if len(s) else 'N/A'
def money(x): return f'₹{x:,.2f}' if pd.notna(x) else 'N/A'
def cards(items):
    for col,(label,value) in zip(st.columns(len(items)),items): col.metric(label,value)
def chart(fig): st.plotly_chart(fig,use_container_width=True)
def select(d,col):
    options=sorted(d[col].dropna().unique().tolist()); chosen=st.sidebar.multiselect(col,options,default=options); return d[d[col].isin(chosen)]
def dates(d,col):
    lo,hi=d[col].min().date(),d[col].max().date(); v=st.sidebar.date_input('Date range',(lo,hi),min_value=lo,max_value=hi)
    if len(v)!=2: st.info('Select both dates.'); st.stop()
    return d[d[col].dt.date.between(*v)]
def guard(d):
    if d.empty: st.warning('No records match the selected filters.'); st.stop()
def rate(d,group,flag):
    t=d.groupby(group,as_index=False)[flag].agg(['mean','count']).reset_index(); t['Rate (%)']=100*t['mean']; return px.bar(t,x=group,y='Rate (%)',hover_data=['count'])
st.title('Business intelligence dashboard')
st.caption('Analytics Lab • Synthetic demonstration data • INR')
page=st.sidebar.radio('Analytics view',['Executive overview','Acquisition & engagement','Customer retention','Regional opportunity','Checkout experiment'])
st.sidebar.caption('Filters apply to the selected view only. Undated datasets cannot be date-filtered.')
if page=='Executive overview':
    st.subheader('Business snapshot')
    st.caption('Independent datasets; metrics are not joined or added across sources.')
    orders=a[a.Converted_flag.eq(1)]; active=c[c.Churn_flag.eq(0)]
    cards([('Checkout revenue',money(orders.OrderValueINR.sum())),('Retained customers',len(active)),('Observed churn',pct(c.Churn_flag)),('Avg order ticket',money(orders.OrderValueINR.mean()))])
    cards([('Website sessions',len(w)),('Registration rate',pct(w.Registered_flag)),('Retained MRR',money(active.MonthlyChargesINR.sum())),('Checkout conversion',pct(a.Converted_flag))])
    x,y=st.columns(2)
    with x: chart(rate(w,'Source','Registered_flag').update_layout(title='Registration by source'))
    with y: chart(rate(c,'ContractType','Churn_flag').update_layout(title='Churn by contract'))
    st.info('Choose an analytics view in the sidebar to explore interactive date, region and category filters. Retained customers proxy active users; no activity timestamps are available.')
elif page=='Acquisition & engagement':
    d=dates(w,'Date'); d=select(d,'Region'); d=select(d,'Source'); d=select(d,'DeviceCategory'); guard(d)
    cards([('Sessions',len(d)),('Bounce rate',pct(d.Bounced_flag)),('Avg duration (sec)',f'{d.SessionDurationSec.mean():.1f}'),('Registration rate',pct(d.Registered_flag))])
    t=d.groupby('Date',as_index=False).agg(Sessions=('SessionID','count'),Registrations=('Registered_flag','sum'))
    chart(px.line(t,x='Date',y=['Sessions','Registrations'],title='Daily acquisition'))
    x,y=st.columns(2)
    with x: chart(go.Figure(go.Funnel(y=['Sessions','Started registration','Registered'],x=[len(d),d.StartedRegistration_flag.sum(),d.Registered_flag.sum()])).update_layout(title='Registration funnel'))
    with y: chart(rate(d,'Source','Registered_flag').update_layout(title='Conversion by source'))
    st.dataframe(d.groupby('LandingPage').agg(Sessions=('SessionID','count'),BounceRate=('Bounced_flag','mean'),RegistrationRate=('Registered_flag','mean')),use_container_width=True)
elif page=='Customer retention':
    d=select(c,'Region'); d=select(d,'SubscriptionType'); d=select(d,'ContractType'); guard(d); active=d[d.Churn_flag.eq(0)]
    cards([('Retained customers',len(active)),('Churn',pct(d.Churn_flag)),('Retained MRR',money(active.MonthlyChargesINR.sum())),('MRR loss proxy',money(d.loc[d.Churn_flag.eq(1),'MonthlyChargesINR'].sum()))])
    x,y=st.columns(2)
    with x: chart(rate(d,'ContractType','Churn_flag').update_layout(title='Churn by contract'))
    with y: chart(rate(d,'PaymentMethod','Churn_flag').update_layout(title='Churn by payment method'))
    chart(px.box(d,x='Churn',y='TenureMonths',color='Churn',title='Tenure distribution'))
    st.caption('Snapshot churn, not monthly churn. Unusually high monthly charges retained.')
elif page=='Regional opportunity':
    d=select(r,'State'); d=select(d,'PopulationSegment'); guard(d)
    t=d.groupby(['State','City'],as_index=False).agg(Demand=('MonthlySearchDemand','sum'),Competitors=('ExistingCompetitors','sum'),Latitude=('Latitude','mean'),Longitude=('Longitude','mean'))
    t['Demand per competitor']=t.Demand/t.Competitors.replace(0,float('nan')); t=t.sort_values('Demand per competitor',ascending=False)
    cards([('Cities',len(t)),('Search demand',f'{t.Demand.sum():,}'),('Reported competitors',f'{t.Competitors.sum():,}')])
    chart(px.scatter(t,x='Longitude',y='Latitude',size='Demand',color='Demand per competitor',hover_name='City',text='City',title='Geographic scatter (no external map tiles)').update_traces(textposition='top center').update_yaxes(scaleanchor='x',scaleratio=1))
    chart(px.bar(t,x='City',y='Demand per competitor',title='Expansion opportunity ranking')); st.dataframe(t,use_container_width=True)
    st.caption('Demand-to-competition ratio is a proxy, not actual revenue or population density.')
else:
    d=dates(a,'Timestamp'); d=select(d,'Variant'); d=select(d,'Device'); d=select(d,'TrafficSource'); guard(d); orders=d[d.Converted_flag.eq(1)]
    cards([('Visitors',len(d)),('Conversion',pct(d.Converted_flag)),('Revenue',money(orders.OrderValueINR.sum())),('Avg ticket',money(orders.OrderValueINR.mean()))])
    x,y=st.columns(2)
    with x: chart(rate(d,'Variant','Converted_flag').update_layout(title='Conversion by variant'))
    with y: chart(px.bar(orders.groupby('Variant',as_index=False).OrderValueINR.sum(),x='Variant',y='OrderValueINR',title='Revenue by variant'))
    chart(rate(d,'TrafficSource','Converted_flag').update_layout(title='Conversion by traffic source'))
    st.caption('Descriptive experiment results; no statistical significance claim.')
