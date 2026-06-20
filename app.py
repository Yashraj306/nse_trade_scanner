import streamlit as st # type: ignore
import pandas as pd
import plotly.graph_objects as go # type: ignore
import plotly.express as px # type: ignore
from datetime import datetime

st.set_page_config(
    page_title="NSE Market Intelligence Platform",
    page_icon="📈",
    layout="wide"
)

@st.cache_data
def load_data():
    stock_df = pd.read_csv(
        "data/processed/stock_indicators.csv"
    )

    final_df = pd.read_csv(
        "data/processed/final_trade_dashboard.csv"
    )

    trend_df = pd.read_csv(
        "data/processed/trendline_analysis.csv"
    )

    comment_df = pd.read_csv(
        "data/processed/trade_commentary.csv"
    )

    sector_df = pd.read_csv(
        "data/processed/sector_strength.csv"
    )

    stock_df["Date"] = pd.to_datetime(
        stock_df["Date"]
    )

    return (
        stock_df,
        final_df,
        trend_df,
        comment_df,
        sector_df
    )

(
    stock_df,
    final_df,
    trend_df,
    comment_df,
    sector_df
) = load_data()

st.sidebar.title(
    "📈 NSE Market Intelligence"
)

selected_stock = st.sidebar.selectbox(
    "Select Stock",
    sorted(
        stock_df["Ticker"].unique()
    )
)

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 ,tab9= st.tabs([
    "🏠 Overview",
    "📈 Chart",
    "📊 Comparison",
    "🎯 Signals",
    "⚡ Options",
    "🚀 Breakouts",
    "🧠 Commentary",
    "📒 Journal",
     "📉 Backtest"
])
st.divider()

st.subheader(
    "📥 Export Reports"
)

col1, col2, col3 = st.columns(3)

# ======================================
# SIGNALS
# ======================================

with col1:

    st.download_button(

        label="📊 Download Signals",

        data=final_df.to_csv(
            index=False
        ),

        file_name="trade_signals.csv",

        mime="text/csv"

    )

# ======================================
# WATCHLIST
# ======================================

with col2:

    try:

        watchlist = pd.read_csv(
            "data/processed/watchlist.csv"
        )

        st.download_button(

            label="⭐ Download Watchlist",

            data=watchlist.to_csv(
                index=False
            ),

            file_name="watchlist.csv",

            mime="text/csv"

        )

    except:

        st.warning(
            "Watchlist not found"
        )

# ======================================
# MARKET SUMMARY
# ======================================

with col3:

    try:

        with open(
            "data/processed/market_summary.txt",
            "r",
            encoding="utf-8"
        ) as f:

            summary = f.read()

        st.download_button(

            label="📄 Download Summary",

            data=summary,

            file_name="market_summary.txt",

            mime="text/plain"

        )

    except:

        st.warning(
            "Summary not found"
        )
        from datetime import datetime

st.caption(

    "Last Updated : "

    +

    datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

)
# ==========================================
# OVERVIEW TAB
# ==========================================

try:

    with open(
        "data/processed/market_summary.txt",
        "r",
        encoding="utf-8"
    ) as f:

        summary = f.read()

    st.code(summary)

except:

    st.warning(
        "Run market_summary.py first"
    )
with tab1:

    st.title("📈 NSE Market Intelligence Platform")

    # ======================================
    # TOP OPPORTUNITY
    # ======================================

    top_stock = final_df.sort_values(
        "Confidence",
        ascending=False
    ).iloc[0]

    st.success(
        f"""
🏆 TOP OPPORTUNITY

Stock: {top_stock['Ticker']}

Signal: {top_stock['Signal']}

Confidence: {top_stock['Confidence']:.1f}

Best Strike: {top_stock['BestStrike']}

Risk Reward: {top_stock['RiskReward']}
"""
    )

    # ======================================
    # KPI CARDS
    # ======================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Stocks Scanned",
        len(
            stock_df["Ticker"].unique()
        )
    )

    c2.metric(
        "BUY Signals",
        len(
            final_df[
                final_df["Signal"].isin(
                    ["BUY", "STRONG BUY"]
                )
            ]
        )
    )

    c3.metric(
        "Breakouts",
        len(
            trend_df[
                trend_df["Breakout"] == True
            ]
        )
    )

    c4.metric(
        "Avg Confidence",
        round(
            final_df["Confidence"].mean(),
            1
        )
    )

    st.divider()

    # ======================================
    # MARKET SUMMARY
    # ======================================

    strongest_sector = sector_df.iloc[0]

    st.info(
        f"""
📊 MARKET SUMMARY

Strongest Sector : {strongest_sector['Sector']}

Sector Strength : {strongest_sector['SectorStrength']:.1f}

Top Stock : {top_stock['Ticker']}

Signal : {top_stock['Signal']}

Confidence : {top_stock['Confidence']:.1f}
"""
    )

    st.divider()

    # ======================================
    # TOP 5 OPPORTUNITIES
    # ======================================

    st.subheader(
        "🎯 Top Trade Opportunities"
    )

    st.dataframe(

        final_df

        .sort_values(
            "Confidence",
            ascending=False
        )

        .head(5)[

            [
                "Ticker",
                "Signal",
                "Confidence",
                "BestStrike",
                "RiskReward"
            ]

        ],

        use_container_width=True

    )

    st.divider()

    # ======================================
    # SECTOR STRENGTH
    # ======================================

    st.subheader(
        "🏆 Sector Strength"
    )

    st.bar_chart(

        sector_df.set_index(
            "Sector"
        )["SectorStrength"]

    )
    # ==========================================
