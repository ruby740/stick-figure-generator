import cv2
import numpy as np
import os
from datetime import datetime


def ensure_odd(value):
    """确保卷积核为奇数"""
    if value <= 0:
        return 3
    return value if value % 2 == 1 else value - 1


def pencil_sketch(img, intensity):
    """铅笔素描风格"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0 + intensity * 0.2, tileGridSize=(8, 8))
    gray = clahe.apply(gray)

    texture = np.random.randint(180, 255, gray.shape, dtype=np.uint8)
    blur_k = ensure_odd(intensity * 2)
    texture = cv2.GaussianBlur(texture, (blur_k, blur_k), 0)
    sketch = cv2.multiply(gray, texture, scale=1 / 255)
    sketch = cv2.convertScaleAbs(sketch, alpha=1.2 + intensity * 0.1, beta=-20)

    return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)


def contour_sketch(img, intensity):
    """轮廓提取风格"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    med = np.median(gray)
    sigma = 0.33
    lower = int(max(0, (1.0 - sigma) * med))
    upper = int(min(255, (1.0 + sigma) * med))

    edges = cv2.Canny(gray, lower, upper)

    kernel_size = ensure_odd(intensity + 3)
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

    thickness = ensure_odd(intensity)
    edges = cv2.dilate(edges, np.ones((thickness, thickness), np.uint8), iterations=1)

    return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)


def line_sketch(img, intensity):
    """线条画风格"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    k1 = ensure_odd(intensity * 2)
    k2 = ensure_odd(intensity * 4)

    blur1 = cv2.GaussianBlur(gray, (k1, k1), 0.5)
    blur2 = cv2.GaussianBlur(gray, (k2, k2), 1.0)
    dog = blur1 - 0.98 * blur2

    thresh = 0.08 * np.std(dog) * (10 - intensity)
    lines = np.where(dog > thresh, 255, 0).astype(np.uint8)

    noise = np.random.randint(0, 30, lines.shape, dtype=np.uint8)
    lines = cv2.subtract(lines, noise)

    return cv2.cvtColor(255 - lines, cv2.COLOR_GRAY2BGR)


def cartoon_sketch(img, intensity):
    """卡通简化风格（使用均值漂移滤波）"""
    # 颜色量化
    num_colors = max(3, 8 - intensity // 2)
    data = np.float32(img).reshape((-1, 3))
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
    _, labels, centers = cv2.kmeans(data, num_colors, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    quantized = centers[labels.flatten()].reshape(img.shape).astype(np.uint8)

    # 均值漂移滤波
    sp = max(5, 20 - intensity)  # 空间窗口半径
    sr = 30 + intensity * 3  # 颜色窗口半径

    result = cv2.pyrMeanShiftFiltering(quantized, sp, sr, maxLevel=2)

    return result


def generate_sketch(image_path, style='sketch', intensity=5):
    """主调度函数"""
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("无法读取图片，请检查文件路径")

    h, w = img.shape[:2]
    if max(h, w) > 1000:
        img = cv2.resize(img, (0, 0), fx=1000 / max(h, w), fy=1000 / max(h, w), interpolation=cv2.INTER_AREA)

    if style == 'sketch':
        result = pencil_sketch(img, intensity)
    elif style == 'contour':
        result = contour_sketch(img, intensity)
    elif style == 'line':
        result = line_sketch(img, intensity)
    elif style == 'cartoon':
        result = cartoon_sketch(img, intensity)
    else:
        result = pencil_sketch(img, intensity)

    os.makedirs('static/results', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"sketch_{style}_{timestamp}.png"
    output_path = os.path.join('static/results', filename)
    cv2.imwrite(output_path, result)

    return output_path