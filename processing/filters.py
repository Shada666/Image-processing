import cv2
import numpy as np
import os

def load_image(image_path):
    """تحمل الصورة من المسار"""
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"مش قادر يحمل الصورة: {image_path}")
    return img

def resize_image(img, width=512, height=512):
    """بتغير حجم الصورة"""
    return cv2.resize(img, (width, height))

def to_grayscale(img):
    """بتحول الصورة لأبيض وأسود"""
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def apply_blur(img, kernel_size=5):
    """بتطبق Gaussian Blur لتقليل الضوضاء"""
    return cv2.GaussianBlur(img, (kernel_size, kernel_size), 0)

def detect_edges(img):
    """بتستخرج الحواف باستخدام Canny"""
    # لازم تكون grayscale الأول
    if len(img.shape) == 3:
        img = to_grayscale(img)
    return cv2.Canny(img, threshold1=50, threshold2=150)

def equalize_histogram(img):
    """بتحسن التباين في الصورة"""
    if len(img.shape) == 3:
        img = to_grayscale(img)
    return cv2.equalizeHist(img)

def save_image(img, output_path):
    """بتحفظ الصورة في المسار المحدد"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, img)

def process_single_image(image_path, output_path):
    """
    الـ pipeline كاملة على صورة واحدة
    ده اللي بيستخدمه زميلك Sequential و Parallel
    """
    img = load_image(image_path)
    img = resize_image(img)
    img = apply_blur(img)
    img = equalize_histogram(img)
    edges = detect_edges(img)
    save_image(edges, output_path)