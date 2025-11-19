"""
EDA Analysis Script for Task 1
This script contains all the analysis code that can be run or referenced in notebooks.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


def load_data(data_path='../data/newsData/raw_analyst_ratings.csv'):
    """Load the news dataset."""
    print("Loading news data...")
    df = pd.read_csv(data_path)
    print(f"Data loaded: {len(df):,} rows")
    print(f"Columns: {df.columns.tolist()}")
    return df


def descriptive_statistics(df):
    """Perform descriptive statistics analysis."""
    print("\n" + "="*60)
    print("DESCRIPTIVE STATISTICS")
    print("="*60)
    
    # Headline length analysis
    df['headline_length'] = df['headline'].astype(str).str.len()
    df['headline_word_count'] = df['headline'].astype(str).str.split().str.len()
    
    print("\n1. Headline Length Statistics:")
    print(df[['headline_length', 'headline_word_count']].describe())
    
    # Publisher counts
    publisher_counts = df['publisher'].value_counts()
    print(f"\n2. Publisher Statistics:")
    print(f"   Total unique publishers: {len(publisher_counts):,}")
    print(f"\n   Top 10 Publishers:")
    print(publisher_counts.head(10))
    
    # Date parsing
    df['date_parsed'] = pd.to_datetime(df['date'])
    df['year'] = df['date_parsed'].dt.year
    df['month'] = df['date_parsed'].dt.month
    df['day_of_week'] = df['date_parsed'].dt.day_name()
    df['hour'] = df['date_parsed'].dt.hour
    
    print(f"\n3. Date Range:")
    print(f"   Earliest: {df['date_parsed'].min()}")
    print(f"   Latest: {df['date_parsed'].max()}")
    
    return df


def text_analysis(df):
    """Perform text analysis and topic modeling."""
    print("\n" + "="*60)
    print("TEXT ANALYSIS")
    print("="*60)
    
    # Combine all headlines
    all_text = ' '.join(df['headline'].astype(str))
    
    # Extract words
    words = re.findall(r'\b[a-z]+\b', all_text.lower())
    
    # Remove stopwords (basic list)
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                  'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be', 
                  'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 
                  'would', 'should', 'could', 'may', 'might', 'must', 'can', 'this', 
                  'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'}
    
    filtered_words = [w for w in words if w not in stop_words and len(w) > 3]
    
    # Word frequency
    word_counts = Counter(filtered_words)
    print("\nTop 20 Most Common Words:")
    for word, count in word_counts.most_common(20):
        print(f"  {word:20s}: {count:>8,}")
    
    # Financial patterns
    financial_patterns = {
        'price target': df['headline'].str.contains('price target', case=False, na=False).sum(),
        'fda approval': df['headline'].str.contains('fda approval', case=False, na=False).sum(),
        'earnings': df['headline'].str.contains('earnings', case=False, na=False).sum(),
        '52-week high': df['headline'].str.contains('52-week high', case=False, na=False).sum(),
        'upgrade': df['headline'].str.contains('upgrade', case=False, na=False).sum(),
        'downgrade': df['headline'].str.contains('downgrade', case=False, na=False).sum(),
    }
    
    print("\nFinancial Pattern Frequency:")
    for pattern, count in sorted(financial_patterns.items(), key=lambda x: x[1], reverse=True):
        print(f"  {pattern:20s}: {count:>8,} ({count/len(df)*100:.2f}%)")
    
    return word_counts, financial_patterns


def time_series_analysis(df):
    """Perform time series analysis."""
    print("\n" + "="*60)
    print("TIME SERIES ANALYSIS")
    print("="*60)
    
    # Daily frequency
    articles_per_day = df.groupby(df['date_parsed'].dt.date).size()
    print(f"\nAverage articles per day: {articles_per_day.mean():.1f}")
    print(f"Max articles in a single day: {articles_per_day.max():,}")
    
    # Day of week
    day_counts = df['day_of_week'].value_counts()
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_counts_ordered = day_counts.reindex([d for d in day_order if d in day_counts.index])
    print(f"\nArticles by Day of Week:")
    print(day_counts_ordered)
    
    # Hourly distribution
    hour_counts = df['hour'].value_counts().sort_index()
    print(f"\nPeak publishing hour: {hour_counts.idxmax()}:00 ({hour_counts.max():,} articles)")
    
    return articles_per_day, day_counts_ordered, hour_counts


def publisher_analysis(df):
    """Perform publisher analysis."""
    print("\n" + "="*60)
    print("PUBLISHER ANALYSIS")
    print("="*60)
    
    # Email detection
    email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
    df['is_email'] = df['publisher'].str.contains(email_pattern, regex=True, na=False)
    print(f"\nPublishers with email addresses: {df['is_email'].sum():,}")
    
    # Categorize publishers
    def categorize_publisher(pub):
        if pd.isna(pub):
            return 'Unknown'
        pub_str = str(pub).lower()
        if '@' in pub_str:
            return 'Email'
        elif any(word in pub_str for word in ['insights', 'research', 'analytics', 'news', 'media']):
            return 'Organization'
        else:
            return 'Individual'
    
    df['publisher_type'] = df['publisher'].apply(categorize_publisher)
    publisher_type_counts = df['publisher_type'].value_counts()
    print("\nPublisher Type Distribution:")
    for ptype, count in publisher_type_counts.items():
        print(f"  {ptype:15s}: {count:>8,} ({count/len(df)*100:.2f}%)")
    
    # Domain analysis (if emails present)
    if df['is_email'].any():
        email_publishers = df[df['is_email']]['publisher']
        domains = email_publishers.str.extract(r'@([\w\.-]+\.[a-z]+)', expand=False)
        domain_counts = domains.value_counts()
        print("\nTop 10 Email Domains:")
        print(domain_counts.head(10))
    
    return df


if __name__ == "__main__":
    # Load data
    df = load_data()
    
    # Run all analyses
    df = descriptive_statistics(df)
    word_counts, financial_patterns = text_analysis(df)
    articles_per_day, day_counts, hour_counts = time_series_analysis(df)
    df = publisher_analysis(df)
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)

