

import re

def compute_label(row):
    """
    Compute the match outcome label from final scores.
    Labels:
        1 -> Team 1 win
        2 -> Team 2 win
        0 -> Draw
    """
    if row["score1"] > row["score2"]:
        return 1   # Team 1 wins
    elif row["score1"] < row["score2"]:
        return 2   # Team 2 wins
    else:
        return 0   # Draw


def extract_team_text(article_text, team_name, other_team, window=1):
    """
    Extract team-specific text from a pre-match article.

    The function selects sentences mentioning `team_name` while excluding
    sentences that mention both teams. A small context window is applied
    to preserve local narrative information.
    """
    # Handle missing or invalid article text
    if not isinstance(article_text, str):
        return ""

    # Simple rule-based sentence splitting
    sentences = re.split(r'[.!?]\s+', article_text)
    selected = []

    for i, s in enumerate(sentences):
        # Select sentences mentioning only the target team
        if re.search(rf"\b{re.escape(team_name)}\b", s, re.IGNORECASE) and \
           not re.search(rf"\b{re.escape(other_team)}\b", s, re.IGNORECASE):

            # Add a small context window around the sentence
            start = max(0, i - window)
            end = min(len(sentences), i + window + 1)
            selected.extend(sentences[start:end])

    # Remove duplicate sentences while preserving order
    return " ".join(dict.fromkeys(selected))
