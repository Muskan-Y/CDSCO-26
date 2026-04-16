from fastapi import APIRouter
from app.stage2.evaluation.run_evaluation import run
from app.stage2.evaluation.latency import benchmark
from app.stage2.inference.predict_severity import predict_severity

router = APIRouter(prefix="/stage2", tags=["stage2"])

@router.get("/evaluation")
def stage2_evaluation():
    try:
        evaluation = run()
        latency = benchmark(
            predict_severity,
            "Patient expired after cardiac arrest",
            runs=5
        )

        return {
            "metrics": evaluation["metrics"],
            "confusion_matrix": evaluation["confusion_matrix"],
            "latency": latency
        }

    except Exception as e:
        # ✅ NEVER return partial data
        return {
            "metrics": {
                "Macro_F1": 0,
                "MCC": 0
            },
            "confusion_matrix": {
                "TP": 0,
                "TN": 0,
                "FP": 0,
                "FN": 0
            },
            "latency": {
                "avg_latency_ms": 0,
                "min_latency_ms": 0,
                "max_latency_ms": 0
            }
        }