#!/usr/bin/env python3
"""Texturas do canil: feno e areia pisada de picadeiro. uso: extra8.py <int>   (junta em tex.npz)"""
import sys, numpy as np; INT = sys.argv[1]; T = dict(np.load(INT + '/tex.npz')); r = np.random.default_rng(8)
def feno(n=256, k=1500):
    I = np.zeros((n, n, 3)) + [.20, .145, .07]; t = np.linspace(0, 1, 60)
    for q in range(k):
        x, y, a, L = r.uniform(0, n), r.uniform(0, n), r.normal(0, .75) + (np.pi / 2 if r.random() < .16 else 0), r.uniform(18, 62); c = np.array([.66, .50, .24]) * r.uniform(.42, 1.18) * [1, r.uniform(.90, 1.06), r.uniform(.8, 1.15)]
        cv = r.uniform(-7, 7); X = x + np.cos(a) * L * t - np.sin(a) * cv * np.sin(t * 3.14); Y = y + np.sin(a) * L * t + np.cos(a) * cv * np.sin(t * 3.14); i, j = Y.astype(int) % n, X.astype(int) % n; I[i, j] = c; I[(i + 1) % n, j] = c * .62
    return I.reshape(128, 2, 128, 2, 3).mean((1, 3))
from PIL import Image
def pal(c, k=40): im = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).quantize(k, dither=0).convert('RGB'); return np.array(im)
T['canil_feno'] = pal(feno()); np.savez(INT + '/tex.npz', **T); print(T['canil_feno'].shape, len(T))
