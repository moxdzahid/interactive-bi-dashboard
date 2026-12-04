<div align="center">

# 📊 Interactive Business Intelligence Dashboard

**Transforming raw data into interactive, actionable business insights.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

[Overview](#-overview) • [Features](#-dashboard-features) • [Installation](#-getting-started) • [Deployment](#-deployment)

</div>

---

## 🚀 Live Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://interactive-bi-dashboard-nffcgmtmxqbmae752frvnd.streamlit.app/)

Explore the interactive Business Intelligence Dashboard
with real-time filtering, dynamic KPIs, and visual analytics.

## 🎯 Overview

A multi-page business intelligence application that brings customer retention, digital acquisition, regional market opportunities and checkout experiment analytics into a single interactive interface. Built using Streamlit, Pandas and Plotly, it enables users to explore key performance indicators, apply contextual filters and identify patterns through interactive visualizations.

> **Data notice:** This project uses synthetic educational datasets supplied in the Workora Data Analytics Dashboard Pack. The results do not represent actual Workora business performance.

## ✨ Dashboard Features

| Module | Analytics capabilities |
|---|---|
| 📈 Executive overview | Checkout revenue, retained customers, churn, average order value, website sessions, registration and checkout conversion, retained MRR |
| 🌐 Acquisition & engagement | Daily traffic trends, bounce rate, session duration, registration funnel, traffic-source conversion and landing-page metrics |
| 👥 Customer retention | Contract and payment-method churn, tenure boxplots, retained MRR and MRR loss proxy |
| 🌍 Regional opportunity | Geographic scatter visualization, demand-to-competition ranking and regional summaries |
| 🧪 Checkout experiment | A/B variant conversion, revenue comparison, average ticket size and traffic-source performance |

### Interactive experience

- Context-specific sidebar filters and date range selection
- Dynamic KPI cards and interactive Plotly charts
- Wide-layout dashboard with multi-column visualizations
- Cached data loading and empty-selection warnings
- Geographic scatter using supplied coordinates, without external map tiles or API keys

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and analytics |
| Streamlit | Interactive web interface |
| Pandas | Data cleaning, filtering and aggregation |
| Plotly Express & Graph Objects | Interactive charts and funnel visualizations |
| CSV | Local structured data storage |

## 🏗️ Application Architecture

```mermaid
flowchart TD
    A[Four independent CSV datasets] --> B[Cached Pandas data loading]
    B --> C[Cleaning and type conversion]
    C --> D[Streamlit analytics view]
    D --> E[Context-specific filters]
    E --> F[KPI calculations and aggregation]
    F --> G[Plotly charts and summary tables]
```

## 📂 Project Structure

```text
interactive-bi-dashboard/
├── app.py                  # Streamlit application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── README.txt              # Original dataset notes
├── web_traffic.csv         # Website session analytics
├── customer_churn.csv      # Subscription and retention data
├── regional_market.csv     # Regional demand and competition
└── checkout_ab_test.csv    # Checkout experiment data
```

## 📊 Datasets & Filters

| Dataset | Main analytical dimensions | Available filters |
|---|---|---|
| Web traffic | Sessions, registrations, landing pages | Date, region, source, device category |
| Customer churn | Customers, contracts, tenure, monthly charges | Region, subscription type, contract type |
| Regional market | State, city, coordinates, search demand, competitors | State, population segment |
| Checkout A/B test | Visitors, variants, conversions, order value | Date, variant, device, traffic source |

The executive overview displays unfiltered totals. Filters are independent across analytics views; the datasets are not joined because their identifiers and regional categories are incompatible.

## 📐 KPI Methodology

| KPI | Calculation |
|---|---|
| Checkout revenue | Sum of converted order values |
| Retained customers | Count of customers with Churn = No |
| Observed churn rate | Churned customers / total customers × 100 |
| Average ticket size | Mean order value among converted visitors |
| Bounce rate | Bounced sessions / total sessions × 100 |
| Registration rate | Registered sessions / total sessions × 100 |
| Retained MRR | Sum of monthly charges for retained customers |
| MRR loss proxy | Sum of monthly charges for churned customers |
| Checkout conversion | Converted visitors / total visitors × 100 |
| Regional opportunity | Total search demand / total reported competitors |

All monetary values are in INR.

### Data preparation

- Remove five exact duplicate customer records.
- Replace missing customer regions with `Unknown`.
- Convert invalid total charges to missing values and impute using the median.
- Retain unusually high monthly charges rather than silently excluding them.
- Parse website and experiment dates into datetime values.
- Convert Yes/No outcome fields into binary indicators.

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or newer recommended
- pip
- Git (optional, for cloning)

Download or clone this repository, then open its root folder in a terminal.

### 1. Create a virtual environment (optional)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux, activate with `source .venv/bin/activate`.

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the dashboard

```bash
python -m streamlit run app.py
```

Open **http://localhost:8501** in your browser. Choose an analytics view in the sidebar and adjust its filters to explore the data.

## ☁️ Deployment

Deploy publicly using [Streamlit Community Cloud](https://share.streamlit.io/):

1. Push all project files to a public GitHub repository.
2. Sign in to Streamlit Community Cloud with GitHub.
3. Create an app and select your repository.
4. Set the branch to `main` and the main file path to `app.py`.
5. Click **Deploy** and copy the generated public URL.

No API keys or application secrets are required.

<!-- After deployment, add the actual live dashboard URL here. -->
<!-- Add screenshots or a GIF walkthrough here after capturing the running application. -->

## 🔍 Analytical Limitations

- Retained customers are a proxy for active users; activity timestamps are unavailable.
- Observed churn is a snapshot, not a measured monthly churn rate.
- MRR loss is an estimate based on recorded monthly charges, not a dated revenue-loss series.
- Customer and regional datasets lack dates, so date filtering is unavailable for those views.
- Regional search demand is a market opportunity proxy, not actual sales or population density.
- A/B results are descriptive and do not establish statistical significance.
- The dashboard uses bundled CSV snapshots, not a real-time production data feed.

## 🔮 Future Enhancements

- Database integration and automated data refresh
- Predictive churn modeling and customer risk segmentation
- Statistical significance testing for A/B experiments
- Downloadable analytics reports
- Automated tests and deployment checks

---

<div align="center">

**Built for data exploration, business intelligence and analytical decision-making.**

Made with Python, Streamlit and Plotly.

</div>
