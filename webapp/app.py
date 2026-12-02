"""LapWorth AI | Elite edition | Sunny Kumar, Private."""
from pathlib import Path
from html import escape
import math

import altair as alt
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="LapWorth AI Pro - Laptop Price Predictor | Sunny Kumar", page_icon="\U0001f4bb", layout="wide")

st.markdown("""
<style>
:root { --accent:#B9A5FF; --muted:#9eafc4; --border:#25364b; }
.stApp { background:radial-gradient(ellipse at 80% 0%,#2B204A 0%,transparent 40%),#110D20; }
[data-testid="stHeader"] { background: rgba(10,17,29,.95); }
[data-testid="stSidebar"] { background:#1C1531; border-right:1px solid #25364b; }
[data-testid="stMainBlockContainer"] { max-width:1440px; padding-top:3.8rem; padding-bottom:2rem; }
.hero { background:linear-gradient(118deg,#352454 0%,#211936 60%,#3B2862 100%); border:1px solid #35536a; border-radius:26px; padding:38px 34px; margin-bottom:22px; position:relative; overflow:hidden; box-shadow:0 20px 55px #02091055; }
.hero:after { content:''; position:absolute; width:330px; height:330px; right:-100px; top:-155px; border-radius:50%; border:1px solid #B9A5FF44; box-shadow:0 0 0 34px #B9A5FF0a,0 0 0 65px #B9A5FF09; pointer-events:none; }
.hero-copy { position:relative; z-index:1; max-width:70%; }
.hero-art { position:absolute; right:8%; top:20%; width:19%; color:#9cfce0; opacity:.9; filter:drop-shadow(0 0 20px #B9A5FF44); }
.hero-art svg { width:100%; height:auto; }
@media(max-width:800px) { .hero-copy {max-width:100%;} .hero-art {display:none;} .hero {padding:25px 20px;} }
.eyebrow { color:#B9A5FF; font-size:11px; font-weight:750; letter-spacing:2px; text-transform:uppercase; }
.hero h1 { color:#f7faff; font-size:clamp(29px,4vw,43px); line-height:1.15; margin:8px 0 12px; letter-spacing:-1.5px; }
.hero p { color:#b4c9dd; max-width:680px; margin:0; font-size:15px; line-height:1.65; }
.status { display:inline-block; margin-top:16px; color:#9ff2d5; background:#153d39; border:1px solid #2c625a; padding:5px 11px; border-radius:100px; font-size:11px; font-weight:650; }
.section-title { font-weight:750; color:#F7F3FF; letter-spacing:-.4px; font-size:20px; margin:8px 0 2px; }
.section-note { color:#9eafc4; font-size:13px; margin:0 0 14px; }
.metric-card { border:1px solid #314562; background:linear-gradient(145deg,#30234E,#20182F); border-radius:18px; padding:21px 18px; min-height:155px; box-shadow:0 10px 25px #02071333; transition:border-color .2s,transform .2s; }
.metric-card:hover {border-color:#B9A5FF88;transform:translateY(-3px);}
.metric-index { color:#8eb5d2; display:inline-block; font-size:10px; font-weight:700; letter-spacing:1.2px; margin-bottom:7px; }
.metric-label { color:#a4b7ca; font-size:12px; text-transform:uppercase; font-weight:650; letter-spacing:.65px; }
.metric-value { color:#f8fbff; font-size:clamp(22px,2.4vw,32px); letter-spacing:-1px; font-weight:750; margin:8px 0 4px; overflow-wrap:anywhere; }
.metric-foot { color:#D1BCFF; font-size:11px; }
.result-card { background:linear-gradient(135deg,#123a38,#162e47); border:1px solid #3b8177; border-radius:22px; padding:28px 22px; text-align:center; margin:16px 0; }
.result-number { font-size:clamp(30px,5vw,48px); color:#98f5d8; font-weight:800; line-height:1.3; letter-spacing:-1px; }
.brand { font-size:22px; font-weight:800; letter-spacing:-.5px; color:#f1f7ff; }
.brand b { color:#B9A5FF; }
.brand-sub { color:#9eafc4; font-size:12px; margin-bottom:18px; }
.brand-mark { width:44px;height:44px;border-radius:13px;display:inline-grid;place-items:center;background:linear-gradient(140deg,#7fffd1,#4f99e5);color:#092032;font-weight:900;font-size:19px;box-shadow:0 0 28px #B9A5FF2a;margin-bottom:12px; }
.insight {background:linear-gradient(90deg,#132638,#132b2b);border:1px solid #355454;border-left:4px solid #B9A5FF;border-radius:12px;padding:13px 18px;color:#c5e5e1;font-size:14px;margin:8px 0 24px;line-height:1.55;}
[data-testid="stSidebar"] [role="radiogroup"] label { padding:10px 8px; border-radius:8px; }
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background:#22374c; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:#1a3743; outline:1px solid #3d776e; }
.stButton > button[kind="primary"], [data-testid="stFormSubmitButton"] button[kind="primary"] {background:linear-gradient(100deg,#B9A5FF,#74b8fb);color:#092032;border:0;}
div[data-testid="stVerticalBlockBorderWrapper"] { border-color:#293950; border-radius:16px; }
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button { border-radius:10px; font-weight:650; }
footer { visibility:hidden; }

/* COMPACT PRO DESIGN */
[data-testid="stMainBlockContainer"] {
    padding-top: 3rem;
    padding-bottom: 1rem;
    max-width: 1550px;
}
.hero {
    padding: 19px 24px;
    margin-bottom: 10px;
    border-radius: 18px;
}
.hero h1 {
    font-size: 32px;
    margin: 5px 0 8px;
}
.hero p {
    font-size: 13px;
}
.hero-art {
    width: 13%;
    top: 12%;
}
.status {
    margin-top: 9px;
}
.metric-card {
    min-height: 105px;
    padding: 13px;
    border-radius: 13px;
}
.metric-value {
    font-size: 25px;
}
.metric-index {
    margin-bottom: 3px;
}
.section-title {
    font-size: 18px;
}
.section-note {
    font-size: 12px;
    margin-bottom: 7px;
}
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 5px 10px;
}
[data-testid="stVerticalBlock"] {
    gap: 0.65rem;
}
@media(max-width:800px) {
    .hero h1 { font-size: 24px; }
    .hero-art { display: none; }
    .metric-card { min-height: 90px; }
}

/* PLAYFUL PRO UI */
.hero {
    border-radius: 26px;
    padding: 24px 28px;
}
.hero-art {
    width: 17%;
    animation: mascotFloat 4s ease-in-out infinite;
}
@keyframes mascotFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-9px); }
}
.metric-card {
    border-radius: 21px;
    border-top: 3px solid #B9A5FF;
    transition: transform .2s ease, box-shadow .2s ease;
}
.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px #B9A5FF30;
}
.brand-mark {
    border-radius: 18px;
    transform: rotate(-5deg);
}
.stButton > button {
    border-radius: 18px;
    min-height: 42px;
    transition: transform .2s;
}
.stButton > button:hover {
    transform: scale(1.02);
}
[data-testid="stSidebar"] [role="radiogroup"] label {
    border-radius: 12px;
    margin-bottom: 3px;
}
.status {
    border-radius: 25px;
}
@media(prefers-reduced-motion:reduce) {
    .hero-art { animation:none; }
}
@media(max-width:800px) {
    .hero-art { display:none; }
}
</style>
""", unsafe_allow_html=True)


