# Import Pandas
import pandas as pd

# Read Row Format Data
file = pd.read_csv("../Files/sales_data.csv")

# Sales File  Copy To The Project Folder
    # cp = file.to_csv("Sales_Data.csv", index=False)
    # if cp == None :
    #     print("Data Copy Success Full...!")
    # else:
    #     print("Not Copy...!")
    
    
# Sales_Data file Read In The Main Project
data = pd.read_csv("Sales_Data.csv")

# Remove The NaN Aur Empty Rows
df = data.dropna()

# Remove The Duplicate Records
df.drop_duplicates(inplace=True)

# Add All Clean Data As The New File
newFile = df.to_csv("Final_Sales_Data.csv", index=False)

if newFile == None:
    print("Create Success Full..!")
else:
    print("Something went wrong..!")
    
# Conform The All Data Is Unique And Format
CDD = df.duplicated()
print(CDD.to_string())



