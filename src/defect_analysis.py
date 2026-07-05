#['defect_id', 'product_id', 'defect_type', 'defect_date',defect_location', 'severity', 'inspection_method', 'repair_cost']


def defects(data):
    print("number of defects",len(data))
    print(data["defect_date"].value_counts() > 5)
    print(data["defect_location"].value_counts())
    print(data["defect_type"].value_counts())