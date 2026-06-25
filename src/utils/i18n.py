"""Simple bilingual text utilities for the Streamlit UI."""

import streamlit as st


LANGUAGE_OPTIONS = {
    "zh": "中文",
    "en": "English",
}


TEXT = {
    "app_subtitle": {"zh": "机器学习实验数据分析", "en": "Machine Learning Experiment Data Analysis"},
    "home_title": {"zh": "FOCT 平台", "en": "FOCT Platform"},
    "home_subtitle": {"zh": "机器学习实验数据分析", "en": "Machine learning experiment data analysis"},
    "home_description": {"zh": "FOCT 用于组织、可视化、对比和导出机器学习实验数据。", "en": "FOCT is designed for organizing, visualizing, comparing, and exporting machine learning experiment data."},
    "home_steps": {"zh": "- 打开 **数据管理** 上传 CSV 或 Excel 实验数据。\n- 打开 **二维折线图** 选择 X/Y 字段并生成曲线。\n- 打开 **实验管理** 将数据、图表、参数和结果绑定为实验记录。", "en": "- Open **Data Management** to upload CSV or Excel experiment data.\n- Open **Line Charts** to select X/Y columns and build 2D line charts.\n- Open **Experiment Management** to bind datasets, charts, parameters, and results into reusable experiment records."},
    "home_scope": {"zh": "- 数据上传和预览\n- 基础数据校验和清洗\n- 二维折线图可视化\n- 多实验对比\n- 模型指标分析\n- 看板和报告导出", "en": "- Data upload and preview\n- Basic data validation and cleaning\n- 2D line chart visualization\n- Multi-experiment comparison\n- Model metric analysis\n- Dashboard and report export"},
    "home_workflow_steps": {"zh": "1. 在数据管理页面上传 CSV 或 Excel 数据。\n2. 在数据分析页面检查字段、缺失值和数值统计。\n3. 在二维折线图页面选择 X/Y 字段并生成曲线。\n4. 在实验管理页面保存实验元数据。\n5. 按需进行模型评估并导出报告。", "en": "1. Upload CSV or Excel data in Data Management.\n2. Inspect columns, missing values, and numeric summaries in Data Analysis.\n3. Build 2D line charts in Line Charts.\n4. Save experiment metadata in Experiment Management.\n5. Evaluate model outputs and export reports when needed."},
    "data_files": {"zh": "数据文件", "en": "Data Files"},
    "experiment_records": {"zh": "实验记录", "en": "Experiment Records"},
    "generated_reports": {"zh": "已生成报告", "en": "Generated Reports"},
    "main_workflow": {"zh": "主要流程", "en": "Main Workflow"},
    "dataset": {"zh": "数据集", "en": "Dataset"},
    "experiment": {"zh": "实验", "en": "Experiment"},
    "not_selected": {"zh": "未选择", "en": "Not selected"},
    "language": {"zh": "语言", "en": "Language"},
    "recommended_first_steps": {"zh": "推荐第一步", "en": "Recommended First Steps"},
    "platform_scope": {"zh": "平台范围", "en": "Platform Scope"},
    "data_management": {"zh": "数据管理", "en": "Data Management"},
    "data_management_subtitle": {"zh": "上传、预览、校验并保存处理后的数据集", "en": "Upload, preview, validate, and save processed datasets"},
    "upload_data": {"zh": "上传 CSV、Excel 或 JSON 文件", "en": "Upload CSV, Excel, or JSON files"},
    "saved": {"zh": "已保存", "en": "Saved"},
    "no_datasets_yet": {"zh": "还没有数据集。", "en": "No datasets found yet."},
    "upload_to_begin": {"zh": "上传 CSV 或 Excel 文件开始使用。", "en": "Upload a CSV or Excel file to begin."},
    "select_dataset": {"zh": "选择数据集", "en": "Select dataset"},
    "rows": {"zh": "行数", "en": "Rows"},
    "columns": {"zh": "列数", "en": "Columns"},
    "missing_cells": {"zh": "缺失单元格", "en": "Missing Cells"},
    "duplicate_rows": {"zh": "重复行", "en": "Duplicate Rows"},
    "preview": {"zh": "数据预览", "en": "Preview"},
    "column_quality": {"zh": "字段质量", "en": "Column Quality"},
    "basic_cleaning": {"zh": "基础清洗", "en": "Basic Cleaning"},
    "keep_columns": {"zh": "保留字段", "en": "Keep columns"},
    "missing_value_handling": {"zh": "缺失值处理", "en": "Missing value handling"},
    "keep_as_is": {"zh": "保持原样", "en": "Keep as is"},
    "drop_rows": {"zh": "删除缺失行", "en": "Drop rows"},
    "fill_mean": {"zh": "均值填充", "en": "Fill mean"},
    "fill_median": {"zh": "中位数填充", "en": "Fill median"},
    "fill_zero": {"zh": "零值填充", "en": "Fill zero"},
    "normalization": {"zh": "归一化", "en": "Normalization"},
    "none": {"zh": "无", "en": "None"},
    "normalize_numeric_columns": {"zh": "选择要归一化的数值字段", "en": "Normalize numeric columns"},
    "processed_preview": {"zh": "处理后预览", "en": "Processed Preview"},
    "processed_dataset_name": {"zh": "处理后数据集名称", "en": "Processed dataset name"},
    "save_processed_dataset": {"zh": "保存处理后数据集", "en": "Save Processed Dataset"},
    "saved_processed_dataset": {"zh": "已保存处理后数据集", "en": "Saved processed dataset"},
    "experiment_management": {"zh": "实验管理", "en": "Experiment Management"},
    "experiment_management_subtitle": {"zh": "绑定数据集、模型备注和实验记录", "en": "Bind datasets, model notes, and experiment records"},
    "experiment_name": {"zh": "实验名称", "en": "Experiment name"},
    "model_name": {"zh": "模型或方法名称", "en": "Model name or method"},
    "notes": {"zh": "备注", "en": "Notes"},
    "create_experiment": {"zh": "创建实验", "en": "Create Experiment"},
    "experiment_name_required": {"zh": "实验名称不能为空。", "en": "Experiment name is required."},
    "experiment_created": {"zh": "实验已创建", "en": "Experiment created"},
    "no_experiment_records": {"zh": "暂无实验记录。", "en": "No experiment records yet."},
    "data_analysis": {"zh": "数据分析", "en": "Data Analysis"},
    "data_analysis_subtitle": {"zh": "检查数据结构和数值统计", "en": "Inspect dataset structure and numeric summaries"},
    "no_datasets": {"zh": "没有找到数据集。", "en": "No datasets found."},
    "upload_data_first": {"zh": "请先在数据管理页面上传数据。", "en": "Upload data from Data Management first."},
    "numeric_stats": {"zh": "数值统计", "en": "Numeric Stats"},
    "no_numeric_columns": {"zh": "没有找到数值字段。", "en": "No numeric columns found."},
    "model_evaluation": {"zh": "模型评估", "en": "Model Evaluation"},
    "model_evaluation_subtitle": {"zh": "评估真实值和预测值字段", "en": "Evaluate actual and predicted numeric columns"},
    "upload_prediction_first": {"zh": "请先上传预测结果数据。", "en": "Upload prediction results first."},
    "actual_column": {"zh": "真实值字段", "en": "Actual column"},
    "predicted_column": {"zh": "预测值字段", "en": "Predicted column"},
    "actual_vs_predicted": {"zh": "真实值 vs 预测值", "en": "Actual vs Predicted"},
    "need_two_numeric": {"zh": "回归评估至少需要两个数值字段。", "en": "At least two numeric columns are required for regression evaluation."},
    "could_not_calculate": {"zh": "无法基于所选字段计算指标。", "en": "Could not calculate metrics for the selected columns."},
    "line_charts": {"zh": "二维折线图", "en": "2D Line Charts"},
    "line_charts_subtitle": {"zh": "选择 X/Y 字段，对比一条或多条曲线", "en": "Select X/Y columns and compare one or more curves"},
    "not_enough_columns": {"zh": "该数据集没有足够字段用于绘制折线图。", "en": "This dataset does not have enough columns for a line chart."},
    "x_axis": {"zh": "X 轴", "en": "X axis"},
    "y_axis": {"zh": "Y 轴", "en": "Y axis"},
    "group_by": {"zh": "分组", "en": "Group by"},
    "chart_title": {"zh": "图表标题", "en": "Chart title"},
    "line_chart": {"zh": "折线图", "en": "Line Chart"},
    "show_markers": {"zh": "显示数据点", "en": "Show markers"},
    "select_y_column": {"zh": "请至少选择一个 Y 轴字段。", "en": "Select at least one Y column."},
    "chart_data_preview": {"zh": "图表数据预览", "en": "Chart Data Preview"},
    "dashboard": {"zh": "看板", "en": "Dashboard"},
    "dashboard_subtitle": {"zh": "查看数据集、实验和报告的项目状态", "en": "Project-level status for datasets, experiments, and reports"},
    "recent_data_files": {"zh": "最近数据文件", "en": "Recent Data Files"},
    "latest_dataset_shape": {"zh": "最新数据集规模", "en": "Latest dataset shape"},
    "recent_experiments": {"zh": "最近实验", "en": "Recent Experiments"},
    "last_chart_selection": {"zh": "上一次图表选择", "en": "Last Chart Selection"},
    "no_chart_configured": {"zh": "本次会话还没有配置过图表。", "en": "No chart has been configured in this session."},
    "report_export": {"zh": "报告导出", "en": "Report Export"},
    "report_export_subtitle": {"zh": "创建轻量 HTML 和 CSV 摘要", "en": "Create lightweight HTML and CSV summaries"},
    "upload_before_export": {"zh": "导出报告前请先上传数据。", "en": "Upload data before exporting reports."},
    "summary_to_export": {"zh": "待导出摘要", "en": "Summary to Export"},
    "export_summary_csv": {"zh": "导出摘要 CSV", "en": "Export Summary CSV"},
    "export_html_report": {"zh": "导出 HTML 报告", "en": "Export HTML Report"},
    "exported": {"zh": "已导出", "en": "Exported"},
    "no_reports_generated": {"zh": "暂无已生成报告。", "en": "No reports generated yet."},
    "system_settings": {"zh": "系统设置", "en": "System Settings"},
    "system_settings_subtitle": {"zh": "运行目录和平台配置", "en": "Runtime folders and platform configuration"},
    "project_paths": {"zh": "项目路径", "en": "Project Paths"},
    "session_state": {"zh": "会话状态", "en": "Session State"},
}

