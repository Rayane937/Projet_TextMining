# Predicting Football Match Outcomes from Pre-Match News Articles

This project investigates whether pre-match football news articles contain predictive information about match outcomes.
The study focuses on the FIFA World Cup 2022 knockout stage and frames the task as a comparative text classification problem.

## Project Structure

worldcup_textmining/
├── data/
│ ├── articles.csv # Pre-match news articles
│ ├── matches.csv # Match metadata and final scores
│ └── fifa_rankings.csv # FIFA world ranking scores (October 2022)
│
├── notebooks/
│ └── training.ipynb # Training, evaluation, and analysis notebook
│
├── src/
│ ├── init.py
│ ├── preprocess.py # Text preprocessing and team-specific extraction
│ ├── model.py # TF-IDF feature construction
│ ├── evaluation.py # Evaluation metrics and baselines
│ └── utils.py # Data loading utilities
│
├── requirements.txt
└── README.md

---

## Dataset

The dataset consists of **16 matches** from the knockout phase of the FIFA World Cup 2022 (round of 16 to final).  
For each match, exactly one pre-match article was manually collected from ESPN.

- **articles.csv**  
  Contains the textual content of pre-match news articles.

- **matches.csv**  
  Contains match metadata, team names, final scores, and match outcomes.

- **fifa_rankings.csv**  
  Contains FIFA world ranking scores used for the baseline comparison.

Restricting the dataset to knockout-stage matches ensures consistency and comparability across articles, as these matches receive systematic and in-depth media coverage.

---

## Methodology

### 1. Problem Formulation
The task is formulated as a **multi-class classification problem** with three possible outcomes:
- Team 1 win
- Draw
- Team 2 win

The problem is inherently comparative, as the prediction depends on how the two teams are described relative to each other within the same article.

---

### 2. Team-Specific Text Extraction
Each pre-match article is split into two team-specific subtexts:
- Text describing Team 1
- Text describing Team 2

Sentence-level filtering is applied:
- Sentences mentioning the target team are selected
- Sentences mentioning both teams are excluded to reduce ambiguity
- A small context window is used to preserve local narrative information
- Duplicate sentences are removed while preserving order

---

### 3. Text Representation
Textual data is represented using **TF-IDF** features:
- Separate TF-IDF vectorizers are fitted for each team
- Unigrams and bigrams are used
- Team-specific vectors are concatenated to form the final feature representation

---

### 4. Classification Model
A **multinomial logistic regression** classifier is trained on the TF-IDF representations.
This model is well suited for high-dimensional sparse text data and provides interpretable feature weights.

---

### 5. Evaluation Strategy
Due to the small dataset size, **stratified k-fold cross-validation** is used to ensure robust evaluation.
Performance is reported using classification accuracy.

---

### 6. Baselines
Two baselines are implemented for comparison:
- **Random baseline**: random outcome prediction
- **FIFA score baseline**: outcome prediction based on FIFA ranking differences with a draw threshold

---

## Results

- The text-based model consistently outperforms random guessing.
- The FIFA-score baseline achieves higher accuracy than the text-only model.
- These results suggest that pre-match articles contain meaningful predictive signals, but remain noisier and less reliable than structured numerical indicators.

---

## Reproducibility

### Install dependencies
```bash
pip install -r requirements.txt


