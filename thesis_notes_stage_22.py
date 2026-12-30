# === Stage 22: Аномальные значения ===
# Project: ThesisNotes
import statistics
from typing import List, Dict, Any, Optional


class AnomalyDetector:
    """Простой статистический детектор аномалий числового поля «источник»."""

    def __init__(self, field: str = "source", k: float = 1.5):
        self.field = field
        self.k = k

    def _clean(self, records: List[Dict[str, Any]]) -> List[float]:
        values: List[float] = []
        for record in records:
            raw = record.get(self.field)
            if isinstance(raw, (int, float)) and not isinstance(raw, bool):
                values.append(float(raw))
        return values

    def summary(self, records: List[Dict[str, Any]]) -> Dict[str, Any]:
        values = self._clean(records)
        if not values:
            return {self.field: "no_data"}
        return {
            self.field: {
                "count": len(values),
                "mean": statistics.mean(values),
                "median": statistics.median(values),
                "stdev": statistics.pstdev(values),
            }
        }

    def detect(self, records: List[Dict[str, Any]]) -> Dict[str, Any]:
        values = self._clean(records)
        if len(values) < 2:
            return {self.field: "insufficient_data", "anomalies": []}

        mean = statistics.mean(values)
        std = statistics.pstdev(values)
        lower = mean - self.k * std
        upper = mean + self.k * std

        anomalies: List[Dict[str, Any]] = []
        for idx, record in enumerate(records):
            raw = record.get(self.field)
            if not isinstance(raw, (int, float)) or isinstance(raw, bool):
                continue
            num = float(raw)
            if num < lower or num > upper:
                anomalies.append({
                    "index": idx,
                    "value": num,
                    "lower_bound": round(lower, 2),
                    "upper_bound": round(upper, 2),
                })

        return {self.field: {"anomalies": anomalies}}
