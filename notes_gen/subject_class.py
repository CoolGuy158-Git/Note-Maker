"""
Subject classifier
---
Classifies subjects based on the frequencies of words in there.
"""

# Had a little AI help generating this dict
# Nowhere else did I get AI help
# Come on, you really expect me to type all of this by hand?

import ast
subject_class_file = "core/subject_class.nm"
with open(subject_class_file, "r", encoding="utf-8") as f:
    subjects = ast.literal_eval(f.read())

def pick_subject(phar):
    subject_scores = {subject: 0 for subject in subjects}
    for subject, keywords in subjects.items():
        for keyword in keywords:
            if keyword in phar.lower():
                subject_scores[subject] += 1
    return max(subject_scores, key=subject_scores.get)
