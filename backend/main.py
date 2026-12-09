import time
from typing import List
import cv2
import numpy as np
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="OMR Vision Engine - SMK Karya Bhakti Brebes", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEFAULT_KEY = "BDCDCBEAEBCDDDABCCDBECDDBBBBACBCDCBACCBABCCBBBCBBC"
OPTS = ["A", "B", "C", "D", "E"]

REL_COLS = np.array([
    0.0000, 0.0571, 0.1142, 0.1713, 0.2284,
    0.3855, 0.4426, 0.4997, 0.5568, 0.6139,
    0.7716, 0.8287, 0.8858, 0.9429, 1.0000,
], dtype=np.float32)

LETTER_DIAG_PRIOR = {"A": 4.5, "B": 1.2, "C": 1.5, "D": 1.2, "E": 0.8}


def build_diagonal_kernels(size: int = 11):
    k_main = np.zeros((size, size), dtype=np.float32)
    k_anti = np.zeros((size, size), dtype=np.float32)
    for i in range(size):
        k_main[i, i] = 1.0
        k_anti[i, size - 1 - i] = 1.0
        if i + 1 < size:
            k_main[i, i + 1] = 0.5
            k_anti[i, size - 2 - i] = 0.5
    return k_main / k_main.sum(), k_anti / k_anti.sum()


K_MAIN, K_ANTI = build_diagonal_kernels(11)


def preprocess_image(img_bgr: np.ndarray, max_dim: int = 1400):
    h, w = img_bgr.shape[:2]
    if max(h, w) > max_dim:
        scale = max_dim / float(max(h, w))
        w, h = int(round(w * scale)), int(round(h * scale))
        img_bgr = cv2.resize(img_bgr, (w, h), interpolation=cv2.INTER_AREA)

    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8))
    norm = clahe.apply(gray)

    block = max(25, (int(w * 0.025) | 1))
    binary = cv2.adaptiveThreshold(
        norm, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, block, 11
    )
    return img_bgr, gray, binary


def locate_sheet_quad(binary: np.ndarray) -> np.ndarray:
    h, w = binary.shape
    bin01 = (binary > 0).astype(np.float32)

    horiz_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (max(40, int(w * 0.30)), 1))
    horiz_lines = cv2.morphologyEx(binary, cv2.MORPH_OPEN, horiz_kernel)
    h_prof = horiz_lines.sum(axis=1) / 255.0

    top_band = h_prof[int(h * 0.16):int(h * 0.32)]
    bot_band = h_prof[int(h * 0.85):int(h * 0.97)]

    y_header = (int(h * 0.16) + int(np.argmax(top_band))) if top_band.max() > w * 0.25 else int(h * 0.235)
    y_footer = (int(h * 0.85) + int(np.argmax(bot_band))) if bot_band.max() > w * 0.25 else int(h * 0.915)
    span_anchor = max(100, y_footer - y_header)

    row_prof = bin01[:, int(w * 0.13):int(w * 0.65)].sum(axis=1)
    best_y1 = y_header + span_anchor * 0.098
    best_y2 = y_header + span_anchor * 0.948
    best_y_score = -1.0

    for y1 in range(int(best_y1 - span_anchor * 0.05), int(best_y1 + span_anchor * 0.05), 2):
        for y2 in range(int(best_y2 - span_anchor * 0.05), int(best_y2 + span_anchor * 0.05), 2):
            span = y2 - y1
            if span < h * 0.48 or span > h * 0.66:
                continue
            ys = np.rint(np.linspace(y1, y2, 20)).astype(int)
            if ys[0] < 1 or ys[-1] >= h - 1:
                continue
            score = float((row_prof[ys - 1] + 1.5 * row_prof[ys] + row_prof[ys + 1]).sum())
            if score > best_y_score:
                best_y_score = score
                best_y1, best_y2 = float(y1), float(y2)

    best_tilt, best_tilt_score = 0.0, -1.0
    mid_x = int(w * 0.52)
    for tilt in range(-20, 21, 2):
        sc = 0.0
        for r in range(20):
            yc = best_y1 + (r / 19.0) * (best_y2 - best_y1)
            yl = int(round(yc - tilt * 0.5))
            yr = int(round(yc + tilt * 0.5))
            if 0 <= yl < h:
                sc += float(bin01[yl, int(w * 0.13):mid_x].sum())
            if 0 <= yr < h and r < 10:
                sc += float(bin01[yr, mid_x:int(w * 0.95)].sum())
        if sc > best_tilt_score:
            best_tilt_score = sc
            best_tilt = float(tilt)

    y_top10 = max(0, int(best_y1 - 10))
    y_bot10 = min(h - 1, int(best_y1 + (best_y2 - best_y1) * 0.50))
    col_prof = bin01[y_top10:y_bot10, :].sum(axis=0)

    best_x1, best_x2, best_x_score = w * 0.145, w * 0.925, -1.0
    for x1 in range(int(w * 0.11), int(w * 0.20), 2):
        for x2 in range(int(w * 0.87), int(w * 0.96), 2):
            span = x2 - x1
            if span < w * 0.70 or span > w * 0.85:
                continue
            xs = np.rint(x1 + REL_COLS * span).astype(int)
            if xs[0] < 1 or xs[-1] >= w - 1:
                continue
            score = float((col_prof[xs - 1] + 1.5 * col_prof[xs] + col_prof[xs + 1]).sum())
            if x2 + 16 < w:
                score -= float(col_prof[x2 + 16]) * 1.2
            if score > best_x_score:
                best_x_score = score
                best_x1, best_x2 = float(x1), float(x2)

    return np.array([
        [best_x1, best_y1 - best_tilt * 0.5],
        [best_x2, best_y1 + best_tilt * 0.5],
        [best_x2, best_y2 + best_tilt * 0.5],
        [best_x1, best_y2 - best_tilt * 0.5],
    ], dtype=np.float32)


