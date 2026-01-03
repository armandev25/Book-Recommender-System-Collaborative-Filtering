# Book Recommender System using Collaborative Filtering

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Recommender System](https://img.shields.io/badge/Recommender%20System-Collaborative%20Filtering-purple)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Cosine%20Similarity-green)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Used-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)


This project implements a **Book Recommender System based on Collaborative Filtering (CF)**.  
Instead of relying on genres, descriptions, or predefined labels, the system learns from **user–book interaction patterns** to generate recommendations.

The project is designed to reflect how recommendation systems work in real-world applications, where suggestions are driven by user behavior rather than explicit content rules.

---

## How the Recommender Works

The core idea behind this system is simple:

If multiple users have rated two books in a similar way, those books are likely to be similar.

To capture this behavior:

- A user–item rating matrix is constructed from the dataset  
- Each book is represented as a vector of user ratings  
- The matrix is converted into a sparse representation to handle missing values efficiently  
- Similarity between books is computed using **cosine similarity**  
- A **K-Nearest Neighbors (KNN)** model is used to retrieve the most similar books  

This approach follows **item-based collaborative filtering**, which is commonly used in large-scale recommender systems.

---

## Why Collaborative Filtering (Not Classification)

Many beginner recommender systems frame the problem as a classification or prediction task using genres or metadata.

This project intentionally avoids that approach.

| Classification-Based Systems | Collaborative Filtering (This Project) |
|------------------------------|----------------------------------------|
| Requires labeled features | Uses implicit user behavior |
| Predicts predefined classes | Learns similarity dynamically |
| Content-dependent | Content-agnostic |
| Rule-driven | Data-driven |

The recommendations here emerge from **user behavior patterns**, not from manually defined rules or labels.

---

## What Makes This Project Different

- No reliance on book genres, descriptions, or metadata  
- Captures hidden relationships through user rating overlap  
- Designed to work efficiently with sparse data  
- Uses cosine similarity, which is well-suited for recommender systems  
- Closely mirrors industry-level recommendation logic  

---

## Application Interface

The trained model is integrated into an interactive web application built using **Streamlit**.  
Users can select a book and instantly receive a list of recommended books based on similarity.

### Screenshot 1: Main Recommendation Interface
<img width="1865" height="811" alt="BRS 1" src="https://github.com/user-attachments/assets/ac6c18f6-4836-4a37-ae98-a04940b58cb2" />


### Screenshot 2: Another Recommendation Example
<img width="1919" height="865" alt="BRS 2" src="https://github.com/user-attachments/assets/63d5dabe-8449-4a3d-a3e9-2ea10ba6537b" />


---

## Dataset

This project uses the **Book-Crossing dataset**.  
Due to size constraints, the dataset is not included in the repository.

---

## Summary

This project demonstrates a practical implementation of **collaborative filtering** for recommendation systems.  
By focusing on user behavior rather than content or labels, it produces realistic and meaningful recommendations similar to those used in modern platforms.

The repository emphasizes clarity of logic, clean implementation, and alignment with real-world recommender system practices.

