"""
Word importance

---

A set of conditionals which attempt to determine the relevance of the words.
It does this by assessing how "specific" and "scientific" sounding it is.
"""
suffixes = []
snm_words = []
with open("core/common_snm_suffix.txt") as f:
    for line in f:
        suffixes.append(line.strip())

suffixes = tuple(suffixes)
snm_words = []
with open("core/snm_words.txt") as f:
    for line in f:
        snm_words.append(line.strip())

def judge(word:str):
    score = 0
    if len(word) == 0:
        score -= 1000000
    # If it's a scientific or mathematical term perhaps its likely relevant
    if word in snm_words:
        score += 10
    else:
        score -= 3
    # If it ends with a suffix I think it's most likely a scientific word
    if word.endswith(suffixes):
        score += 5
    else:
        score -= 1
    # Less than three are usually words like: "the" "and" etc.
    if len(word) > 3:
        score += 2
    else:
        score -= 1

    # Calculate percentage score
    max_score = 17
    score_percentage = (score / max_score) * 100
    print(f"Word: {word}\nScore: {score}\nPercentage: {score_percentage}")
    return score, score_percentage
