import pandas as pd

def load_data():
    data = pd.read_csv(r"C:\Users\Acer\Desktop\manufacturing-quality-analytics-system\data\defects_data.csv")
    return data



# import pandas as pd
# data = pd.read_csv(r"C:\Users\Acer\Desktop\manufacturing-quality-analytics-system\data\defects_data.csv")

# print(data.describe)
# print(data.shape)

# print(data.columns)

# print(len(data))
# print(data["severity"].value_counts())
# print(data["severity"].value_counts().idxmax())

# print(data["defect_type"].value_counts())

# print(data["defect_type"].value_counts())
# print(data["defect_type"].value_counts().idxmin())