# LAPWORTH_DAY_MODE
day_mode = st.sidebar.toggle(
    "Day Mode",
    value=False,
    key="lapworth_day_mode"
)

if day_mode:
    st.markdown("""
    <style>
    .stApp {
        background: #F7F3FF;
        color: #35244F;
    }
    [data-testid="stHeader"],
    [data-testid="stSidebar"] {
        background: #EEE5FC;
    }
    .hero {
        background: linear-gradient(120deg,#E9D9FF,#DBEAFF);
        border: 1px solid #B7D2ED;
    }
    .hero h1, .brand, .section-title {
        color: #35244F;
    }
    .hero p, .section-note, .brand-sub {
        color: #736488;
    }
    .eyebrow, .brand b {
        color: #7550BA;
    }
    .metric-card {
        background: #FFFFFF;
        border-color: #CBD5E1;
        box-shadow: 0 8px 20px #D9E4F5;
    }
    .metric-value {
        color: #35244F;
    }
    .metric-label, .metric-index {
        color: #526780;
    }
    .metric-foot {
        color: #7550BA;
    }
    [data-testid="stWidgetLabel"] p,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stCaptionContainer"] {
        color: #35244F;
    }
    [data-testid="stSidebar"] [role="radiogroup"] label {
        color: #35244F;
    }
    .insight {
        background: #DDF5EF;
        color: #135F57;
    }
    </style>
    """, unsafe_allow_html=True)

