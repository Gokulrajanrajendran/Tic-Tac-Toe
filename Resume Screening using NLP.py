import PyPDF2 
import re 
import string 
import pandas as pd 
import matplotlib.pyplot as plt 
 
pdf_path = "Roberto Salazar - Resume.pdf"
text = "" 
with open(pdf_path, "rb") as pdf_file: 
    reader = PyPDF2.PdfReader(pdf_file) 
    for page in reader.pages: 
        text += page.extract_text() or "" 
 
text = text.lower() 
text = re.sub(r"\d+", "", text)  # remove numbers 
text = text.translate(str.maketrans("", "", string.punctuation))   
 
terms = { 
    "Quality/Six Sigma": [ 
        "black belt", "capability analysis", "control charts", "doe", "dmaic", 
        "fishbone", "gage r&r", "green belt", "ishikawa", "iso", "kaizen", "kpi", 
        "lean", "metrics", "pdsa", "performance improvement", "process improvement", 
        "quality", "root cause", "six sigma", "stability analysis", "statistical analysis", 
        "tqm" 
    ], 
 
    "Operations management": [ 
        "automation", "bottleneck", "constraints", "cycle time", "efficiency", "fmea", 
        "machinery", "maintenance", "manufacture", "line balancing", "oee", "operations", 
        "operations research", "optimization", "overall equipment effectiveness", "pfmea", 
        "process", "process mapping", "production", "resources", "safety", "stoppage", 
        "value stream mapping", "utilization" 
    ], 
 
    "Supply chain": [ 
        "abc analysis", "apics", "customer", "customs", "delivery", "distribution", 
        "eoq", "epq", "fleet", "forecast", "inventory", "logistics", "materials", 
        "outsourcing", "procurement", "reorder point", "routing", "safety stock", 
        "scheduling", "shipping", "stock", "suppliers", "third party logistics", 
     "transport", "transportation", "traffic", "supply chain", "vendor", 
        "warehouse", "wip", "work in progress" 
    ], 
 
    "Project management": [ 
        "administration", "agile", "budget", "cost", "direction", "feasibility analysis", 
        "finance", "kanban", "leader", "leadership", "management", "milestones", 
        "planning", "pmi", "pmp", "problem", "project", "risk", "schedule", "scrum", 
        "stakeholders" 
    ], 
 
    "Data analytics": [ 
        "analytics", "api", "aws", "big data", "business intelligence", "clustering", 
        "code", "coding", "data", "database", "data mining", "data science", 
        "deep learning", "hadoop", "hypothesis test", "iot", "internet", "machine learning", 
        "modeling", "nosql", "nlp", "predictive", "programming", "python", "r", 
        "sql", "tableau", "text mining", "visualization" 
    ], 
 
    "Healthcare": [ 
        "adverse events", "care", "clinic", "cphq", "ergonomics", "healthcare", 
        "health care", "health", "hospital", "human factors", "medical", "near misses", 
        "patient", "reporting system" 
    ] 
} 
 
scores = {} 
for area, keywords in terms.items(): 
    count = sum(word in text for word in keywords) 
    scores[area] = count 
summary = pd.DataFrame(list(scores.items()), columns=["Area", "Score"]).sort_values( 
    by="Score", ascending=False 
) 
print(summary) 
plt.figure(figsize=(8, 8)) 
plt.pie( 
    summary["Score"], 
    labels=summary["Area"], 
    explode=(0.1, 0, 0, 0, 0, 0), 
    autopct="%1.0f%%", 
    shadow=True, 
    startangle=90, 
) 
plt.title("Industrial Engineering Candidate - Resume Decomposition by Areas") 
plt.axis("equal") 
plt.show() 
plt.savefig("resume_screening_results.png") 