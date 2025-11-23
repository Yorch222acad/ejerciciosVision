import cv2
import numpy as np
import heapq
from collections import Counter
import matplotlib.pyplot as plt
from itertools import count

class Node:
    def __init__(self, freq, symbol=None, left=None, right=None):
        self.freq = freq
        self.symbol = symbol
        self.left = left
        self.right = right

def build_huffman(freqs):
    if not freqs:
        return None
    heap = []
    ctr = count()
    for sym, f in freqs.items():
        heapq.heappush(heap, (f, next(ctr), Node(f, sym)))
    while len(heap) > 1:
        f1,_,n1 = heapq.heappop(heap)
        f2,_,n2 = heapq.heappop(heap)
        merged = Node(f1+f2, None, n1, n2)
        heapq.heappush(heap, (merged.freq, next(ctr), merged))
    return heap[0][2]

def generate_codes(node, prefix="", codebook=None):
    if codebook is None:
        codebook = {}
    # hoja
    if node.left is None and node.right is None and node.symbol is not None:
        codebook[node.symbol] = prefix or "0"  # caso single-symbol
        return codebook
    if node.left:
        generate_codes(node.left, prefix + "0", codebook)
    if node.right:
        generate_codes(node.right, prefix + "1", codebook)
    return codebook

# Cargar imagen en escala de grises
img = cv2.imread("ImgOriginales/Lenna.png", cv2.IMREAD_GRAYSCALE)

# Histograma
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.hist(img.ravel(), bins=256, range=[0, 256])
plt.title("Original")
plt.show()

# Contar frecuencias de píxeles
vals, counts = np.unique(img, return_counts=True)
probs = counts / counts.sum()

# Imprime entropía de Shannon
H = -np.sum(probs * np.log2(probs))
print(f"Entropía: {H:.2f} bits/pixel")

#===================================================

pixels = img.flatten()
freqs = Counter(pixels)

root = build_huffman(freqs)
codes = generate_codes(root)

encoded = "".join(codes[p] for p in pixels)
bit_length = len(encoded)


original_bits = img.size * 8
print("original bits:", original_bits)
print("huffman bits:", bit_length, "ratio:", original_bits / bit_length if bit_length else float('inf'))

# decoding usando el árbol (más eficiente)
decoded = []
node = root

# fallback clásico con buffer si no hay bitarray
decoding_map = {v: k for k, v in codes.items()}
buffer = ""
for bit in encoded:
    buffer += bit
    if buffer in decoding_map:
        decoded.append(decoding_map[buffer])
        buffer = ""


decoded_img = np.array(decoded, dtype=np.uint8).reshape(img.shape)
print("Reconstrucción exacta:", np.array_equal(img, decoded_img))