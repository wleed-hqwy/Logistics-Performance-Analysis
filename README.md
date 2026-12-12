# Logistics Fleet & Delivery Performance Analysis

An end-to-end data analysis project simulating, cleaning, and visualizing logistics and supply chain operations across major Saudi cities (Riyadh, Jeddah, Dammam, and Abha).

![Dashboard Preview](Screenshot%202026-12-13%20011433.png)

## Tech Stack & Tools
* **Python (NumPy, Pandas):** Synthetic data generation using probability distributions and automated data cleaning by handling missing values via mean and median imputation.
* **Power BI:** Interactive dark mode dashboard featuring KPI cards, distribution charts, and dynamic city slicers.
* **VS Code & GitHub:** Modular code architecture and version control.

## Project Structure
* **1_generate_data.py:** Generates raw shipment data with injected missing values.
* **2_clean_data.py:** Cleans and imputes missing records using Pandas.
* **raw_logistics_data.csv:** Raw dataset before preprocessing.
* **clean_logistics_data.csv:** Cleaned dataset ready for BI reporting.
* **Logistics_Dashboard.pbix:** Power BI interactive dashboard file.
* **dashboard_preview.png:** High-resolution dashboard snapshot.
* **README.md:** Project documentation.

## Key Business Insights
* **Delivery Efficiency:** 66% of total shipments were delivered on time, while 30% experienced delays and 4% were cancelled.
* **Cost Distribution:** Abha recorded the highest total shipping expenditure (~8.6K), whereas Riyadh had the lowest total shipping cost (~5.0K).
* **Transit Time Bottlenecks:** Dammam had the longest average delivery time (4.46 days), while Jeddah achieved the fastest average delivery turnaround (3.69 days).
* **Customer Satisfaction:** Overall customer satisfaction averaged 3.47 out of 5.00 across 100 tracked shipments.

## How to Run
1. Run `python 1_generate_data.py` to generate the raw dataset.
2. Run `python 2_clean_data.py` to clean the dataset and export the processed file.
3. Open `Logistics_Dashboard.pbix` in Power BI Desktop to explore the interactive visuals.

## ملخص المشروع وما تم إنجازه

بعيداً عن تفاصيل الأكواد والملفات البرمجية، يمثل هذا المشروع رحلة عمل كاملة لتحليل أداء شركة شحن وخدمات لوجستية تعمل في أربع مدن رئيسية: الرياض، جدة، الدمام، وأبها.

**الهدف من المشروع**
الهدف الأساسي هو الإجابة على أسئلة تشغيلية تهم أي مدير لوجستيات: كم نسبة الشحنات التي تصل في موعدها؟ أي المدن تكلف الشركة ميزانية شحن أعلى؟ وأين تحدث التأخيرات في التوصيل؟

**خطوات العمل التي نفذتها**
1. **بناء وتجهيز البيانات:** قمت ببناء قاعدة بيانات تحاكي واقع عمليات الشحن لـ 100 شحنة، تتضمن التكلفة، مدة التوصيل بالأيام، حالة التسليم، وتقييم العملاء، مع تعمد وجود بيانات ناقصة لمحاكاة مشاكل البيانات الحقيقية.
2. **المعالجة والتنظيف:** قمت بفحص البيانات ومعالجة القيم المفقودة بطريقة إحصائية دقيقة (باستخدام المتوسط والوسيط) لضمان عدم تشويه النتائج النهائية، ثم استخراج ملف بيانات نظيف وجاهز للتحليل.
3. **التصور البصري وصناعة القرار:** صممت لوحة تحكم تفاعلية في برنامج Power BI بتصميم داكن مريح للعين، تتيح لصاحب القرار استعراض المؤشرات العامة أو الضغط على أي مدينة لمقارنة أدائها بشكل فوري.

**أبرز الاستنتاجات والتوصيات**
* تلتزم الشركة بتسليم 66% من الشحنات في الوقت المحدد، بينما هناك 30% شحنات متأخرة تحتاج إلى مراجعة مسارات التوزيع الخاصة بها.
* مدينة أبها تسجل أعلى تكلفة شحن إجمالية (حوالي 8.6 ألف)، بينما الرياض هي الأقل تكلفة (حوالي 5 آلاف)، مما يفتح المجال لمراجعة عقود النقل والتشغيل في المنطقة الجنوبية.
* مدينة الدمام سجلت أطول متوسط مدة توصيل (4.46 أيام)، في حين كانت جدة الأسرع في التسليم بمتوسط (3.69 أيام).
* متوسط رضا العملاء العام يبلغ 3.47 من 5، وهو مؤشر جيد لكنه يرتبط بشكل مباشر بتقليل نسبة الشحنات المتأخرة لرفعه مستقبلاً.