TEXT.update(
    {
        "nav_home": {"zh": "首页", "en": "Home"},
        "nav_data_management": {"zh": "数据管理", "en": "Data Management"},
        "nav_experiment_management": {"zh": "实验管理", "en": "Experiment Management"},
        "nav_data_analysis": {"zh": "数据分析", "en": "Data Analysis"},
        "nav_model_evaluation": {"zh": "模型评估", "en": "Model Evaluation"},
        "nav_line_charts": {"zh": "二维折线图", "en": "Line Charts"},
        "nav_dashboard": {"zh": "看板", "en": "Dashboard"},
        "nav_report_export": {"zh": "报告导出", "en": "Report Export"},
        "nav_system_settings": {"zh": "系统设置", "en": "System Settings"},
        "model_evaluation_subtitle": {"zh": "选择机器学习算法，用预测值凭据预测真实值并评估误差", "en": "Choose a machine learning algorithm, predict the target from prediction evidence, and evaluate errors"},
        "predicted_column": {"zh": "预测值凭据", "en": "Prediction Evidence"},
        "prediction_evidence": {"zh": "预测值凭据", "en": "Prediction Evidence"},
        "prediction_evidence_help": {"zh": "可选择一个或多个数值列作为模型输入特征，例如 temperature。", "en": "Select one or more numeric columns as model input features, for example temperature."},
        "select_prediction_evidence": {"zh": "请至少选择一个预测值凭据。", "en": "Select at least one prediction evidence column."},
        "machine_learning_algorithm": {"zh": "机器学习算法", "en": "Machine Learning Algorithm"},
        "test_size": {"zh": "测试集比例", "en": "Test Size"},
        "random_state": {"zh": "随机种子", "en": "Random State"},
        "run_model_evaluation": {"zh": "训练并评估模型", "en": "Train and Evaluate Model"},
        "evaluation_metrics": {"zh": "评估指标", "en": "Evaluation Metrics"},
        "valid_rows": {"zh": "有效行数", "en": "Valid Rows"},
        "train_rows": {"zh": "训练行数", "en": "Train Rows"},
        "test_rows": {"zh": "测试行数", "en": "Test Rows"},
        "feature_importance": {"zh": "特征重要性", "en": "Feature Importance"},
        "prediction_preview": {"zh": "预测结果预览", "en": "Prediction Preview"},
        "need_two_numeric": {"zh": "模型评估至少需要一个真实值字段和一个预测值凭据字段。", "en": "Model evaluation requires at least one target column and one prediction evidence column."},
    }
)