# CHART ANALYSIS TAB
# ==========================================

with tab2:

    st.header(
        f"📈 {selected_stock} Analysis"
    )

    chart_df = stock_df[
        stock_df["Ticker"] == selected_stock
    ].copy()

    latest = chart_df.iloc[-1]

    support = chart_df["Low"].tail(20).min()

    resistance = chart_df["High"].tail(20).max()

    # ======================================
    # METRICS
    # ======================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Close",
        round(latest["Close"], 2)
    )

    c2.metric(
        "RSI",
        round(latest["RSI"], 2)
    )

    c3.metric(
        "Support",
        round(support, 2)
    )

    c4.metric(
        "Resistance",
        round(resistance, 2)
    )

    # ======================================
    # BUY SIGNALS
    # ======================================

    buy_signals = chart_df[
        (chart_df["Close"] > chart_df["SMA20"])
        &
        (chart_df["RSI"] > 60)
    ]

    # ======================================
    # CANDLESTICK
    # ======================================
    st.write(
    chart_df[
        ["Open","High","Low","Close"]
    ].head()
)
fig = go.Figure()

# Candlestick
fig.add_trace(
    go.Candlestick(
        x=chart_df["Date"],
        open=chart_df["Open"],
        high=chart_df["High"],
        low=chart_df["Low"],
        close=chart_df["Close"],
        name="Price"
    )
)

# SMA20
fig.add_trace(
    go.Scatter(
        x=chart_df["Date"],
        y=chart_df["SMA20"],
        mode="lines",
        name="SMA20"
    )
)

# SMA50
fig.add_trace(
    go.Scatter(
        x=chart_df["Date"],
        y=chart_df["SMA50"],
        mode="lines",
        name="SMA50"
    )
)

# EMA20
fig.add_trace(
    go.Scatter(
        x=chart_df["Date"],
        y=chart_df["EMA20"],
        mode="lines",
        name="EMA20"
    )
)

# Buy markers
fig.add_trace(
    go.Scatter(
        x=buy_signals["Date"],
        y=buy_signals["Close"],
        mode="markers",
        marker=dict(
            symbol="triangle-up",
            size=10
        ),
        name="BUY"
    )
)

# Support / Resistance
fig.add_hline(
    y=support,
    line_dash="dash",
    annotation_text="Support"
)

fig.add_hline(
    y=resistance,
    line_dash="dash",
    annotation_text="Resistance"
)

# Layout
fig.update_layout(
    template="plotly_dark",
    height=700,
    hovermode="x unified",
    dragmode="zoom",
    xaxis_rangeslider_visible=False
)

st.plotly_chart(
    fig,
    use_container_width=True
) 

   

    

    # ======================================
    # LAYOUT
    # ======================================

fig.update_layout(

        template="plotly_dark",

        height=800,

        hovermode="x unified",

        dragmode="zoom",

        paper_bgcolor="#111827",

        plot_bgcolor="#111827",

        xaxis=dict(

            rangeslider=dict(
                visible=False
            ),

            rangeselector=dict(

                buttons=[

                    dict(
                        count=1,
                        label="1M",
                        step="month",
                        stepmode="backward"
                    ),

                    dict(
                        count=3,
                        label="3M",
                        step="month",
                        stepmode="backward"
                    ),

                    dict(
                        count=6,
                        label="6M",
                        step="month",
                        stepmode="backward"
                    ),

                    dict(
                        count=1,
                        label="1Y",
                        step="year",
                        stepmode="backward"
                    ),

                    dict(
                        step="all",
                        label="ALL"
                    )

                ]

            )

        )

    )

