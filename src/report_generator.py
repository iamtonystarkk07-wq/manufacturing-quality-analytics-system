
def report(data):


    print("==========REPORT====================")
    print("Total number of defects",len(data))
    print("The average repair cost is",data["repair_cost"].mean())
    print("The severity",data["severity"].value_counts())
    print("The most common defect is")
    print("Most Common Defect :", data["defect_type"].mode()[0])
    print( )
    print(data["severity"].value_counts())