TEXT.update(
    {
        "export_predictions": {"zh": "导出预测结果", "en": "Export Predictions"},
        "export_folder": {"zh": "保存目录", "en": "Save Folder"},
        "export_filename": {"zh": "文件名", "en": "File Name"},
        "export_excel_with_predictions": {"zh": "导出含 predicted_value 的 Excel", "en": "Export Excel with predicted_value"},
        "export_failed": {"zh": "导出失败", "en": "Export failed"},
    }
)


def get_language() -> str:
    """Return active language code."""
    language = st.session_state.get("language", "zh")
    if language not in LANGUAGE_OPTIONS:
        language = "zh"
        st.session_state.language = language
    return language


def language_label(language: str | None = None) -> str:
    """Return the visible label for a language code."""
    return LANGUAGE_OPTIONS.get(language or get_language(), LANGUAGE_OPTIONS["zh"])


def language_code_from_label(label: str) -> str:
    """Return language code from a visible label."""
    for code, option_label in LANGUAGE_OPTIONS.items():
        if option_label == label:
            return code
    return "zh"


def ensure_language_widget_state(widget_key: str) -> None:
    """Initialize a language selector widget from the global language."""
    if widget_key not in st.session_state:
        st.session_state[widget_key] = language_label()


def set_language_from_widget(widget_key: str) -> None:
    """Update global language from a selector."""
    selected_label = st.session_state.get(widget_key, LANGUAGE_OPTIONS["zh"])
    selected_language = language_code_from_label(selected_label)
    st.session_state.language = selected_language


def t(key: str) -> str:
    """Translate a text key using the active language."""
    language = get_language()
    entry = TEXT.get(key, {})
    return entry.get(language) or entry.get("en") or key


def localized_options(keys: list[str]) -> list[str]:
    """Return translated labels for option keys."""
    return [t(key) for key in keys]


def option_key(label: str, keys: list[str]) -> str:
    """Map a translated option label back to its key."""
    for key in keys:
        if t(key) == label:
            return key
    return keys[0]