st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ======================================
    # STOCK STATS
    # ======================================

st.subheader(
        "📊 Technical Snapshot"
    )

snapshot = pd.DataFrame({

        "Metric": [
            "Close",
            "RSI",
            "SMA20",
            "SMA50",
            "EMA20"
        ],

        "Value": [

            round(latest["Close"], 2),

            round(latest["RSI"], 2),

            round(latest["SMA20"], 2),

            round(latest["SMA50"], 2),

            round(latest["EMA20"], 2)

        ]

    })

st.dataframe(
        snapshot,
        use_container_width=True
    )
    # ==========================================
# STOCK COMPARISON TAB
# ==========================================

with tab3:

    st.header(
        "📊 Stock Comparison"
    )

    compare_stocks = st.multiselect(

        "Select Stocks",

        sorted(
            stock_df["Ticker"].unique()
        ),

        default=[
            selected_stock
        ]

    )

    if len(compare_stocks) > 0:

        comparison_df = stock_df[
            stock_df["Ticker"].isin(
                compare_stocks
            )
        ].copy()

        # ==================================
        # NORMALIZE RETURNS
        # ==================================

        normalized = []

        for stock in compare_stocks:

            temp = comparison_df[
                comparison_df["Ticker"] == stock
            ].copy()

            first_price = temp[
                "Close"
            ].iloc[0]

            temp["Normalized"] = (

                temp["Close"]

                /

                first_price

            ) * 100

            normalized.append(
                temp
            )

        normalized_df = pd.concat(
            normalized
        )

        # ==================================
        # PERFORMANCE CHART
        # ==================================

        fig = px.line(

            normalized_df,

            x="Date",

            y="Normalized",

            color="Ticker",

            title="Relative Performance (Base = 100)"

        )

        fig.update_layout(

            template="plotly_dark",

            height=700,

            hovermode="x unified"

        )

        st.plotly_chart(

            fig,

            use_container_width=True

        )

        st.divider()

        # ==================================
        # LATEST PERFORMANCE TABLE
        # ==================================

        latest_perf = (

            normalized_df

            .groupby("Ticker")

            .tail(1)

            [

                [
                    "Ticker",
                    "Close",
                    "Normalized"
                ]

            ]

        )

        latest_perf = latest_perf.rename(

            columns={

                "Normalized":
                "Return (%)"

            }

        )

        latest_perf = latest_perf.sort_values(

            "Return (%)",

            ascending=False

        )

        st.subheader(
            "🏆 Performance Ranking"
        )

        st.dataframe(

            latest_perf,

            use_container_width=True

        )
        # ==========================================
# TRADE SIGNALS TAB
# ==========================================

with tab4:

    st.header("🎯 Trade Signals")

    signal_filter = st.selectbox(

        "Filter Signals",

        [

            "ALL",

            "STRONG BUY",

            "BUY",

            "WATCH",

            "AVOID"

        ]

    )

    display_df = final_df.copy()

    if signal_filter != "ALL":

        display_df = display_df[
            display_df["Signal"] == signal_filter
        ]

    # ======================================
    # TOP OPPORTUNITIES
    # ======================================

    st.subheader(
        "🏆 Top Opportunities"
    )

    top10 = display_df.sort_values(

        "Confidence",

        ascending=False

    )

    st.dataframe(

        top10[

            [

                "Ticker",

                "Signal",

                "Confidence",

                "Entry",

                "StopLoss",

                "Target1",

                "RiskReward",

                "BestStrike"

            ]

        ],

        use_container_width=True

    )

    st.divider()

    # ======================================
    # TOP 5 CARDS
    # ======================================

    st.subheader(
        "🔥 Top 5 Trades"
    )

    top5 = top10.head(5)

    for _, row in top5.iterrows():

        if row["Signal"] == "STRONG BUY":

            st.success(

                f"""
{row['Ticker']}

Signal: {row['Signal']}

Confidence: {row['Confidence']:.1f}

Entry: {row['Entry']}

Target: {row['Target1']}

RR: {row['RiskReward']}

Strike: {row['BestStrike']}
"""

            )

        elif row["Signal"] == "BUY":

            st.info(

                f"""
{row['Ticker']}

Signal: {row['Signal']}

Confidence: {row['Confidence']:.1f}

Entry: {row['Entry']}

Target: {row['Target1']}

RR: {row['RiskReward']}
"""

            )

        else:

            st.warning(

                f"""
{row['Ticker']}

Signal: {row['Signal']}

Confidence: {row['Confidence']:.1f}
"""

            )

    st.divider()

    # ======================================
    # CONFIDENCE LEADERBOARD
    # ======================================

    st.subheader(
        "📊 Confidence Ranking"
    )

    leaderboard = display_df[
        [

            "Ticker",

            "Confidence"

        ]

    ].sort_values(

        "Confidence",

        ascending=False

    )

    st.bar_chart(

        leaderboard.set_index(
            "Ticker"
        )

    )
    # ==========================================