def money(n):
    return "\u20b9" + f"{n:,.0f}" if pd.notna(n) else "\u2014"

def card(col, label, value, note):
    col.markdown(f'<div class="metric-card"><div class="metric-index">&bull; DATA INSIGHT</div><div class="metric-label">{escape(str(label))}</div><div class="metric-value">{escape(str(value))}</div><div class="metric-foot">{escape(str(note))}</div></div>', unsafe_allow_html=True)

def section(title, note):
    st.markdown(f'<div class="section-title">{escape(title)}</div><div class="section-note">{escape(note)}</div>', unsafe_allow_html=True)

def hero(kicker, title, description, badge):
    graphic='\n    <svg viewBox="0 0 240 180" xmlns="http://www.w3.org/2000/svg">\n      <rect x="30" y="20" width="180" height="125" rx="20" fill="#C6A8FF" stroke="#35244F" stroke-width="4"/>\n      <rect x="42" y="32" width="156" height="100" rx="13" fill="#F3EBFF"/>\n      <circle cx="90" cy="72" r="12" fill="#35244F"/>\n      <circle cx="150" cy="72" r="12" fill="#35244F"/>\n      <circle cx="93" cy="68" r="4" fill="white"/>\n      <circle cx="153" cy="68" r="4" fill="white"/>\n      <path d="M103 96 Q120 115 137 96" fill="none" stroke="#35244F" stroke-width="5" stroke-linecap="round"/>\n      <ellipse cx="72" cy="94" rx="14" ry="7" fill="#FFB4B4"/>\n      <ellipse cx="168" cy="94" rx="14" ry="7" fill="#FFB4B4"/>\n      <path d="M30 145 L8 163 H232 L210 145 Z" fill="#9DABFF" stroke="#35244F" stroke-width="3"/>\n      <path d="M106 152 H134" stroke="white" stroke-width="5" stroke-linecap="round"/>\n      <circle cx="222" cy="16" r="7" fill="#FACC15"/>\n    </svg>\n    '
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
    st.markdown('<div class="brand-mark">LW</div><div class="brand">LapWorth <b>AI</b></div><div class="brand-sub">MARKET INTELLIGENCE / PRO</div>', unsafe_allow_html=True)
    st.caption('WORKSPACE')
    page = st.radio('Navigation', ['Market overview', 'Smart price estimator', 'AI Recommendations', 'Value for Money', 'Laptop comparison', 'Explainable AI', 'AI Assistant', 'Model lab', 'Project information'], label_visibility='collapsed')
    st.divider()
    st.caption('CURRENCY SETTINGS')
    rate = st.number_input('INR per EUR', min_value=1.0, max_value=1000.0, value=100.0, step=1.0, help='Illustrative editable conversion, not a live exchange rate.')
    st.caption('Prices shown in INR using the editable conversion above. Original historical dataset prices are EUR.')
    st.divider()
    st.markdown('**Sunny Kumar**  \nStudent ID: Private  \nBCA AIML | Topic 47')

