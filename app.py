
# app.py
import streamlit as st
from padua_vte import PaduaInput, compute_padua_score, PADUA_HIGH_RISK_THRESHOLD, PADUA_MAX_SCORE

st.set_page_config(page_title="Padua VTE 风险评估", page_icon="🩺", layout="centered")

st.title("🩺 Padua VTE 风险评估（内科住院患者）")
st.caption("根据 Padua 评分标准（总分≥4 判定为 VTE 高危，建议结合临床判断与指南）")

with st.form("padua_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("年龄（岁）", min_value=0, max_value=120, value=70, step=1)
        bmi = st.number_input("BMI（kg/m²）", min_value=10.0, max_value=80.0, value=28.0, step=0.1)
        active_cancer = st.checkbox("活动性恶性肿瘤/近6月化疗放疗/转移")
        previous_vte = st.checkbox("既往 VTE 史")
        reduced_mobility = st.checkbox("制动/因病需卧床休息 ≥3 天")
        known_thrombo = st.checkbox("已知血栓形成倾向（蛋白C/S缺乏、Leiden V、G20210A、抗磷脂等）")
    with col2:
        recent_trauma_or_surgery = st.checkbox("近期（<1月）创伤或外科手术")
        heart_or_resp_failure = st.checkbox("心衰 和/或 呼吸衰竭")
        acute_mi_or_stroke = st.checkbox("急性心肌梗死 和/或 缺血性脑卒中")
        acute_infection_or_rheum = st.checkbox("急性感染 和/或 风湿性疾病")
        obesity_bmi30 = st.checkbox("肥胖（BMI≥30）")
        hormonal_treatment = st.checkbox("正在进行激素治疗")

    submitted = st.form_submit_button("计算得分")

if submitted:
    # 若用户勾选了“肥胖”，但BMI小于30，仍按BMI为准（给出提示）
    if obesity_bmi30 and bmi < 30:
        st.warning("已勾选“肥胖(BMI≥30)”，但当前 BMI < 30。程序将按 BMI 数值计算（不会加分）。")

    p = PaduaInput(
        age=int(age),
        bmi=float(bmi),
        active_cancer=active_cancer,
        previous_vte=previous_vte,
        reduced_mobility_ge3d=reduced_mobility,
        known_thrombophilia=known_thrombo,
        recent_trauma_or_surgery_lt1m=recent_trauma_or_surgery,
        heart_or_respiratory_failure=heart_or_resp_failure,
        acute_mi_or_ischemic_stroke=acute_mi_or_stroke,
        acute_infection_or_rheum=acute_infection_or_rheum,
        hormonal_treatment_ongoing=hormonal_treatment,
    )
    total, risk, details = compute_padua_score(p)

    st.subheader("结果")
    st.metric(label="总分", value=f"{total} / {PADUA_MAX_SCORE}")
    st.metric(label="风险分层", value=risk, delta=f"阈值：≥{PADUA_HIGH_RISK_THRESHOLD} 分为高危")

    with st.expander("逐项计分明细", expanded=True):
        for name, pts in details:
            st.write(f"- {name}：**+{pts} 分**")

    st.divider()
    st.caption("仅供教学/科研用途，不替代临床专业判断。")
else:
    st.info("填写左侧选项后点击“计算得分”。")
