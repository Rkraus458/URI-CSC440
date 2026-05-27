import time
import random
from PIL import Image
import resizeable_image

def make_image(width, height, path):
    img = Image.new("RGB", (width, height))
    pixels = [(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)) for _ in range(width * height)]
    img.putdata(pixels)
    img.save(path)

def time_seam(path, dp):
    img = resizeable_image.ResizeableImage(path)
    start = time.time()
    img.best_seam(dp=dp)
    return time.time() - start

# naive -- tiny images only
naive_sizes = [4, 5, 6, 7, 8, 9, 10, 11, 12]
naive_times = []
for s in naive_sizes:
    make_image(s, s, "temp.png")
    t = time_seam("temp.png", dp=False)
    naive_times.append(t)
    print(f"naive {s}x{s}: {t:.4f}s")

# dp -- much larger images
dp_sizes = [10, 50, 100, 200, 400, 600, 800, 1000]
dp_times = []
for s in dp_sizes:
    make_image(s, s, "temp.png")
    t = time_seam("temp.png", dp=True)
    dp_times.append(t)
    print(f"dp {s}x{s}: {t:.4f}s")

print("\nnaive_sizes =", naive_sizes)
print("naive_times =", naive_times)
print("dp_sizes =", dp_sizes)
print("dp_times =", dp_times)