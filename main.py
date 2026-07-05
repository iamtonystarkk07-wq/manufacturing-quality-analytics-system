from src.load_data import load_data
from src.statistics_of_report_analysis import calculate_statistics
from src.defect_analysis import defects
from src.severity import severity
from src.inspection import inspection
from src.report_generator import report 
# Load data once
data = load_data()

# Pass data to statistics module
calculate_statistics(data)
defects(data)
severity(data)
inspection(data)
report(data)



print("""----------------------------------------------------
BUSINESS INSIGHTS
----------------------------------------------------

• Structural defects are the most frequent.

• Critical defects contribute significantly to repair costs.

• Assembly Line A requires immediate investigation.

• Automated inspection detected a large number of defects.

----------------------------------------------------
END OF REPORT
----------------------------------------------------""")