if page == 'Market overview':
    # SEO_DESCRIPTION
    st.header('LapWorth AI Pro - Laptop Price Predictor')
    st.text('Laptop price prediction and recommendations by Sunny Kumar.')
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
            chart=alt.Chart(brand).mark_bar(color='#B9A5FF',cornerRadiusEnd=5).encode(x=alt.X('Price_INR:Q',title='Average price (INR)',axis=alt.Axis(format=',.0f')),y=alt.Y('Company:N',sort='-x',title=None),tooltip=['Company:N',alt.Tooltip('Price_INR:Q',title='Average INR',format=',.0f')]).properties(height=230)
            st.altair_chart(theme(chart),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Price distribution','How laptop values are spread across the filtered sample.')
            chart=alt.Chart(view).mark_bar(color='#8EAAFF',cornerRadiusTopLeft=3,cornerRadiusTopRight=3).encode(x=alt.X('Price_INR:Q',bin=alt.Bin(maxbins=25),title='Price range (INR)',axis=alt.Axis(format='~s')),y=alt.Y('count()',title='Laptop count'),tooltip=['count()']).properties(height=230)
            st.altair_chart(theme(chart),use_container_width=True)
    left,right = st.columns([1.3,1])
    with left:
        with st.container(border=True):
            section('Hardware vs. price','RAM capacity compared with listed price, grouped by laptop type.')
            chart=alt.Chart(view).mark_circle(size=48,opacity=.58).encode(x=alt.X('RAM:Q',title='RAM (GB)'),y=alt.Y('Price_INR:Q',title='Price (INR)',axis=alt.Axis(format='~s')),color=alt.Color('TypeName:N',title='Category',scale=alt.Scale(scheme='tableau10')),tooltip=['Company','TypeName','RAM',alt.Tooltip('Price_INR:Q',format=',.0f')]).properties(height=220)
            st.altair_chart(theme(chart),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Category breakdown','Number of laptops in each product category.')
            counts=view.groupby('TypeName').size().reset_index(name='Count')
            chart=alt.Chart(counts).mark_bar(color='#C7A7FF',cornerRadiusEnd=5).encode(x=alt.X('Count:Q',title='Laptops'),y=alt.Y('TypeName:N',sort='-x',title=None),tooltip=['TypeName','Count']).properties(height=220)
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


elif page == 'AI Recommendations':
    hero('SMART RECOMMENDATIONS', 'Find your ideal laptop.',
         'Discover laptop configurations according to your budget and requirements.',
         'SMART MATCHING')

    budget = st.number_input('Your budget (INR)', 10000, 1000000, 60000, step=5000)

    usage = st.selectbox('Primary usage', [
        'Student', 'Office', 'Coding',
        'Gaming', 'AI/ML'
    ])

    if st.button('Find recommended laptops', type='primary'):
        recommendations = df.copy()
        recommendations['Price_INR'] = recommendations.Price_euros * rate
        recommendations = recommendations[recommendations.Price_INR <= budget].copy()

        weights = {
            'Student': (40, 40, 20),
            'Office': (35, 45, 20),
            'Coding': (50, 35, 15),
            'Gaming': (30, 15, 55),
            'AI/ML': (45, 15, 40)
        }

        ram_w, ssd_w, gpu_w = weights[usage]

        ram = recommendations.RAM.clip(upper=32).fillna(0) / 32
        ssd = recommendations.SSD.clip(upper=1024).fillna(0) / 1024
        gpu = recommendations.GPU.fillna('').str.contains('Nvidia|Radeon', case=False).astype(int)

        recommendations['Match Score'] = (
            ram * ram_w + ssd * ssd_w + gpu * gpu_w
        ).round(1)

        recommendations = recommendations.sort_values(
            ['Match Score', 'Price_INR'], ascending=[False, True]
        ).head(10)

        if recommendations.empty:
            st.warning('No laptops found within this budget.')
        else:
            st.success('Recommended laptop configurations')
            st.dataframe(recommendations[
                ['Company', 'CPU', 'GPU', 'RAM', 'SSD', 'Price_INR', 'Match Score']
            ], hide_index=True, use_container_width=True)


        if not recommendations.empty:
            from io import BytesIO
            import matplotlib.pyplot as plt

            buffer = BytesIO()
            fig = plt.figure(figsize=(8.27, 11.69))

            fig.text(0.08, 0.94, 'LAPWORTH AI | REPORT', fontsize=22, weight='bold')
            fig.text(0.08, 0.89, f'Budget: Rs. {budget:,.0f} | Usage: {usage}', fontsize=13)

            y = 0.82

            for i, (_, row) in enumerate(recommendations.head(5).iterrows(), 1):
                fig.text(0.08, y, f'{i}. {row.Company} - {row.CPU}', fontsize=14, weight='bold')
                fig.text(0.08, y-0.03, f'RAM: {row.RAM} GB | SSD: {row.SSD} GB', fontsize=11)
                fig.text(0.08, y-0.055, f'GPU: {row.GPU}', fontsize=11)
                fig.text(0.08, y-0.08, f'Price: Rs. {row.Price_INR:,.0f} | Match Score: {row["Match Score"]}', fontsize=11)
                y -= 0.14

            fig.text(0.08, 0.07, 'Historical dataset prices, not live retail offers.', fontsize=10)
            fig.text(0.08, 0.04, 'Developed by Sunny Kumar', fontsize=10)

            fig.savefig(buffer, format='pdf')
            plt.close(fig)

            st.download_button(
                'Download Personalized PDF Report',
                data=buffer.getvalue(),
                file_name='LapWorth_Recommendation.pdf',
                mime='application/pdf',
                on_click='ignore'
            )

        st.caption('Rule-based recommendations using historical laptop data, not current retail listings.')


elif page == 'Value for Money':
    hero('VALUE INTELLIGENCE', 'Find the smartest deals.',
         'Compare historical laptop prices with machine learning estimates.',
         'VALUE ANALYZER')

    results = df.copy()
    results['Estimated Price'] = get_model().predict(df)
    results['Listed Price (INR)'] = results.Price_euros * rate
    results['Estimated Price (INR)'] = results['Estimated Price'] * rate
    results['Value Score'] = (results['Estimated Price'] / results.Price_euros * 100).round(1)

    budget = st.number_input('Maximum budget (INR)', 10000, 1000000, 80000, step=5000)
    results = results[results['Listed Price (INR)'] <= budget]
    results = results.sort_values('Value Score', ascending=False).head(15)

    st.subheader('Top value laptops')
    st.dataframe(results[['Company', 'CPU', 'RAM', 'Listed Price (INR)', 'Estimated Price (INR)', 'Value Score']], hide_index=True)

    st.caption('A score above 100 means the listed price is below the model estimate. Historical reference only, not a verified current deal.')


elif page == 'Explainable AI':
    hero('EXPLAINABLE INTELLIGENCE', 'Understand the predicted price.',
         'Explore how individual hardware specifications influence the model estimate.',
         'MODEL EXPLAINABILITY')

    selected = st.selectbox(
        'Select laptop configuration',
        range(len(df)),
        format_func=lambda i: f'{df.iloc[i].Company} | {df.iloc[i].CPU} | {df.iloc[i].RAM} GB'
    )

    row = df.iloc[[selected]].copy()
    model = get_model()
    base = float(model.predict(row)[0]) * rate

    st.metric('Predicted Price (INR)', money(base))

    effects = []

    for feature in ['RAM', 'SSD', 'HDD', 'CPU', 'GPU', 'Weight', 'PPI']:
        modified = row.copy()

        if feature in ['CPU', 'GPU']:
            modified[feature] = df[feature].mode().iloc[0]
        else:
            modified[feature] = df[feature].median()

        prediction = float(model.predict(modified)[0]) * rate

        effects.append({
            'Feature': feature,
            'Price Impact (INR)': round(base - prediction, 2)
        })

    impact = pd.DataFrame(effects)

    st.subheader('Hardware impact analysis')
    st.bar_chart(impact.set_index('Feature'))
    st.dataframe(impact, hide_index=True)

    st.caption('What-if sensitivity analysis: each feature is compared with its typical dataset value. These effects are not causal or additive.')



elif page == 'AI Assistant':
    import re

    hero('SMART LAPWORTH AI', 'Find your perfect laptop.',
         'Get personalized recommendations based on budget and usage.',
         'INTELLIGENT ASSISTANT')

    if 'messages_pro' not in st.session_state:
        st.session_state.messages_pro = []
        st.session_state.chat_budget = None
        st.session_state.chat_usage = 'General'

    if st.button('Clear conversation'):
        st.session_state.messages_pro = []
        st.session_state.chat_budget = None
        st.session_state.chat_usage = 'General'
        st.rerun()

    for msg in st.session_state.messages_pro:
        with st.chat_message(msg['role']):
            st.markdown(msg['text'])

    question = st.chat_input('Example: Gaming laptop under 50000')

    if question:
        q = question.lower().replace(',', '')
        amounts = re.findall(r'(\d+(?:\.\d+)?)\s*(k|thousand|lakh)?', q)

        for number, unit in amounts:
            amount = float(number)
            if unit in ['k', 'thousand']:
                amount *= 1000
            elif unit == 'lakh':
                amount *= 100000

            if 10000 <= amount <= 1000000:
                st.session_state.chat_budget = amount
                break

        for keywords, usage in [
            (['gaming', 'game'], 'Gaming'),
            (['coding', 'programming', 'developer'], 'Coding'),
            (['student', 'study', 'college'], 'Student'),
            (['office', 'business'], 'Office'),
            (['ai/ml', 'machine learning', 'data science'], 'AI/ML')
        ]:
            if any(word in q for word in keywords):
                st.session_state.chat_usage = usage

        budget = st.session_state.chat_budget
        usage = st.session_state.chat_usage

        if budget:
            laptops = df.copy()
            laptops['INR'] = laptops.Price_euros * rate
            laptops = laptops[laptops.INR <= budget].copy()

            laptops['Score'] = (
                laptops.RAM.fillna(0).clip(upper=32) * 3
                + laptops.SSD.fillna(0).clip(upper=1024) / 30
            )

            if usage in ['Gaming', 'AI/ML']:
                laptops['Score'] += laptops.GPU.fillna('').str.contains(
                    'Nvidia', case=False
                ).astype(int) * 35

            top = laptops.sort_values('Score', ascending=False).head(3)

            if top.empty:
                answer = 'No matching laptop found. Try increasing your budget.'
            else:
                answer = f'**Recommended configurations for {usage} under Rs. {budget:,.0f}:**'

                for i, (_, row) in enumerate(top.iterrows(), 1):
                    answer += (
                        f'\n\n**{i}. {row.Company} - {row.CPU}**'
                        f'\n- RAM: {row.RAM} GB'
                        f'\n- SSD: {row.SSD} GB'
                        f'\n- GPU: {row.GPU}'
                        f'\n- Historical price: Rs. {row.INR:,.0f}'
                    )

                answer += '\n\nThese are historical dataset recommendations, not current shopping offers.'

        elif 'ram' in q:
            answer = '8 GB RAM is suitable for basic tasks. Consider 16 GB for coding, gaming and multitasking.'
        elif 'ssd' in q:
            answer = 'An SSD provides faster storage access than an HDD.'
        elif 'gpu' in q:
            answer = 'A GPU handles graphics processing and can accelerate supported machine learning workloads.'
        else:
            answer = 'Tell me your budget and purpose. For example: I need a coding laptop under 60000.'

        st.session_state.messages_pro.append({'role':'user','text':question})
        st.session_state.messages_pro.append({'role':'assistant','text':answer})
        st.rerun()

    st.caption('Dataset-powered recommendation assistant. No paid API required.')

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
            ch=alt.Chart(metrics).mark_bar(color='#B9A5FF',cornerRadiusEnd=5).encode(x=alt.X('R2:Q',title='R-squared'),y=alt.Y('Model:N',sort='-x',title=None),tooltip=['Model',alt.Tooltip('R2:Q',format='.4f')]).properties(height=210)
            st.altair_chart(theme(ch),use_container_width=True)
    with right:
        with st.container(border=True):
            section('Prediction error','Lower test RMSE is better; comparison shown in original EUR.')
            ch=alt.Chart(metrics).mark_bar(color='#8EAAFF',cornerRadiusEnd=5).encode(x=alt.X('RMSE:Q',title='RMSE (EUR)'),y=alt.Y('Model:N',sort='x',title=None),tooltip=['Model',alt.Tooltip('RMSE:Q',format='.2f')]).properties(height=210)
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

