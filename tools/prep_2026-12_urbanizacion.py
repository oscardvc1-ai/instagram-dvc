"""Copias limpias de las fotos de Oscar (24-12-2026): borra los números de casa de los mojones.
Uso: python3 tools/prep_2026-12_urbanizacion.py <carpeta_subidas> <carpeta_salida>"""
import sys
import cv2
import numpy as np
U, O = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
NUMS = {
    "c955f407": [(137, 804), (598, 820), (990, 831), (1462, 851)],  # urbanización con camino de traviesas
    "0a927d57": [(158, 851), (630, 885), (866, 899)],               # urbanización con farolas
}
for f, pts in NUMS.items():
    im = cv2.imread(U + f + "-image.jpg")
    for x, y in pts:
        # cara blanca del mojón: se rellena el número con el blanco de alrededor
        win = im[y - 9:y + 9, x - 8:x + 8].reshape(-1, 3)
        lum = win.sum(1)
        white = np.median(win[lum >= np.percentile(lum, 75)], 0)
        patch = np.tile(white, (18, 16, 1)).astype(np.float32)
        patch += np.random.default_rng(0).normal(0, 2, patch.shape)
        im[y - 9:y + 9, x - 8:x + 8] = np.clip(patch, 0, 255).astype(np.uint8)
        r = im[y - 12:y + 12, x - 11:x + 11]
        im[y - 12:y + 12, x - 11:x + 11] = cv2.GaussianBlur(r, (5, 5), 0)
    cv2.imwrite(O + f + ".jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 96])
