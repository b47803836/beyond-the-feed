# Beyond the Feed

## What Makes Instagram Content More Engaging?

An interactive data-storytelling project that explores which Instagram post formats and content strategies are associated with stronger audience interaction.

> **Live demo:** After enabling GitHub Pages, add the dashboard link here:  
> `https://YOUR-USERNAME.github.io/beyond-the-feed/`

## Project idea | فكرة المشروع

The project helps social-media and creative teams decide which content to prioritize. It compares post formats, content categories, caption length and publishing activity using real Instagram data.

يهدف المشروع إلى مساعدة فرق المحتوى في معرفة أنواع منشورات إنستغرام وفئات المحتوى المرتبطة بتفاعل أعلى، وتحويل النتائج إلى توصيات عملية قابلة للتطبيق.

## Dataset

- **1,681 Instagram posts**
- **120 academic library profiles**
- Publication period in the file: **8 October–8 November 2023**
- Variables include publication date, caption, profile, interaction rate, post link, post type and content category.
- Source: [Instagram Posts from Academic Libraries Profiles — Zenodo](https://zenodo.org/records/11102526)

## Key findings

1. **Carousel leads typical engagement.** Median interaction is 1.57% for Carousel, 1.38% for Reel and 0.71% for Single Image.
2. **Showing events performs better than announcing them.** Photos/videos from library events have a 46.6% high-engagement share, compared with 10.7% for event-information posts.
3. **Caption length is not a meaningful engagement driver.** Its correlation with interaction is only 0.04.
4. **Use the median for fair comparisons.** A few viral posts raise the mean, so median interaction better represents a typical post.

## Dashboard features

- Filters for post type and content category
- KPI cards for post count, mean, median and high-engagement share
- Post-format comparison
- Content-category ranking
- Caption-length scatter plot
- Daily publishing activity
- Top-performing post table
- Responsive design for desktop and mobile

## Repository structure

```text
beyond-the-feed/
├── index.html                         # Interactive GitHub Pages dashboard
├── data.js                            # Browser-ready cleaned dashboard data
├── data/
│   └── instagram_posts.xlsx           # Original dataset
├── notebooks/
│   └── Beyond_the_Feed_Instagram.ipynb
├── scripts/
│   ├── analysis.py                    # Reproduces core findings
│   └── export_dashboard_data.py       # Rebuilds data.js
├── requirements.txt
└── README.md
```

## Run the dashboard

No installation is required for the demo. Open `index.html` in a browser. For the full published experience, enable GitHub Pages using the steps below.

## Reproduce the analysis

```bash
pip install -r requirements.txt
python scripts/analysis.py
python scripts/export_dashboard_data.py
```

The analysis notebook can also be opened directly in Google Colab.

## Publish with GitHub Pages

1. Create a **public** GitHub repository named `beyond-the-feed`.
2. Upload all files and folders from this project.
3. Open **Settings → Pages**.
4. Under **Build and deployment**, select **Deploy from a branch**.
5. Choose branch **main** and folder **/ (root)**, then press **Save**.
6. Wait a few minutes. GitHub will show a URL similar to:  
   `https://YOUR-USERNAME.github.io/beyond-the-feed/`
7. Replace the placeholder Live demo link at the top of this README.

## Presentation summary | ملخص العرض

> حللت 1,681 منشورًا من 120 حساب مكتبة أكاديمية لمعرفة ما الذي يرفع التفاعل في إنستغرام. قارنت نوع المنشور وفئة المحتوى وطول النص. أظهرت النتائج أن الكاروسيل يحقق أعلى وسيط تفاعل، وأن الصور والفيديوهات الحقيقية من الفعاليات تتفوق بوضوح على منشورات الإعلان عن الفعاليات. كما أن طول الكابشن لا يرتبط بالتفاعل إلا بشكل ضعيف جدًا. لذلك أوصي بالتركيز على السرد البصري، والكاروسيل، وتوثيق الفعاليات بدل الاكتفاء بالإعلانات النصية.

## Limitations

- The dataset covers approximately one month, so it should not be used to infer annual seasonality.
- Interaction rate indicates association, not proof that a format directly causes higher engagement.
- The dataset represents academic-library profiles and may not generalize to every Instagram sector.

## Credits

Dataset creators: Ioannis C. Drivas and Eftichia Vraimaki. Dataset used for educational data-visualization purposes.