def warp_canonical(binary: np.ndarray, quad: np.ndarray):
    CW, CH, pad = 1200, 1000, 32
    dst = np.array([
        [pad, pad],
        [CW - pad, pad],
        [CW - pad, CH - pad],
        [pad, CH - pad],
    ], dtype=np.float32)
    M = cv2.getPerspectiveTransform(quad, dst)
    warped = cv2.warpPerspective(binary, M, (CW, CH), flags=cv2.INTER_NEAREST)
    return warped, M


def classify_50_questions(warped: np.ndarray, sensitivity: float = 1.0):
    CW, CH, pad = 1200, 1000, 32
    inner_w, inner_h = CW - 2 * pad, CH - 2 * pad
    bin01 = (warped > 0).astype(np.float32)

    resp_main = cv2.filter2D(bin01, -1, K_MAIN)
    resp_anti = cv2.filter2D(bin01, -1, K_ANTI)
    diag_map = np.maximum(resp_main, resp_anti) + 0.45 * np.minimum(resp_main, resp_anti)

    nom_x = pad + REL_COLS * inner_w
    nom_y = np.linspace(pad, pad + inner_h, 20)

    snap_x = nom_x.copy()
    for c_idx, nx in enumerate(nom_x):
        max_r = 10 if c_idx >= 10 else 20
        best_x, best_s = nx, -1.0
        for dx in range(-16, 17):
            x = int(round(nx + dx))
            if x < 10 or x >= CW - 10:
                continue
            s = 0.0
            for r in range(max_r):
                y0 = int(round(nom_y[r]))
                s += float(bin01[max(0, y0 - 8):min(CH, y0 + 9), x - 1:x + 2].sum())
            if s > best_s:
                best_s, best_x = s, nx + dx
        snap_x[c_idx] = best_x

    snap_y = nom_y.copy()
    for r_idx, ny in enumerate(nom_y):
        max_c = 10 if r_idx >= 10 else 15
        best_y, best_s = ny, -1.0
        for dy in range(-14, 15):
            y = int(round(ny + dy))
            if y < 10 or y >= CH - 10:
                continue
            s = 0.0
            for c in range(max_c):
                x0 = int(round(snap_x[c]))
                s += float(bin01[y - 1:y + 2, max(0, x0 - 7):min(CW, x0 + 8)].sum())
            if s > best_s:
                best_s, best_y = s, ny + dy
        snap_y[r_idx] = best_y

    answers = []
    details = []
    thresh = 16.5 / max(0.5, sensitivity)

    for q in range(50):
        col_grp = q // 20
        row_idx = q % 20
        cy = int(round(snap_y[row_idx]))

        cell_stats = []
        for o in range(5):
            opt = OPTS[o]
            cx = int(round(snap_x[col_grp * 5 + o]))
            y1, y2 = max(0, cy - 17), min(CH, cy + 18)
            x1, x2 = max(0, cx - 18), min(CW, cx + 19)

            patch_bin = bin01[y1:y2, x1:x2]
            patch_diag = diag_map[y1:y2, x1:x2]

            ink_pixels = float(patch_bin.sum())
            diag_energy = max(0.0, float((patch_diag * patch_bin).sum()) - LETTER_DIAG_PRIOR[opt])

            cell_stats.append({
                "opt": opt,
                "cx": cx,
                "cy": cy,
                "ink": ink_pixels,
                "diag": diag_energy,
            })

        base_ink = sorted(c["ink"] for c in cell_stats)[1]
        base_diag = sorted(c["diag"] for c in cell_stats)[1]

        candidates = []
        ralat_opts = []
        for c in cell_stats:
            if c["ink"] < 14:
                continue
            if c["ink"] > 440:
                ralat_opts.append(c["opt"])
                continue

            ex_ink = max(0.0, c["ink"] - base_ink)
            ex_diag = max(0.0, c["diag"] - base_diag)
            score = ex_diag * 1.65 + ex_ink * 0.28

            if score >= thresh and ex_diag >= 5.5:
                candidates.append((score, c["opt"]))

        candidates.sort(reverse=True)
        chosen, status = "", "KOSONG"
        if len(candidates) == 1:
            chosen, status = candidates[0][1], "VALID"
        elif len(candidates) >= 2:
            if candidates[0][0] > candidates[1][0] * 1.65 and candidates[1][0] < thresh * 1.25:
                chosen, status = candidates[0][1], "VALID"
            else:
                status = "GANDA"

        answers.append(chosen)
        details.append({
            "nomor": q + 1,
            "jawaban": chosen,
            "status": status,
            "ralat": ralat_opts,
            "confidence": round(min(99.9, (candidates[0][0] / thresh) * 65.0), 1) if candidates else 0.0,
        })

    return answers, details


