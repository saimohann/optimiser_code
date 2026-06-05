from src.text_processor import read_file
from src.ats_scorer import calculate_ats_score

def display_ats_report(result):
    """
    Display ATS scoring report in a user-friendly format.
    
    Args:
        result (dict): ATS scoring result dictionary
    """
    print("**--- ATS SCORE AND OTHER DETAILS ---**")

    if result['ats_score'] > 70:
        print(f"{result['ats_score']} -- Good Match")
    else:
        print(f"{result['ats_score']} -- Not a Good Match. Improvement required!")

    print(f"MATCHED KEYWORDS -- > {result['matched_keywords']}")

    print(f"MISSING KEYWORDS IN RESUME -- > {result['missing_keywords']}")

    print("OPTIMIZE THE RESUME WITH RELEVANT KEYWORDS TO IMPROVE THE ATS SCORE..!")


if __name__ == "__main__":
    resume_file_path = "data/sample_resume.txt"
    jd_file_path = "data/sample_jd.txt"

    resume_text = read_file(resume_file_path)
    jd_text = read_file(jd_file_path)

    ats_details = calculate_ats_score(resume_text, jd_text)

    display_ats_report(ats_details)