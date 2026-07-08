import cv2
import numpy as np
from typing import List, Optional, Tuple

# Use insightface for robust verification (ArcFace embeddings via ONNXRuntime)
try:
    from insightface.app import FaceAnalysis
except Exception as e:  # Fallback import error handling
    FaceAnalysis = None


class FaceVerifier:
    def __init__(self, det_size: Tuple[int, int] = (640, 640)):
        self.model_ready = False
        self.app = None
        if FaceAnalysis is not None:
            try:
                # ctx_id = -1 forces CPU; 0 tries GPU if available
                self.app = FaceAnalysis(name='buffalo_l')
                self.app.prepare(ctx_id=0, det_size=det_size)
                self.model_ready = True
            except Exception as e:
                print(f"Failed to initialize FaceAnalysis: {e}")
                self.model_ready = False
        else:
            print("insightface not available. Install insightface to enable face verification.")

    def _decode_image(self, img_bytes: bytes) -> Optional[np.ndarray]:
        try:
            nparr = np.frombuffer(img_bytes, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            return img
        except Exception:
            return None

    def get_embedding_from_bytes(self, img_bytes: bytes) -> Optional[List[float]]:
        """Return 512-dim normalized embedding from image bytes, or None if no face."""
        if not self.model_ready:
            print("FaceVerifier model not initialized")
            return None
        img = self._decode_image(img_bytes)
        if img is None:
            return None
        faces = self.app.get(img)
        if not faces:
            return None
        # Pick the most confident face
        face = max(faces, key=lambda f: getattr(f, 'det_score', 0.0))
        emb = face.normed_embedding  # already L2-normalized
        if emb is None:
            return None
        return emb.astype(float).tolist()

    def compare_embeddings(self, ref_emb: List[float], probe_emb: List[float], threshold: float = 0.35) -> Tuple[bool, float]:
        """
        Compare two L2-normalized embeddings using cosine similarity (dot product).
        Returns (is_match, similarity_score).
        threshold tuned to be tolerant for laptop webcams; increase for stricter matching.
        """
        a = np.asarray(ref_emb, dtype=np.float32)
        b = np.asarray(probe_emb, dtype=np.float32)
        # Safety normalization if inputs aren't perfectly normalized
        def _safe_norm(x: np.ndarray) -> np.ndarray:
            n = np.linalg.norm(x) + 1e-12
            return x / n
        a = _safe_norm(a)
        b = _safe_norm(b)
        sim = float(np.dot(a, b))  # cosine similarity in [-1, 1]
        return sim >= threshold, sim
