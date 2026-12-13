"""Single source of truth for the survey: question titles and program -> program group mapping."""
from recommender import QUIZ, RIASEC_KEYS, quiz_items

G_IT  = "Information Technology and Computing"
G_ENG = "Engineering, Architecture and Industrial Technology"
G_BUS = "Business, Accountancy, Hospitality and Tourism"
G_EDU = "Education and Teacher Training"
G_HEA = "Health Sciences"
G_SOC = "Social Sciences, Communication, Criminology and Arts"
G_NAT = "Agriculture, Fisheries and Natural Sciences"
GROUPS = [G_IT, G_ENG, G_BUS, G_EDU, G_HEA, G_SOC, G_NAT]

T_CONSENT   = "Do you agree to take part in this survey?"
T_AGE       = "Are you 18 years old or above?"
T_MINDORO   = "Did you graduate from a senior high school in Oriental Mindoro?"
T_COLLEGE   = "Are you currently enrolled in a college program?"
T_STRAND    = "What was your senior high school strand?"
T_GWA       = "What was your general weighted average in senior high school? (60 to 100)"
T_MATH      = "What was your average final grade in Math subjects in senior high school? (60 to 100)"
T_SCI       = "What was your average final grade in Science subjects in senior high school? (60 to 100)"
T_ENGL      = "What was your average final grade in English subjects in senior high school? (60 to 100)"
T_PROGRAM   = "What college program are you currently enrolled in?"
T_OTHER     = "If your program is not in the list, type it here (optional)"
T_SAT       = "How satisfied are you with your current program?"

STRANDS = ["STEM", "ABM", "HUMSS", "GAS", "TVL", "Other"]
OTHER_CHOICE = "Other (not in the list)"

PROGRAMS = {
 G_IT:  ["BS Information Technology", "BS Computer Science", "BS Information Systems"],
 G_ENG: ["BS Civil Engineering", "BS Computer Engineering", "BS Electrical Engineering", "BS Mechanical Engineering",
         "BS Agricultural and Biosystems Engineering", "BS Architecture", "BS Industrial Technology"],
 G_BUS: ["BS Accountancy", "BS Business Administration", "BS Entrepreneurship", "BS Hospitality Management", "BS Tourism Management"],
 G_EDU: ["Bachelor of Elementary Education", "Bachelor of Secondary Education", "Bachelor of Early Childhood Education",
         "Bachelor of Physical Education", "Bachelor of Technical-Vocational Teacher Education", "Bachelor of Technology and Livelihood Education"],
 G_HEA: ["BS Nursing", "BS Medical Technology", "BS Pharmacy", "BS Midwifery", "BS Radiologic Technology", "BS Nutrition and Dietetics"],
 G_SOC: ["BS Criminology", "BS Psychology", "BA Political Science", "BA Communication", "BA English Language", "BS Social Work",
         "Bachelor of Fine Arts", "BS Multimedia Arts"],
 G_NAT: ["BS Agriculture", "BS Agroforestry", "BS Horticulture", "BS Fisheries", "BS Forestry", "BS Environmental Science", "BS Biology"],
}
PROGRAM_TO_GROUP = {p: g for g, ps in PROGRAMS.items() for p in ps}

CONSENT_TEXT = ("This survey is part of a school project by Group 2 that builds CourseMatch OrMin, a tool that suggests college "
 "program groups and nearby schools to senior high school students in Oriental Mindoro. Taking part is voluntary and takes about 8 to 10 minutes. "
 "We will NOT ask for your name, contact details, student number, or school name. Your answers are anonymous, used only for this "
 "project, and reported only as summaries, following the Data Privacy Act of 2012 (Republic Act No. 10173). You may stop at any time. "
 "Questions? Contact: [add your group's email or Messenger here].")


# Fallback for programs typed in as free text ("Other"): keyword -> group. Checked in this order; review the printed list.
PROGRAM_KEYWORDS = [
 (G_ENG, ["engineering", "ece", "architecture", "industrial technology"]),
 (G_IT,  ["information technology", "computer science", "information systems", "bsit", " it "]),
 (G_HEA, ["nursing", "midwifery", "medical tech", "pharmacy", "radiologic", "nutrition", "physical therapy"]),
 (G_EDU, ["education", "teacher", "bsed", "beed"]),
 (G_BUS, ["accountan", "business", "entrepreneur", "hospitality", "tourism"]),
 (G_NAT, ["agricultur", "agroforestry", "forestry", "fisheries", "biology", "environmental", "horticulture"]),
 (G_SOC, ["psych", "public administration", "bpa", "political", "criminolog", "communication", "social work", "fine arts", "multimedia", "english"]),
]
def guess_group(text):
    t = " " + str(text).lower().strip() + " "
    for g, keys in PROGRAM_KEYWORDS:
        if any(k in t for k in keys): return g
    return None