@app.get("/health")
def health():
    return {"status": "ok", "engine": "OpenCV CLAHE + Homography + Directional Diagonal Kernel"}


@app.post("/api/scan")
async def scan_single_sheet(
    file: UploadFile = File(...),
    answer_key: str = Form(DEFAULT_KEY),
    scale: float = Form(100.0),
    sensitivity: float = Form(1.0),
):
    t0 = time.perf_counter()
    raw = await file.read()
    arr = np.frombuffer(raw, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise HTTPException(status_code=400, detail="File gambar tidak valid.")

    img_bgr, gray, binary = preprocess_image(img)
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    quad = locate_sheet_quad(binary)
    warped, _ = warp_canonical(binary, quad)
    answers, details = classify_50_questions(warped, sensitivity=sensitivity)

    clean_key = "".join(ch for ch in answer_key.upper() if ch in OPTS)[:50]
    key_len = len(clean_key) if len(clean_key) > 0 else 50

    benar, salah, warn = 0, 0, 0
    for i in range(50):
        ans = answers[i]
        k = clean_key[i] if i < len(clean_key) else ""
        if not ans:
            warn += 1
        if k and ans == k:
            benar += 1
        else:
            salah += 1

    nilai = round((benar / key_len) * scale, 1)
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

    h, w = img_bgr.shape[:2]
    norm_corners = [{"x": round(float(pt[0] / w), 4), "y": round(float(pt[1] / h), 4)} for pt in quad]

    return {
        "filename": file.filename,
        "process_ms": elapsed_ms,
        "sharpness": round(sharpness, 1),
        "corners": norm_corners,
        "summary": {
            "benar": benar,
            "salah": salah,
            "nilai": nilai,
            "kosong_atau_ganda": warn,
        },
        "answers": answers,
        "details": details,
    }


@app.post("/api/scan-batch")
async def scan_batch_sheets(
    files: List[UploadFile] = File(...),
    answer_key: str = Form(DEFAULT_KEY),
    scale: float = Form(100.0),
    sensitivity: float = Form(1.0),
):
    results = []
    for f in files:
        res = await scan_single_sheet(file=f, answer_key=answer_key, scale=scale, sensitivity=sensitivity)
        results.append(res)
    return {"total": len(results), "results": results}
