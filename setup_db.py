import chromadb
import pandas as pd
import os

# 1. SETUP PATHS
current_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(current_dir, "snapshots") 
client = chromadb.PersistentClient(path=db_path)

# 2. CREATE THE COLLECTION
collection = client.get_or_create_collection(name="hires")

def index_csv(file_name, description_format):
    path = os.path.join(current_dir, "snapshots", file_name)
    if not os.path.exists(path):
        print(f"Skipping {file_name}: Not found.")
        return
    
    df = pd.read_csv(path)
    # This maps the columns from your new CSVs into descriptive sentences
    documents = df.apply(lambda x: description_format.format(**x.to_dict()), axis=1).tolist()
    ids = [f"{file_name}_{i}" for i in range(len(documents))]
    
    collection.add(documents=documents, ids=ids)
    print(f"Successfully indexed: {file_name}")

# 3. INDEX THE NEW DATASETS
print("Resetting database with new HR data...")

# HR Metrics (Hiring & Attrition)
index_csv("HR_Metrics.csv", "In {Month}, there were {Hires} hires and {Exits} exits. The attrition rate was {Attrition %}% and average closure time was {Avg Closure Days} days.")

# Leave Data (Absenteeism/Balance)
index_csv("Leave_Data.csv", "Employee {EmployeeID} has a {LeaveType} leave balance of {Balance} days.")

# Employee Master (General Info)
# Make sure these match your CSV headers exactly!
index_csv("Employee_Master.csv", "{Name} (ID: {EmployeeID}) works in {Dept} as a {Role}...")

print("\nSuccess! The chatbot now uses the updated datasets.")