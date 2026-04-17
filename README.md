# Resume Job Matcher

An NLP-based system that matches resumes with job descriptions by analyzing textual similarity and identifying the most relevant opportunities.

## Overview

This project uses Natural Language Processing (NLP) techniques to compare resumes and job postings. It calculates similarity scores to rank job descriptions based on how well they match a given resume.

## Features

- Resume and job description text processing
- TF-IDF vectorization for feature extraction
- Cosine similarity scoring for matching
- Ranking system for best job matches
- Text cleaning (stopword removal, normalization)

## Tech Stack

- Python
- pandas, numpy
- scikit-learn
- NLP techniques (TF-IDF, text preprocessing)

## How It Works

1. Input resume and job descriptions
2. Clean and preprocess text data
3. Convert text into numerical vectors using TF-IDF
4. Compute similarity scores between resume and each job posting
5. Rank jobs based on relevance

## Example Use Case

- Helps job seekers identify the most relevant roles
- Assists in optimizing resumes based on job requirements

## Future Improvements

- Use advanced models (BERT, embeddings)
- Improve semantic understanding
- Add web interface for user interaction

## Example Output

Given a resume and multiple job descriptions, the system produces similarity scores:

- Software Engineer Intern → 78% match
- Data Analyst → 65% match
- Frontend Developer → 52% match

This helps users quickly identify the most relevant roles.

## Key Insight

Resumes with overlapping technical keywords (e.g., Python, SQL, Machine Learning) achieve higher similarity scores, highlighting the importance of keyword alignment for ATS systems.
