
# Padua VTE 风险评估（Streamlit 版）

## 本地运行
```bash
pip install -r requirements.txt
streamlit run app.py
```
浏览器会自动打开：`http://localhost:8501`。

## 一键部署（Streamlit Community Cloud）
1. 将 `app.py` 与 `padua_vte.py`、`requirements.txt` 上传到你的 GitHub 仓库。
2. 打开 Streamlit Community Cloud，选择该仓库并部署即可。

## 说明
- 评分依据你提供的 Padua 表格：总分≥4 判定为 VTE 高危。
- 本工具仅供学习/演示，不替代专业临床判断。
