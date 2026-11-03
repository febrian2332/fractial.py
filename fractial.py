

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap


def hitung_mandelbrot(lebar, tinggi, x_min, x_max, y_min, y_max, max_iter):

    x = np.linspace(x_min, x_max, lebar)
    y = np.linspace(y_min, y_max, tinggi)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y

    Z = np.zeros_like(C)
    hasil = np.zeros(C.shape, dtype=int)
    mask = np.ones(C.shape, dtype=bool)

    for i in range(max_iter):
        Z[mask] = Z[mask] ** 2 + C[mask]
        diverged = np.abs(Z) > 2
        baru_diverged = diverged & mask
        hasil[baru_diverged] = i
        mask[baru_diverged] = False

    hasil[mask] = max_iter
    return hasil


def buat_colormap_keren():
  
    warna = [
        (0.00, "#000428"),
        (0.15, "#004e92"),
        (0.35, "#7b2ff7"),
        (0.55, "#f107a3"),
        (0.75, "#ff6a00"),
        (1.00, "#ffe700"),
    ]
    return LinearSegmentedColormap.from_list("neon_fraktal", warna)


def gambar_mandelbrot(pusat_x=-0.5, pusat_y=0.0, lebar_area=3.0,
                       resolusi=900, max_iter=300, judul="Himpunan Mandelbrot"):
    aspek = 4 / 3
    x_min = pusat_x - lebar_area / 2
    x_max = pusat_x + lebar_area / 2
    tinggi_area = lebar_area / aspek
    y_min = pusat_y - tinggi_area / 2
    y_max = pusat_y + tinggi_area / 2

    data = hitung_mandelbrot(resolusi, int(resolusi / aspek),
                              x_min, x_max, y_min, y_max, max_iter)

    # Efek smooth coloring biar transisi warnanya lebih halus
    data_halus = np.sqrt(data / data.max())

    plt.figure(figsize=(12, 9), facecolor="black")
    plt.imshow(data_halus, cmap=buat_colormap_keren(),
               extent=[x_min, x_max, y_min, y_max], origin="lower")
    plt.axis("off")
    plt.title(judul, color="white", fontsize=18, fontweight="bold", pad=20)
    plt.tight_layout()
    plt.savefig("mandelbrot.png", dpi=150, facecolor="black", bbox_inches="tight")
    print("Selesai! Gambar disimpan sebagai 'mandelbrot.png'")
    plt.show()


if __name__ == "__main__":
    gambar_mandelbrot()
