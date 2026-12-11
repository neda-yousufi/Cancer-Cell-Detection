import cv2
import numpy as np
import matplotlib.pyplot as plt

def detect_cells(image_path):
    # خواندن تصویر
    image = cv2.imread(image_path)
    if image is None:
        print("خطا: تصویر پیدا نشد.")
        return

    # تبدیل به خاکستری
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # نرم کردن تصویر برای حذف نویزهای ریز
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # آستانه‌گذاری (Thresholding) برای جدا کردن سلول‌ها از پس‌زمینه
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # پیدا کردن کانتورها (مرزهای سلول‌ها)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    output_image = image.copy()
    
    abnormal_count = 0
    for contour in contours:
        area = cv2.contourArea(contour)
        
        # فیلتر کردن نویزهای خیلی کوچک
        if area > 100: 
            perimeter = cv2.arcLength(contour, True)
            if perimeter == 0:
                continue
            
            # محاسبه گردی (Circularity)
            circularity = 4 * np.pi * (area / (perimeter * perimeter))
            
            # اگر گردی کم بود (یعنی سلول شکل نامنظمی داره) - مثل گلبول سفید
            if circularity < 0.65:
                abnormal_count += 1
                x, y, w, h = cv2.boundingRect(contour)
                # کشیدن کادر قرمز دور سلول غیرعادی
                cv2.rectangle(output_image, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.putText(output_image, "Abnormal", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)

    # نمایش نتیجه
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.title("Original Image")
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.title(f"Detected Abnormal Cells: {abnormal_count}")
    plt.imshow(cv2.cvtColor(output_image, cv2.COLOR_BGR2RGB))
    plt.axis('off')

    plt.show()

# --- اجرای برنامه ---
# image_path = "blood_smear.jpg"
# detect_cells(image_path)
