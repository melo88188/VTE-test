
# padua_vte.py
from dataclasses import dataclass
from typing import Tuple, List

PADUA_HIGH_RISK_THRESHOLD = 4  # 总分≥4为高危
PADUA_MAX_SCORE = 20           # 信息性上限

@dataclass
class PaduaInput:
    age: int
    bmi: float
    active_cancer: bool
    previous_vte: bool
    reduced_mobility_ge3d: bool
    known_thrombophilia: bool
    recent_trauma_or_surgery_lt1m: bool
    heart_or_respiratory_failure: bool
    acute_mi_or_ischemic_stroke: bool
    acute_infection_or_rheum: bool
    hormonal_treatment_ongoing: bool

def compute_padua_score(p: PaduaInput) -> Tuple[int, str, List[Tuple[str, int]]]:
    details: List[Tuple[str, int]] = []

    def add(name: str, pts: int, cond: bool):
        details.append((name, pts if cond else 0))

    # 3分项
    add("活动性恶性肿瘤/近6月化疗放疗/转移", 3, p.active_cancer)
    add("既往VTE史", 3, p.previous_vte)
    add("制动或因病需卧床休息≥3天", 3, p.reduced_mobility_ge3d)
    add("已知血栓形成倾向(蛋白C/S缺乏、Leiden V、G20210A、抗磷脂综合征等)", 3, p.known_thrombophilia)

    # 2分项
    add("近期(<1月)创伤或外科手术", 2, p.recent_trauma_or_surgery_lt1m)

    # 1分项
    add("年龄≥70岁", 1, p.age >= 70)
    add("心衰和/或呼吸衰竭", 1, p.heart_or_respiratory_failure)
    add("急性心肌梗死和/或缺血性脑卒中", 1, p.acute_mi_or_ischemic_stroke)
    add("急性感染和/或风湿性疾病", 1, p.acute_infection_or_rheum)
    add("肥胖(BMI≥30kg/m²)", 1, p.bmi >= 30)
    add("正在进行激素治疗", 1, p.hormonal_treatment_ongoing)

    total = sum(pts for _, pts in details)
    risk = "VTE高危" if total >= PADUA_HIGH_RISK_THRESHOLD else "VTE低危"
    return total, risk, details
