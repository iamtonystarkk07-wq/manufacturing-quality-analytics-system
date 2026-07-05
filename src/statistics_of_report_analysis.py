def calculate_statistics(data):
    print("----- Statistics -----")
    print("Mean:", data["repair_cost"].mean())
    print("Median:", data["repair_cost"].median())
    print("Maximum:", data["repair_cost"].max())
    print("Minimum:", data["repair_cost"].min())
    print("Standard Deviation:", data["repair_cost"].std())
    print("Variance:", data["repair_cost"].var())