# Week 1: News Sentiment Analysis Challenge

## Project Overview

This project focuses on the detailed analysis of a large corpus of financial news data to discover correlations between news sentiment and stock market movements. This challenge is designed to refine skills in Data Engineering (DE), Financial Analytics (FA), and Machine Learning Engineering (MLE).

## Business Objective

Nova Financial Solutions aims to enhance its predictive analytics capabilities to significantly boost its financial forecasting accuracy and operational efficiency through advanced data analysis.

### Primary Tasks

1. **Sentiment Analysis**: Perform sentiment analysis on the 'headline' text to quantify the tone and sentiment expressed in financial news.
2. **Correlation Analysis**: Establish statistical correlations between the sentiment derived from news articles and the corresponding stock price movements.

## Dataset Overview

**FNSPID (Financial News and Stock Price Integration Dataset)** is a comprehensive financial dataset designed to enhance stock market predictions by combining quantitative and qualitative data.

### Data Structure

- `headline`: Article release headline, the title of the news article
- `url`: The direct link to the full news article
- `publisher`: Author/creator of article
- `date`: The publication date and time (UTC-4 timezone)
- `stock`: Stock ticker symbol (e.g., AAPL for Apple)

## Project Structure

```
├── .vscode/          # VS Code settings
├── .github/          # GitHub workflows (CI/CD)
├── src/              # Source code
├── notebooks/        # Jupyter notebooks for analysis
├── tests/            # Unit tests
├── scripts/          # Utility scripts
├── requirements.txt  # Python dependencies
└── README.md        # Project documentation
```

## Setup Instructions

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run tests:
   ```bash
   pytest tests/ -v
   ```

## Key Dates

- **Challenge Introduction**: 10:30 AM UTC on Wednesday, 19 Nov 2025
- **Interim Submission**: 8:00 PM UTC on Sunday, 23 Nov 2025
- **Final Submission**: 8:00 PM UTC on Tuesday, 25 Nov 2025

## Learning Objectives

By the end of this week, you will be able to:

- Configure a reproducible Python data-science environment with GitHub integration
- Perform Exploratory Data Analysis (EDA) on text and time series data
- Compute technical indicators (MA, RSI, MACD) using TA-Lib and PyNance
- Run sentiment analysis on news headlines with NLP tools
- Measure correlation between news sentiment and daily stock returns
- Document findings and write a concise, publication-style report

## Team

- Facilitator: Kerod, Mahbubah, Filimon

## Communication & Support

- Slack channel: #all-week1
- Office hours: Mon–Fri, 08:00–15:00 UTC