# OPTION INTELLIGENCE TAB
# ==========================================

    st.divider()

    # ======================================
    # OPTION METRICS
    # ======================================

    top_option = final_df.sort_values(
        "Confidence",
        ascending=False
    ).iloc[0]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "PCR",
        round(top_option["PCR"], 2)
    )

    c2.metric(
        "Max Pain",
        str(top_option["MaxPain"])
    )

    c3.metric(
        "OI Signal",
        top_option["OI_Signal"]
    )

    # ======================================
    # TOP OPTION PLAYS
    # ======================================

    st.subheader(
        "🔥 Top Option Trades"
    )

    top_options = (
        final_df
        .sort_values(
            "Confidence",
            ascending=False
        )
        .head(5)
    )

    for _, row in top_options.iterrows():

        st.success(
            f"""
📌 {row['Ticker']}

Signal : {row['Signal']}

Confidence : {row['Confidence']:.1f}

Best Strike : {row['BestStrike']}

Strategy : {row['Strategy']}

PCR : {row['PCR']}

OI Signal : {row['OI_Signal']}

Risk Reward : {row['RiskReward']}
"""
        )

    st.divider()

    # ======================================
    # PCR CHART
    # ======================================

    st.subheader(
        "📊 PCR Comparison"
    )

    pcr_chart = final_df[
        [
            "Ticker",
            "PCR"
        ]
    ].sort_values(
        "PCR",
        ascending=False
    )

    st.bar_chart(
        pcr_chart.set_index(
            "Ticker"
        )
    )

    st.divider()

    # ======================================
    # STRATEGY DISTRIBUTION
    # ======================================

    st.subheader(
        "🎯 Recommended Strategies"
    )

    strategy_count = (

        final_df

        .groupby("Strategy")

        .size()

        .reset_index(
            name="Count"
        )

    )

    st.dataframe(
        strategy_count,
        use_container_width=True
    )
    # ==========================================
# BREAKOUT SCANNER TAB
# ==========================================

with tab6:

    st.header(
        "🚀 Breakout Scanner"
    )

    breakout_df = trend_df[
        trend_df["Breakout"] == True
    ]

    st.subheader(
        "🔥 Active Breakouts"
    )

    st.dataframe(

        breakout_df.sort_values(

            "TrendScore",

            ascending=False

        ),

        use_container_width=True

    )

    st.divider()

    st.subheader(
        "📊 Trend Score Ranking"
    )

    chart_df = breakout_df[
        [
            "Ticker",
            "TrendScore"
        ]
    ]

    st.bar_chart(

        chart_df.set_index(
            "Ticker"
        )

    )
    # ==========================================
# COMMENTARY TAB
# ==========================================

with tab7:

    st.header(
        "🧠 AI Trade Commentary"
    )

    for _, row in comment_df.iterrows():

        st.info(

            f"""
📌 {row['Ticker']}

Signal : {row['Signal']}

Analysis :

{row['Commentary']}
"""

        )
        # ==========================================
# TRADE JOURNAL TAB
# ==========================================

with tab8:

    st.header("📒 Trade Journal")

    try:

        journal = pd.read_csv(
            "data/trade_journal.csv"
        )

        st.dataframe(
            journal,
            use_container_width=True
        )

        if len(journal) > 0:

            total_trades = len(journal)

            winners = len(
                journal[
                    journal["Status"] == "WIN"
                ]
            )

            win_rate = (
                winners / total_trades
            ) * 100

            st.metric(
                "Win Rate %",
                round(win_rate, 2)
            )

    except:

        st.warning(
            "No journal entries found."
        )
        with tab9:

         st.header(
        "📉 Strategy Backtest"
    )

    backtest = pd.read_csv(
        "data/processed/backtest_results.csv"
    )

    total = len(backtest)

    wins = len(
        backtest[
            backtest["Return"] > 0
        ]
    )

    win_rate = (
        wins / total
    ) * 100

    avg_return = (
        backtest["Return"]
        .mean()
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Trades",
        total
    )

    c2.metric(
        "Win Rate %",
        round(win_rate,2)
    )

    c3.metric(
        "Avg Return %",
        round(avg_return,2)
    )

    st.dataframe(
        backtest.head(50),
        use_container_width=True
    )