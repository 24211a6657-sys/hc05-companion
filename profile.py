"""Report process RAM and median latency for the current pipeline."""
import os
import statistics
import time
import psutil
from app.pipeline import answer
from app.retrieval import Index

idx = Index()
qs = ["ORS kaise banaye", "pregnant lady bleeding", "fever ki dawai ka dose", "immunisation visit"] * 25
lat = []
for q in qs:
    t = time.perf_counter()
    answer(q, idx)
    lat.append(time.perf_counter() - t)
rss = psutil.Process(os.getpid()).memory_info().rss / 1e6
print(f"Queries: {len(qs)} | median latency: {1000*statistics.median(lat):.2f} ms | RAM now: {rss:.0f} MB")
print("Note: rule gate + BM25 only. No embedding model or LLM yet.")
