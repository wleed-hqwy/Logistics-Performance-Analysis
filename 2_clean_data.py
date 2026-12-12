import pandas as pd

# 1. قراءة ملف البيانات الخام
df = pd.read_csv("raw_logistics_data.csv")

# 2. استكشاف البيانات ومعرفة وين القيم الفارغة (NaN)
print("--- عدد القيم الفارغة قبل التنظيف ---")
print(df.isnull().sum())

# 3. معالجة القيم الفارغة (Data Imputation)
# نعوض تكلفة الشحن الفارغة بمتوسط تكلفة الشحن (Mean)
mean_cost = df["Shipping_Cost"].mean()
df["Shipping_Cost"] = df["Shipping_Cost"].fillna(round(mean_cost, 2))

# نعوض تقييم العميل الفارغ بالوسيط (Median) عشان التقييمات أرقام صحيحة من 1 إلى 5
median_rating = df["Customer_Rating"].median()
df["Customer_Rating"] = df["Customer_Rating"].fillna(median_rating)

# 4. التأكد إن الجدول نظف بالكامل
print("\n--- عدد القيم الفارغة بعد التنظيف ---")
print(df.isnull().sum())

# 5. حفظ البيانات النظيفة في ملف جديد جاهز لـ Power BI
df.to_csv("clean_logistics_data.csv", index=False)
print("\nتم تنظيف البيانات وحفظها بنجاح باسم: clean_logistics_data.csv ")