# Reflections

## 1b

### השוואת מודלים: Haiku מול Sonnet

שאלה: A class of 28 girls: 3/7 like fractions, and half of the rest like geometry. How many like geometry? Explain step by step.
תשובה נכונה: 8

| | Haiku | Sonnet |
|---|---|---|
| תשובה נכונה? | ✅ 8 | ✅ 8 |
| טוקני פלט | 223 | 296 |
| זמן | 1.25 ש' | 2.21 ש' |
| 1,000 קריאות | 12 סנט | $3.06 |

ההבדל באיכות:
- Haiku פתר נכון, בשלושה שלבים, בעזרת נוסחאות.
- Sonnet פתר כמו מורה: קודם 1/7 (28 ÷ 7 = 4), ואז ×3. בסוף הוסיף בדיקה בדרך אחרת (4/7 ÷ 2 = 2/7, ו-2/7 של 28 זה 8). זה הסבר טוב יותר לתלמידה.

### Was Sonnet worth its price?

לשאלה שיש לה תשובה אחת נכונה, Haiku מספיק ועולה פי 26 פחות. Sonnet שווה את המחיר רק כשאיכות ההסבר חשובה, למשל כשהתשובה מיועדת לתלמידות.

### System prompt: בלי מול עם (Haiku)

System prompt: "You are a warm math teacher for 5th grade girls. Answer in Hebrew, in no more than 3 short sentences, and explain with a short everyday story."

| | בלי system prompt | עם system prompt |
|---|---|---|
| שפה | אנגלית | עברית ✅ |
| סגנון | נוסחאות ושלבים | סיפור: 7 קבוצות של 4 בנות ✅ |
| אורך | 3 שלבים | 2 משפטים ✅ |
| טוקני קלט | 52 | 104: ה-system prompt הכפיל את הקלט |
| טוקני פלט | 220 | 806, למרות שהתשובה קצרה יותר |
| 1,000 קריאות | 12 סנט | 41 סנט, פי 3.6 |

התובנה: התשובה עם ה-system prompt קצרה יותר, אבל יקרה פי 3.6. כנראה יש לזה שתי סיבות:
1. חשיבה נסתרת: המודל היה צריך ליישב בין "step by step" לבין "3 משפטים" ובין "סיפור" לבין "עברית". על החשיבה הזאת משלמים אבל לא רואים אותה.
2. עברית צורכת יותר טוקנים מאנגלית לאותה כמות טקסט.

בניסיון הראשון, עם MAX_TOKENS = 500, התשובה נקטעה באמצע: החשיבה הנסתרת נספרת בתוך התקרה.

### Which change had the biggest effect?

ה-system prompt שינה הכי הרבה. הוא שינה את השפה, את הסגנון ואת האורך, בלי לשנות את השאלה, ושתי התשובות נשארו נכונות.

## 1c

## 2

## Closed vs Open
