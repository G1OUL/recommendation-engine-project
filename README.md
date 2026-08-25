 AI Recommendation Engine

A personalization recommendation engine built to align user intent with item attributes using mathematical set operations.

---

## 🚀 Overview

This project serves as the personalization phase of the DecodeLabs Industrial Training Kit. The goal is to transition from basic data classification to Personalized Recommendation Logic by building an algorithm that accurately scores and ranks items based on user preferences.

---

## 📐 The IPO Model

This project follows the **IPO (Input-Process-Output)** framework to ensure professional-grade pattern matching:

### 1. Input
- **User Profile:** User interests (e.g., `["Python", "AI"]`) are captured as a raw input vector.
- **Master Vocabulary:** To ensure the engine functions correctly, all item tags and user interests are mapped to a standardized `MASTER_TAGS` list. This prevents "naming convention mismatch" errors.

### 2. Process
- **Similarity Logic:** Implemented **Jaccard Similarity** to calculate the strength of the match between the user's interests and the item's features.
- **Calculation Formula:**
  - **Intersection ($\cap$):** The number of shared tags between the user profile and the item.
  - **Union ($\cup$):** The total count of unique tags across both sets.
  - **Score Formula:** 
    $$\text{Similarity} = \frac{\text{Intersection}}{\text{Union}}$$

### 3. Output
- **Ranked Recommendations:** The engine processes the item catalog, calculates a match score for each item, and returns a sorted list from highest relevance to lowest.

---

## ⚠️ Technical Limitations & Future Work

- **Limitation of Binary Overlap:** The current model uses binary logic (1s and 0s) to determine matches. While effective, it treats generic, high-frequency tags with the same weight as highly specific, descriptive tags.
- **Future Improvement:** Future iterations will implement mathematical weighting (such as TF-IDF or frequency penalties) to penalize generic terms and reward descriptive feature-specific tags to improve recommendation precision.

---

## ✅ Verification

- **Status:** Project 3 Completed.
- **Performance:** The engine successfully aligns user interests with the item catalog and returns ranked results based on similarity scores.  
