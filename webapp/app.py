"""LapWorth AI | Elite edition | Sunny Kumar, Private."""
from pathlib import Path
from html import escape
import math

import altair as alt
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="LapWorth AI | Laptop intelligence", page_icon="\U0001f4bb", layout="wide")

st.markdown("""
<style>
:root { --accent:#63e6be; --muted:#9eafc4; --border:#25364b; }
.stApp { background:radial-gradient(ellipse at 80% 0%,#182745 0%,transparent 40%),#080e19; }
[data-testid="stHeader"] { background: rgba(10,17,29,.95); }
[data-testid="stSidebar"] { background:#101c2c; border-right:1px solid #25364b; }
[data-testid="stMainBlockContainer"] { max-width:1440px; padding-top:3.8rem; padding-bottom:2rem; }
.hero { background:linear-gradient(118deg,#142c44 0%,#111e32 60%,#123e46 100%); border:1px solid #35536a; border-radius:26px; padding:38px 34px; margin-bottom:22px; position:relative; overflow:hidden; box-shadow:0 20px 55px #02091055; }
.hero:after { content:''; position:absolute; width:330px; height:330px; right:-100px; top:-155px; border-radius:50%; border:1px solid #63e6be44; box-shadow:0 0 0 34px #63e6be0a,0 0 0 65px #63e6be09; pointer-events:none; }
.hero-copy { position:relative; z-index:1; max-width:70%; }
.hero-art { position:absolute; right:8%; top:20%; width:19%; color:#9cfce0; opacity:.9; filter:drop-shadow(0 0 20px #63e6be44); }
.hero-art svg { width:100%; height:auto; }
@media(max-width:800px) { .hero-copy {max-width:100%;} .hero-art {display:none;} .hero {padding:25px 20px;} }
.eyebrow { color:#63e6be; font-size:11px; font-weight:750; letter-spacing:2px; text-transform:uppercase; }
.hero h1 { color:#f7faff; font-size:clamp(29px,4vw,43px); line-height:1.15; margin:8px 0 12px; letter-spacing:-1.5px; }
.hero p { color:#b4c9dd; max-width:680px; margin:0; font-size:15px; line-height:1.65; }
.status { display:inline-block; margin-top:16px; color:#9ff2d5; background:#153d39; border:1px solid #2c625a; padding:5px 11px; border-radius:100px; font-size:11px; font-weight:650; }
.section-title { font-weight:750; color:#f0f5ff; letter-spacing:-.4px; font-size:20px; margin:8px 0 2px; }
.section-note { color:#9eafc4; font-size:13px; margin:0 0 14px; }
.metric-card { border:1px solid #314562; background:linear-gradient(145deg,#192a42,#111c2d); border-radius:18px; padding:21px 18px; min-height:155px; box-shadow:0 10px 25px #02071333; transition:border-color .2s,transform .2s; }
.metric-card:hover {border-color:#63e6be88;transform:translateY(-3px);}
.metric-index { color:#8eb5d2; display:inline-block; font-size:10px; font-weight:700; letter-spacing:1.2px; margin-bottom:7px; }
.metric-label { color:#a4b7ca; font-size:12px; text-transform:uppercase; font-weight:650; letter-spacing:.65px; }
.metric-value { color:#f8fbff; font-size:clamp(22px,2.4vw,32px); letter-spacing:-1px; font-weight:750; margin:8px 0 4px; overflow-wrap:anywhere; }
.metric-foot { color:#79d9c1; font-size:11px; }
.result-card { background:linear-gradient(135deg,#123a38,#162e47); border:1px solid #3b8177; border-radius:22px; padding:28px 22px; text-align:center; margin:16px 0; }
.result-number { font-size:clamp(30px,5vw,48px); color:#98f5d8; font-weight:800; line-height:1.3; letter-spacing:-1px; }
.brand { font-size:22px; font-weight:800; letter-spacing:-.5px; color:#f1f7ff; }
.brand b { color:#63e6be; }
.brand-sub { color:#9eafc4; font-size:12px; margin-bottom:18px; }
.brand-mark { width:44px;height:44px;border-radius:13px;display:inline-grid;place-items:center;background:linear-gradient(140deg,#7fffd1,#4f99e5);color:#092032;font-weight:900;font-size:19px;box-shadow:0 0 28px #63e6be2a;margin-bottom:12px; }
.insight {background:linear-gradient(90deg,#132638,#132b2b);border:1px solid #355454;border-left:4px solid #63e6be;border-radius:12px;padding:13px 18px;color:#c5e5e1;font-size:14px;margin:8px 0 24px;line-height:1.55;}
[data-testid="stSidebar"] [role="radiogroup"] label { padding:10px 8px; border-radius:8px; }
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background:#22374c; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:#1a3743; outline:1px solid #3d776e; }
.stButton > button[kind="primary"], [data-testid="stFormSubmitButton"] button[kind="primary"] {background:linear-gradient(100deg,#63e6be,#74b8fb);color:#092032;border:0;}
div[data-testid="stVerticalBlockBorderWrapper"] { border-color:#293950; border-radius:16px; }
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button { border-radius:10px; font-weight:650; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

def money(n):
    return "\u20b9" + f"{n:,.0f}" if pd.notna(n) else "\u2014"

def card(col, label, value, note):
    col.markdown(f'<div class="metric-card"><div class="metric-index">&bull; DATA INSIGHT</div><div class="metric-label">{escape(str(label))}</div><div class="metric-value">{escape(str(value))}</div><div class="metric-foot">{escape(str(note))}</div></div>', unsafe_allow_html=True)

def section(title, note):
    st.markdown(f'<div class="section-title">{escape(title)}</div><div class="section-note">{escape(note)}</div>', unsafe_allow_html=True)

def hero(kicker, title, description, badge):
    graphic='''<svg viewBox="0 0 230 155" fill="none" xmlns="http://www.w3.org/2000/svg"><rect x="36" y="11" width="158" height="112" rx="11" fill="#10263f" stroke="currentColor" stroke-width="2.5"/><rect x="46" y="22" width="138" height="89" rx="5" fill="#102f40"/><path d="M67 93V78m23 15V63m23 30V71m23 22V48m23 45V34" stroke="currentColor" stroke-width="10" stroke-linecap="round" opacity=".75"/><path d="m60 66 28-15 25 6 23-16 26-15" stroke="#a8ceff" stroke-width="2.5" stroke-linejoin="round"/><path d="M36 123 7 140h216l-29-17H36Z" fill="#203f59" stroke="currentColor" stroke-width="2"/><path d="M94 130h42" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>'''
    st.markdown(f'<div class="hero"><div class="hero-copy"><div class="eyebrow">{escape(kicker)}</div><h1>{escape(title)}</h1><p>{escape(description)}</p><div class="status">{escape(badge)}</div></div><div class="hero-art" aria-hidden="true">{graphic}</div></div>', unsafe_allow_html=True)

@st.cache_data
def get_data():
    return pd.read_csv(ROOT / 'data/cleaned_dataset.csv')

@st.cache_data
def get_metrics():
    return pd.read_csv(ROOT / 'report/model_metrics.csv')

@st.cache_resource
def get_model():
    return joblib.load(ROOT / 'models/best_model.joblib')

def theme(chart):
    return chart.configure_view(strokeWidth=0).configure_axis(labelColor='#aebed2', titleColor='#d0dbeb', gridColor='#26384a', domainColor='#354960', tickColor='#354960', labelFontSize=11, titleFontSize=12).configure_legend(labelColor='#aebed2', titleColor='#e5edf8').configure_title(color='#edf5ff').properties(background='transparent')

required = [ROOT/'data/cleaned_dataset.csv', ROOT/'models/best_model.joblib', ROOT/'report/model_metrics.csv']
if not all(p.exists() for p in required):
    st.error('Project assets are missing. Run train.py from the project folder first.')
    st.stop()

df = get_data()
metrics = get_metrics()
best = metrics.sort_values('CV_RMSE').iloc[0]

with st.sidebar:
    st.markdown('<div class="brand-mark">LW</div><div class="brand">LapWorth <b>AI</b></div><div class="brand-sub">MARKET INTELLIGENCE / ELITE</div>', unsafe_allow_html=True)
    st.caption('WORKSPACE')
    page = st.radio('Navigation', ['Market overview', 'Smart price estimator', 'Laptop comparison', 'Model lab', 'Project information'], label_visibility='collapsed')
    st.divider()
    st.caption('CURRENCY SETTINGS')
    rate = st.number_input('INR per EUR', min_value=1.0, max_value=1000.0, value=100.0, step=1.0, help='Illustrative editable conversion, not a live exchange rate.')
    st.caption('Prices shown in INR using the editable conversion above. Original historical dataset prices are EUR.')
    st.divider()
    st.markdown('**Sunny Kumar**  \nStudent ID: Private  \nBCA AIML | Topic 47')

if page == 'Market overview':
    hero('MARKET INTELLIGENCE / 01', 'Understand the laptop market.', 'Explore hardware specifications, historical pricing patterns and brand-level insights with an interactive analytics dashboard.', 'DATASET READY | HISTORICAL ANALYSIS')
    with st.container(border=True):
        section('Market filters', 'Refine the dataset to explore the laptop segment you care about.')
        f1, f2, f3 = st.columns([1.15,1.15,1])
        brands = f1.multiselect('Brand', sorted(df.Company.dropna().unique()), placeholder='All brands')
        types = f2.multiselect('Laptop category', sorted(df.TypeName.dropna().unique()), placeholder='All categories')
        rams = f3.multiselect('RAM (GB)', sorted(df.RAM.dropna().unique()), placeholder='All capacities')
    view = df.copy()
    if brands: view = view[view.Company.isin(brands)]
    if types: view = view[view.TypeName.isin(types)]
    if rams: view = view[view.RAM.isin(rams)]
    if view.empty:
        st.warning('No laptops match the selected filters. Try a wider selection.')
        st.stop()
    view['Price_INR'] = view.Price_euros * rate
    a,b,c,d = st.columns(4)
    card(a,'Laptop records',f'{len(view):,}','Matching configurations')
    card(b,'Average price',money(view.Price_INR.mean()),'Mean historical value')
    card(c,'Median price',money(view.Price_INR.median()),'Typical configuration')
    card(d,'Brands',view.Company.nunique(),'Distinct manufacturers')
    premium=view.groupby('Company').Price_INR.mean().idxmax()
    common=view.RAM.mode().iloc[0] if not view.RAM.mode().empty else 0
    st.markdown(f'<div class="insight"><b>Market insight:</b> {escape(str(premium))} has the highest average listed price in this selection. The most common RAM capacity is {common:g} GB.</div>',unsafe_allow_html=True)
    left,right = st.columns([1,1])
    with left:
        with st.container(border=True):
            section('Brand price intelligence','Average listed price by manufacturer, in INR.')
            brand = view.groupby('Company',as_index=False).Price_INR.mean().nlargest(12,'Price_INR')
            chart=alt.Chart(brand).mark_bar(color='#63e6be',cornerRadiusEnd=5).encode(x=alt.X('Price_INR:Q',title='Average price (INR)',axis=alt.Axis(format=',.0f')),y=alt.Y('Company:N',sort='-x',title=None),tooltip=['Company:N',alt.Tooltip('Price_INR:Q',title='Average INR',format=',.0f')]).properties(height=310)
            st.altair_chart(theme(chart),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Price distribution','How laptop values are spread across the filtered sample.')
            chart=alt.Chart(view).mark_bar(color='#729cfa',cornerRadiusTopLeft=3,cornerRadiusTopRight=3).encode(x=alt.X('Price_INR:Q',bin=alt.Bin(maxbins=25),title='Price range (INR)',axis=alt.Axis(format='~s')),y=alt.Y('count()',title='Laptop count'),tooltip=['count()']).properties(height=310)
            st.altair_chart(theme(chart),use_container_width=True)
    left,right = st.columns([1.3,1])
    with left:
        with st.container(border=True):
            section('Hardware vs. price','RAM capacity compared with listed price, grouped by laptop type.')
            chart=alt.Chart(view).mark_circle(size=48,opacity=.58).encode(x=alt.X('RAM:Q',title='RAM (GB)'),y=alt.Y('Price_INR:Q',title='Price (INR)',axis=alt.Axis(format='~s')),color=alt.Color('TypeName:N',title='Category',scale=alt.Scale(scheme='tableau10')),tooltip=['Company','TypeName','RAM',alt.Tooltip('Price_INR:Q',format=',.0f')]).properties(height=290)
            st.altair_chart(theme(chart),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Category breakdown','Number of laptops in each product category.')
            counts=view.groupby('TypeName').size().reset_index(name='Count')
            chart=alt.Chart(counts).mark_bar(color='#a78bfa',cornerRadiusEnd=5).encode(x=alt.X('Count:Q',title='Laptops'),y=alt.Y('TypeName:N',sort='-x',title=None),tooltip=['TypeName','Count']).properties(height=290)
            st.altair_chart(theme(chart),use_container_width=True)
    section('Explore the data','Browse actual cleaned records or download your filtered selection.')
    display=view.drop(columns=['Price_euros']).rename(columns={'Company':'Brand','TypeName':'Category','OpSys':'Operating system','Price_INR':'Price (INR)'})
    st.dataframe(display,hide_index=True,use_container_width=True,column_config={'Price (INR)':st.column_config.NumberColumn(format='%.0f')})
    st.download_button('Download filtered CSV',display.to_csv(index=False).encode('utf-8'),file_name='lapworth_filtered.csv',mime='text/csv')

elif page == 'Smart price estimator':
    hero('PREDICTIVE INTELLIGENCE / 02','What is your laptop worth?','Build a laptop configuration and estimate its historical listed market value with the trained regression model.','MODEL: '+str(best.Model).upper())
    left,right=st.columns([1.7,1])
    with left:
        with st.container(border=True):
            section('Configure your laptop','Choose the hardware and system specifications below.')
            with st.form('estimate'):
                a,b=st.columns(2)
                def select(col,label,where,preferred=None):
                    options=sorted(df[col].dropna().unique().tolist())
                    return where.selectbox(label,options,index=options.index(preferred) if preferred in options else 0)
                values={}
                values['Company']=select('Company','Manufacturer',a,'HP')
                values['TypeName']=select('TypeName','Laptop category',b,'Notebook')
                values['CPU']=select('CPU','Processor',a,'Intel Core i5')
                values['GPU']=select('GPU','Graphics',b,'Intel HD')
                values['OpSys']=select('OpSys','Operating system',a,'Windows 10')
                values['RAM']=b.number_input('Memory (GB)',1,128,8,step=1)
                values['SSD']=a.number_input('SSD storage (GB)',0,8192,256,step=128)
                values['HDD']=b.number_input('HDD storage (GB)',0,8192,0,step=128)
                values['Weight']=a.number_input('Weight (kg)',0.5,8.0,1.5,step=.1)
                values['Inches']=b.number_input('Display size (inches)',10.0,22.0,15.6,step=.1)
                w=a.number_input('Screen width (px)',800,7680,1920,step=1)
                h=b.number_input('Screen height (px)',600,4320,1080,step=1)
                values['PPI']=math.hypot(w,h)/values['Inches']
                values['Touchscreen']=int(a.checkbox('Touchscreen display'))
                if st.form_submit_button('Generate AI price estimate',type='primary',use_container_width=True):
                    prediction=float(get_model().predict(pd.DataFrame([values]))[0])
                    st.session_state['lapworth_prediction']={'eur':prediction,'specs':values.copy()}
    with right:
        with st.container(border=True):
            section('Your valuation','Estimated historical price, converted to INR.')
            result=st.session_state.get('lapworth_prediction')
            if result and result['eur']>0:
                result_money=money(result['eur']*rate)
                st.markdown(f'<div class="result-card"><div class="eyebrow">ESTIMATED VALUE</div><div class="result-number">{escape(result_money)}</div><div class="section-note">{escape(result["specs"]["Company"])} | {escape(result["specs"]["CPU"])}</div></div>',unsafe_allow_html=True)
                st.caption(f'Original model output: EUR {result["eur"]:,.2f}.')
                st.write('**Selected configuration**')
                st.write(f'{result["specs"]["RAM"]} GB RAM | {result["specs"]["SSD"]} GB SSD | {result["specs"]["Inches"]} inch display')
            elif result:
                st.warning('Estimate is outside the valid price range. Try a more common configuration.')
            else:
                st.info('Select your specifications and generate an estimate to see your result here.')
            st.divider()
            st.caption('MODEL QUALITY')
            st.metric('Held-out R-squared',f'{best.R2:.3f}')
            st.caption('The test R-squared describes explained price variance, not individual prediction accuracy.')
            st.warning('Educational estimate from historical listings. Not a live retail price or guaranteed valuation.')

elif page == 'Laptop comparison':
    hero('PRODUCT COMPARISON / 03','Compare configurations side by side.','Pick two real laptop records from the cleaned dataset to compare specifications and historical prices.','DATA-DRIVEN COMPARISON')
    rows=df.reset_index(drop=True)
    def record_label(i):
        item=rows.iloc[i]
        return f'{item.Company} | {item.CPU} | {item.RAM:g} GB | {money(item.Price_euros*rate)} | #{i+1}'
    a,b=st.columns(2)
    first=a.selectbox('Laptop A',range(len(rows)),format_func=record_label,index=0)
    second=b.selectbox('Laptop B',range(len(rows)),format_func=record_label,index=min(1,len(rows)-1))
    x,y=rows.iloc[first],rows.iloc[second]
    a,b,c=st.columns(3)
    card(a,'Laptop A',money(x.Price_euros*rate),str(x.Company))
    card(b,'Laptop B',money(y.Price_euros*rate),str(y.Company))
    card(c,'Price difference',money(abs(x.Price_euros-y.Price_euros)*rate),'Absolute historical difference')
    fields={'Company':'Brand','TypeName':'Category','CPU':'Processor','GPU':'Graphics','RAM':'RAM (GB)','SSD':'SSD (GB)','HDD':'HDD (GB)','Weight':'Weight (kg)','Inches':'Screen size (inches)','PPI':'Pixel density','OpSys':'Operating system'}
    comparison=pd.DataFrame({'Specification':list(fields.values()),'Laptop A':[str(x[k]) for k in fields],'Laptop B':[str(y[k]) for k in fields]})
    section('Specification comparison','Actual recorded specifications; the prices are not live retail quotes.')
    st.dataframe(comparison,hide_index=True,use_container_width=True)

elif page == 'Model lab':
    hero('MACHINE LEARNING / 03','Behind the predictions.','Compare regression algorithms on a held-out test set and inspect the measured performance of the selected model.','TRAINING PIPELINE COMPLETE')
    a,b,c,d=st.columns(4)
    card(a,'Selected model',best.Model,'Lowest training CV RMSE')
    card(b,'R-squared',f'{best.R2:.4f}','Held-out test performance')
    card(c,'Test RMSE',money(best.RMSE*rate),'Converted error magnitude')
    card(d,'Test MAE',money(best.MAE*rate),'Converted mean absolute error')
    left,right=st.columns(2)
    with left:
        with st.container(border=True):
            section('Explained variance','Higher R-squared values indicate stronger fit on the test data.')
            ch=alt.Chart(metrics).mark_bar(color='#63e6be',cornerRadiusEnd=5).encode(x=alt.X('R2:Q',title='R-squared'),y=alt.Y('Model:N',sort='-x',title=None),tooltip=['Model',alt.Tooltip('R2:Q',format='.4f')]).properties(height=210)
            st.altair_chart(theme(ch),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Prediction error','Lower test RMSE is better; comparison shown in original EUR.')
            ch=alt.Chart(metrics).mark_bar(color='#729cfa',cornerRadiusEnd=5).encode(x=alt.X('RMSE:Q',title='RMSE (EUR)'),y=alt.Y('Model:N',sort='x',title=None),tooltip=['Model',alt.Tooltip('RMSE:Q',format='.2f')]).properties(height=210)
            st.altair_chart(theme(ch),use_container_width=True)
    section('Benchmark results','Models are selected using five-fold training cross-validation; test metrics remain held out.')
    st.dataframe(metrics.round(4),hide_index=True,use_container_width=True)

else:
    hero('ACADEMIC PROJECT / 04','About LapWorth AI.','Laptop Hardware Specifications & Market Price Analyzer | Machine Learning and Pattern Recognition','BCA AIML | SEMESTER 3')
    a,b=st.columns(2)
    with a:
        with st.container(border=True):
            section('Project profile','Developed as an end-to-end academic data science project.')
            st.markdown('**Student:** Sunny Kumar  \n**Student ID:** Private  \n**Topic:** 47  \n**Domain:** Consumer Technology  \n**Task:** Regression')
            st.markdown('[Original Kaggle dataset](https://www.kaggle.com/datasets/muhammetvarl/laptop-price)')
    with b:
        with st.container(border=True):
            section('Technical workflow','Reproducible pipeline from dataset to application.')
            st.markdown('1. Acquire and audit data  \n2. Clean and engineer features  \n3. Explore and visualize patterns  \n4. Train and compare three models  \n5. Deploy interactive predictions on localhost')
    report=ROOT/'report/Project_Report.pdf'
    if report.exists():
        st.download_button('Download project report',report.read_bytes(),file_name='LapWorth_AI_Report.pdf',mime='application/pdf')

st.divider()
st.caption('LAPWORTH AI  |  SUNNY KUMAR  |  STUDENT ID Private  |  ACADEMIC PROJECT 47')

