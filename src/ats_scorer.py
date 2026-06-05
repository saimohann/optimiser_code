from .text_processor import extract_keywords

def calculate_ats_score(resume_text, jd_text):
    """
    Calculate ATS score by comparing resume with job description.
    
    Args:
        resume_text (str): Resume content
        jd_text (str): Job description content
    
    Returns:
        dict: Contains score, matched_keywords, missing_keywords, and report
    """
    # Step 1: Extract keywords from both texts
    # Step 2: Find intersection (matched keywords)
    # Step 3: Calculate score percentage
    # Step 4: Find difference (missing keywords)
    # Step 5: Return results as dictionary

    ats_details = {}

    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    matched_keywords = jd_keywords.intersection(resume_keywords)

    score_percent = (len(matched_keywords) / len(jd_keywords))*100

    missing_keywords = jd_keywords.difference(resume_keywords)

    ats_details['ats_score'] = score_percent
    ats_details['matched_keywords'] = matched_keywords
    ats_details['missing_keywords'] = missing_keywords
    ats_details['total_jd_keywords'] = len(jd_keywords)
    ats_details["matched_count"] = len(matched_keywords)

    return ats_details

if __name__ == "__main__":
    # Test the function
    from .text_processor import read_file
    
    resume = read_file("data/sample_resume.txt")
    jd = read_file("data/sample_jd.txt")
    
    result = calculate_ats_score(resume, jd)
    
    print(f"ATS Score: {result['ats_score']:.2f}%")
    print(f"Matched Keywords: {result['matched_keywords']}")
    print(f"Missing Keywords: {result['missing_keywords']}")
    print(f"Total JD Keywords: {result['total_jd_keywords']}")