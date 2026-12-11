Cancer Cell Detection (Image Processing Analysis)
![Blood Smear Image](blood_smear.jpeg)
Project Overview:
This project uses Python and OpenCV to analyze microscopic images of blood smears. The goal is to detect and segment different types of blood cells based on their morphological features (shape, size, and circularity).

Image Analysis (Sample provided):
The provided image (blood_smear.jpg) shows a microscopic view of a blood smear.

Red Blood Cells (RBCs): The numerous, circular, pinkish cells. They have high circularity.

White Blood Cells (WBCs): The larger, purplish cells with distinct nuclei. They have irregular shapes and lower circularity.

How the Algorithm Works:
The Python script uses contour detection. By calculating the Circularity (4 * pi * Area / Perimeter^2) of each cell, the algorithm can distinguish between regular, healthy cells (like RBCs) and irregular, potentially abnormal cells (like WBCs or cancer cells).

Motivation:
I am deeply passionate about Regenerative Medicine and Cancer Research. This project is my first step in bridging my Computer Science background with biological data analysis to eventually aid in early cancer detection.

Disclaimer: Due to hardware limitations (no laptop), this code was written and conceptually validated. It is ready to be run in any Python environment with OpenCV and NumPy.

