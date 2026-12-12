import numpy as np
import pandas as pd

# تثبيت النتائج للحصول على نفس البيانات عند كل تشغيل
np.random.seed(42)

# عدد السجلات (الشحنات)
n_rows = 100

shipment_ids = [f"SHP-{1000 + i}" for i in range(n_rows)]
cities = np.random.choice(["Riyadh", "Jeddah", "Dammam", "Abha"], size=n_rows)
delivery_status = np.random.choice(
    ["On Time", "Delayed", "Cancelled"], size=n_rows, p=[0.7, 0.25, 0.05]
)
shipping_cost = np.round(np.random.uniform(50, 500, size=n_rows), 2)
delivery_time_days = np.random.randint(1, 8, size=n_rows)
customer_rating = np.random.choice([1, 2, 3, 4, 5], size=n_rows, p=[0.1, 0.1, 0.2, 0.3, 0.3])

# إنشاء DataFrame
df = pd.DataFrame(
    {
        "Shipment_ID": shipment_ids,
        "City": cities,
        "Delivery_Status": delivery_status,
        "Shipping_Cost": shipping_cost,
        "Delivery_Time_Days": delivery_time_days,
        "Customer_Rating": customer_rating,
    }
)

# حقن بعض القيم المفقودة عمداً (NaN) لغرض التدرب على تنظيف البيانات
df.loc[np.random.choice(df.index, 5), "Shipping_Cost"] = np.nan
df.loc[np.random.choice(df.index, 3), "Customer_Rating"] = np.nan

# حفظ البيانات الخام في ملف CSV
df.to_csv("raw_logistics_data.csv", index=False)
print("تم توليد ملف البيانات الخام بنجاح باسم: raw_logistics_data.csv")