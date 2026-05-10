# =====================================================
# SECTION 1: TEXT PROCESSING SETTINGS
# =====================================================

# Characters to remove from text during cleaning
PUNCTUATION_MARKS = ".,!?;:()[]{}\"'-/@#$%^&*"

# Common words to ignore (stop words) - these don't help in matching
STOP_WORDS = {
    'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to',
    'for', 'of', 'with', 'by', 'from', 'is', 'are', 'was', 'been',
    'be', 'have', 'has', 'do', 'does', 'did', 'will', 'would', 'could',
    'should', 'may', 'might', 'can', 'must', 'shall', 'i', 'you', 'he',
    'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them', 'my',
    'your', 'his', 'her', 'its', 'our', 'their', 'as', 'if', 'then', 'so'
}

# Should we convert text to lowercase? (True = yes, False = no)
CONVERT_TO_LOWERCASE = True

# Minimum word length to consider (ignore very short words)
MIN_WORD_LENGTH = 3

# =====================================================
# SECTION 2: ATS SCORING SETTINGS
# =====================================================

# ATS Score thresholds - what do different scores mean?
ATS_SCORE_POOR = 40          # Below 40% = needs major work
ATS_SCORE_MODERATE = 60      # 40-60% = moderate match
ATS_SCORE_GOOD = 75          # 60-75% = good match
ATS_SCORE_EXCELLENT = 90     # 75-90% = excellent match

# Minimum number of keywords to consider for matching
MIN_KEYWORDS_THRESHOLD = 5

# Should we show detailed matching information?
SHOW_DETAILED_REPORT = True