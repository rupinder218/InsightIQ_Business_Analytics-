
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import io

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="InsightIQ | Business Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}
.main-title {
    font-size: 36px;
    font-weight: 750;
    color: #172B4D;
    margin-bottom: 0;
}
.subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 25px;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2E8F0;
    padding: 16px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">InsightIQ</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Automated Business Intelligence & Data Analysis Platform'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("InsightIQ")
st.sidebar.caption("Your data analysis workspace")

uploaded_file = st.sidebar.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx"]
)

st.sidebar.markdown("---")
st.sidebar.caption("InsightIQ 2.0 | Data Analytics")

# --------------------------------------------------
# WELCOME SCREEN
# --------------------------------------------------

if uploaded_file is None:

    st.info(
        "Upload a CSV or Excel dataset to automatically "
        "analyse its structure, quality and patterns."
    )

    st.subheader("Explore your data")

    col1, col2, col3 = st.columns(3)

    col1.info("**Dataset Profiling**\n\nUnderstand the structure and composition of your data.")
    col2.info("**Data Quality**\n\nIdentify missing values, duplicates and potential issues.")
    col3.info("**Statistical Analysis**\n\nExplore distributions and numerical patterns.")

    st.markdown("### How it works")
    st.write(
        "Upload → Profile → Analyse → Clean → Discover Insights"
    )

# --------------------------------------------------
# DATA UPLOAD AND ANALYSIS
# --------------------------------------------------

else:

    try:

        if uploaded_file.name.lower().endswith(".csv"):
            try:
                df = pd.read_csv(uploaded_file, encoding="utf-8")
            except UnicodeDecodeError:
                uploaded_file.seek(0)
                df = pd.read_csv(uploaded_file, encoding="latin1")

        else:
            df = pd.read_excel(uploaded_file, engine="openpyxl")

        if df.empty:
            st.warning("The uploaded dataset contains no records.")
            st.stop()

        if len(df.columns) == 0:
            st.warning("The uploaded dataset contains no columns.")
            st.stop()

        # --------------------------------------------------
        # DATA TYPE IDENTIFICATION
        # --------------------------------------------------

        numeric_cols = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        categorical_cols = df.select_dtypes(
            include=["object", "category", "string"]
        ).columns.tolist()

        datetime_cols = df.select_dtypes(
            include=["datetime", "datetimetz"]
        ).columns.tolist()

        other_cols = [
            col for col in df.columns
            if col not in numeric_cols
            and col not in categorical_cols
            and col not in datetime_cols
        ]

        # --------------------------------------------------
        # OVERVIEW
        # --------------------------------------------------

        st.success(f"Successfully analysed: {uploaded_file.name}")

        st.subheader("Dataset Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Records", f"{len(df):,}")
        c2.metric("Total Columns", f"{len(df.columns):,}")
        c3.metric(
            "Missing Values",
            f"{int(df.isna().sum().sum()):,}"
        )
        c4.metric(
            "Duplicate Rows",
            f"{int(df.duplicated().sum()):,}"
        )

        st.markdown("---")

        # --------------------------------------------------
        # NAVIGATION TABS
        # --------------------------------------------------

        overview_tab, quality_tab, stats_tab, preview_tab, cleaning_tab, forecast_tab = st.tabs([
            "Dataset Profile",
            "Data Quality",
            "Statistical Summary",
            "Data Preview",
            "Data Cleaning",
            "Predictive Analytics"
        ])
        # --------------------------------------------------
        # DATASET PROFILE
        # --------------------------------------------------

        with overview_tab:

            st.subheader("Dataset Composition")

            a, b, c, d = st.columns(4)

            a.metric("Numerical Columns", len(numeric_cols))
            b.metric("Categorical Columns", len(categorical_cols))
            c.metric("Date/Time Columns", len(datetime_cols))
            d.metric("Other Columns", len(other_cols))

            st.markdown("#### Column Information")

            profile = pd.DataFrame({
                "Column Name": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Non-Null Values": df.notna().sum().values,
                "Missing Values": df.isna().sum().values,
                "Unique Values": df.nunique().values
            })

            st.dataframe(
                profile,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("#### Column Type Distribution")

            type_data = pd.DataFrame({
                "Column Type": [
                    "Numerical",
                    "Categorical",
                    "Date/Time",
                    "Other"
                ],
                "Count": [
                    len(numeric_cols),
                    len(categorical_cols),
                    len(datetime_cols),
                    len(other_cols)
                ]
            })

            type_data = type_data[type_data["Count"] > 0]

            fig = px.pie(
                type_data,
                names="Column Type",
                values="Count",
                hole=0.5,
                title="Distribution of Column Types"
            )

            st.plotly_chart(fig, use_container_width=True)

        # --------------------------------------------------
        # DATA QUALITY
        # --------------------------------------------------

        with quality_tab:

            st.subheader("Data Quality Assessment")

            missing = df.isna().sum()
            missing_percent = (
                df.isna().mean() * 100
            ).round(2)

            quality = pd.DataFrame({
                "Column": df.columns,
                "Missing Values": missing.values,
                "Missing (%)": missing_percent.values,
                "Unique Values": df.nunique().values
            })

            quality = quality.sort_values(
                "Missing (%)",
                ascending=False
            )

            st.markdown("#### Missing Value Analysis")

            if missing.sum() == 0:
                st.success("No missing values detected.")
            else:
                st.warning(
                    f"{int(missing.sum()):,} missing values "
                    "were detected."
                )

            st.dataframe(
                quality,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("#### Duplicate Records")

            duplicate_count = int(df.duplicated().sum())

            if duplicate_count == 0:
                st.success("No duplicate rows detected.")
            else:
                st.warning(
                    f"{duplicate_count:,} duplicate rows detected."
                )

            st.markdown("#### Data Quality Summary")

            complete_cells = int(df.notna().sum().sum())
            total_cells = int(df.shape[0] * df.shape[1])

            completeness = (
                complete_cells / total_cells * 100
                if total_cells > 0 else 0
            )

            st.metric(
                "Data Completeness",
                f"{completeness:.2f}%"
            )

        # --------------------------------------------------
        # STATISTICAL SUMMARY
        # --------------------------------------------------

        with stats_tab:

            st.subheader("Statistical Summary")

            if numeric_cols:

                st.markdown("#### Numerical Analysis")

                summary = df[numeric_cols].describe().T.round(2)

                st.dataframe(
                    summary,
                    use_container_width=True
                )

                selected_column = st.selectbox(
                    "Explore numerical distribution",
                    numeric_cols
                )

                fig = px.histogram(
                    df,
                    x=selected_column,
                    title=f"Distribution of {selected_column}",
                    marginal="box",
                    color_discrete_sequence=["#2563EB"]
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info(
                    "No numerical columns were detected "
                    "in this dataset."
                )

            if categorical_cols:

                st.markdown("#### Categorical Analysis")

                selected_cat = st.selectbox(
                    "Explore categorical values",
                    categorical_cols
                )

                top_values = (
                    df[selected_cat]
                    .astype("string")
                    .fillna("Missing")
                    .value_counts()
                    .head(10)
                    .reset_index()
                )

                top_values.columns = [
                    selected_cat,
                    "Frequency"
                ]

                fig = px.bar(
                    top_values,
                    x=selected_cat,
                    y="Frequency",
                    title=f"Top Values in {selected_cat}",
                    color="Frequency",
                    color_continuous_scale="Blues"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        # --------------------------------------------------
        # DATA PREVIEW
        # --------------------------------------------------

        with preview_tab:

            st.subheader("Dataset Preview")

            st.caption(
                f"Showing the first 10 records of "
                f"{len(df):,} total records."
            )

            st.dataframe(
                df.head(10),
                use_container_width=True,
                hide_index=True
            )
                # --------------------------------------------------
        # DATA CLEANING
        # --------------------------------------------------

        with cleaning_tab:

            st.subheader("Clean Your Dataset")

            st.write(
                "Select the cleaning operations you want to apply."
            )

            cleaned_df = df.copy()

            remove_duplicates = st.checkbox(
                "Remove duplicate rows",
                value=True,
                key="clean_duplicates"
            )

            handle_missing = st.checkbox(
                "Handle missing values",
                value=True,
                key="clean_missing"
            )

            if st.button("Apply Cleaning", key="apply_cleaning"):

                original_rows = len(cleaned_df)

                if remove_duplicates:
                    cleaned_df = cleaned_df.drop_duplicates()

                if handle_missing:

                    numeric_clean_cols = [
                        col for col in cleaned_df.select_dtypes(
                            include=np.number
                        ).columns
                        if not any(
                            word in col.lower()
                            for word in ["id", "code", "postal", "zip"]
                        )
                    ]

                    for col in numeric_clean_cols:
                        if cleaned_df[col].notna().any():
                            cleaned_df[col] = cleaned_df[col].fillna(
                                cleaned_df[col].median()
                            )

                    categorical_clean_cols = [
                        col for col in cleaned_df.select_dtypes(
                            include=["object", "category"]
                        ).columns
                        if not any(
                            word in col.lower()
                            for word in [
                                "id", "date", "code", "postal",
                                "zip", "name"
                            ]
                        )
                    ]

                    for col in categorical_clean_cols:
                        mode_values = cleaned_df[col].mode()

                        if not mode_values.empty:
                            cleaned_df[col] = cleaned_df[col].fillna(
                                mode_values.iloc[0]
                            )

                removed_rows = original_rows - len(cleaned_df)
                remaining_missing = int(
                    cleaned_df.isna().sum().sum()
                )

                st.success("Dataset cleaning completed!")

                col1, col2, col3 = st.columns(3)

                col1.metric("Original Records", f"{original_rows:,}")
                col2.metric("Records Removed", f"{removed_rows:,}")
                col3.metric(
                    "Remaining Missing Values",
                    f"{remaining_missing:,}"
                )

                st.subheader("Cleaned Dataset Preview")

                st.dataframe(
                    cleaned_df.head(10),
                    use_container_width=True
                )

                csv_data = cleaned_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "Download Cleaned Dataset",
                    data=csv_data,
                    file_name="insightiq_cleaned_dataset.csv",
                    mime="text/csv"
                )
                        # --------------------------------------------------
        # PREDICTIVE ANALYTICS
        # --------------------------------------------------

        with forecast_tab:

            st.subheader("Trend Forecasting")

            st.write(
                "Explore historical trends and estimate future values "
                "using a linear regression model."
            )

            # Identify possible date columns
            date_options = []

            for col in df.columns:
                if (
                    pd.api.types.is_datetime64_any_dtype(df[col])
                    or "date" in col.lower()
                    or "time" in col.lower()
                ):
                    date_options.append(col)

            numeric_options = [
                col for col in df.select_dtypes(
                    include=np.number
                ).columns
                if not any(
                    word in col.lower()
                    for word in ["id", "postal", "zip", "code"]
                )
            ]

            if date_options and numeric_options:

                date_col = st.selectbox(
                    "Select Date Column",
                    date_options,
                    key="forecast_date"
                )

                value_col = st.selectbox(
                    "Select Numerical Column",
                    numeric_options,
                    key="forecast_value"
                )

                periods = st.slider(
                    "Number of Future Periods",
                    min_value=1,
                    max_value=12,
                    value=3,
                    key="forecast_periods"
                )

                frequency = st.selectbox(
                    "Forecast Frequency",
                    ["Monthly", "Weekly"],
                    key="forecast_frequency"
                )

                if st.button(
                    "Generate Forecast",
                    key="generate_forecast"
                ):

                    forecast_df = df[[date_col, value_col]].copy()

                    forecast_df[date_col] = pd.to_datetime(
                        forecast_df[date_col],
                        errors="coerce",
                        dayfirst=True
                    )

                    forecast_df[value_col] = pd.to_numeric(
                        forecast_df[value_col],
                        errors="coerce"
                    )

                    forecast_df = forecast_df.dropna()

                    if not forecast_df.empty:

                        if frequency == "Monthly":
                            forecast_df["Period"] = (
                                forecast_df[date_col]
                                .dt.to_period("M")
                                .dt.to_timestamp()
                            )
                            freq = "MS"

                        else:
                            forecast_df["Period"] = (
                                forecast_df[date_col]
                                .dt.to_period("W")
                                .dt.start_time
                            )
                            freq = "W-MON"

                        historical = (
                            forecast_df.groupby("Period")[value_col]
                            .sum()
                            .sort_index()
                        )

                        if len(historical) >= 3:

                            x = np.arange(len(historical))
                            y = historical.values

                            slope, intercept = np.polyfit(x, y, 1)

                            future_x = np.arange(
                                len(historical),
                                len(historical) + periods
                            )

                            predicted = slope * future_x + intercept

                            future_dates = pd.date_range(
                                start=historical.index[-1],
                                periods=periods + 1,
                                freq=freq
                            )[1:]

                            result = pd.DataFrame({
                                "Period": future_dates,
                                "Predicted Value": predicted
                            })

                            historical_plot = pd.DataFrame({
                                "Period": historical.index,
                                "Value": historical.values,
                                "Type": "Historical"
                            })

                            future_plot = pd.DataFrame({
                                "Period": future_dates,
                                "Value": predicted,
                                "Type": "Forecast"
                            })

                            plot_data = pd.concat(
                                [historical_plot, future_plot],
                                ignore_index=True
                            )

                            fig = px.line(
                                plot_data,
                                x="Period",
                                y="Value",
                                color="Type",
                                markers=True,
                                title=f"{value_col} Trend Forecast"
                            )

                            st.plotly_chart(
                                fig,
                                use_container_width=True
                            )

                            st.subheader("Forecast Results")

                            st.dataframe(
                                result,
                                use_container_width=True,
                                hide_index=True
                            )

                            st.download_button(
                                "Download Forecast",
                                data=result.to_csv(
                                    index=False
                                ).encode("utf-8"),
                                file_name="insightiq_forecast.csv",
                                mime="text/csv"
                            )

                            st.caption(
                                "Forecasts are linear trend projections "
                                "based on historical aggregated values. "
                                "They are estimates, not guaranteed outcomes."
                            )

                        else:
                            st.warning(
                                "At least 3 distinct time periods are "
                                "required for forecasting."
                            )

                    else:
                        st.warning(
                            "No valid date and numerical records "
                            "were found."
                        )

            else:
                st.info(
                    "Forecasting requires at least one identifiable "
                    "date/time column and one numerical column."
                )

        # --------------------------------------------------
        # AUTOMATIC DATASET PROFILING
        # --------------------------------------------------

        st.markdown("---")
        st.markdown("## Dataset Profiling")
        st.caption("An automated examination of your dataset structure and quality.")

        # Identify column types
        numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

        datetime_cols = df.select_dtypes(
            include=["datetime", "datetimetz"]
        ).columns.tolist()

        categorical_cols = [
            col for col in df.columns
            if col not in numeric_cols and col not in datetime_cols
        ]

        # Column-wise quality report
        quality_report = pd.DataFrame({
            "Column": df.columns,
            "Data Type": [str(df[col].dtype) for col in df.columns],
            "Missing Values": [int(df[col].isna().sum()) for col in df.columns],
            "Missing %": [
                round(df[col].isna().mean() * 100, 2)
                for col in df.columns
            ],
            "Unique Values": [
                int(df[col].nunique()) for col in df.columns
            ]
        })

        # Column type metrics
        st.markdown("### Dataset Structure")

        p1, p2, p3 = st.columns(3)

        p1.metric("Numerical Columns", len(numeric_cols))
        p2.metric("Categorical / Other Columns", len(categorical_cols))
        p3.metric("Date-Time Columns", len(datetime_cols))

        # Detailed quality report
        st.markdown("### Data Quality Report")

        st.dataframe(
            quality_report,
            use_container_width=True,
            hide_index=True
        )

        # Numerical statistics
        st.markdown("### Statistical Summary")

        if numeric_cols:
            st.dataframe(
                df[numeric_cols].describe().T,
                use_container_width=True
            )
        else:
            st.info("No numerical columns were detected.")

        # Column classification
        with st.expander("View detected column groups"):
            st.write("**Numerical Columns**")
            st.write(numeric_cols if numeric_cols else "None detected")

            st.write("**Categorical / Other Columns**")
            st.write(categorical_cols if categorical_cols else "None detected")

            st.write("**Date-Time Columns**")
            st.write(datetime_cols if datetime_cols else "None detected")

        # --------------------------------------------------
        # INTERACTIVE DATA VISUALIZATION
        # --------------------------------------------------

        st.markdown("---")
        st.markdown("## Interactive Data Analysis")
        st.caption(
            "Explore distributions, category comparisons "
            "and relationships within your dataset."
        )

        # 1. DISTRIBUTION ANALYSIS

        st.markdown("### 1. Numerical Distribution")

        if numeric_cols:

            selected_num = st.selectbox(
                "Select a numerical column",
                numeric_cols,
                key="distribution_column"
            )

            fig_hist = px.histogram(
                df,
                x=selected_num,
                nbins=30,
                title=f"Distribution of {selected_num}",
                color_discrete_sequence=["#2563EB"],
                template="plotly_white"
            )

            fig_hist.update_layout(
                xaxis_title=selected_num,
                yaxis_title="Frequency",
                title_x=0.02
            )

            st.plotly_chart(
                fig_hist,
                use_container_width=True
            )

        else:
            st.info("No numerical columns available for distribution analysis.")

        # 2. CATEGORY-WISE ANALYSIS

        st.markdown("### 2. Category-wise Comparison")

        if numeric_cols and categorical_cols:

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:
                selected_category = st.selectbox(
                    "Select a category",
                    categorical_cols,
                    key="category_column"
                )

            with chart_col2:
                selected_measure = st.selectbox(
                    "Select a numerical measure",
                    numeric_cols,
                    key="measure_column"
                )

            aggregation = st.selectbox(
                "Select aggregation method",
                ["Sum", "Mean", "Median", "Count"],
                key="aggregation_method"
            )

            if aggregation == "Sum":
                chart_data = df.groupby(
                    selected_category,
                    dropna=False
                )[selected_measure].sum().reset_index()

            elif aggregation == "Mean":
                chart_data = df.groupby(
                    selected_category,
                    dropna=False
                )[selected_measure].mean().reset_index()

            elif aggregation == "Median":
                chart_data = df.groupby(
                    selected_category,
                    dropna=False
                )[selected_measure].median().reset_index()

            else:
                chart_data = df.groupby(
                    selected_category,
                    dropna=False
                )[selected_measure].count().reset_index()

            chart_data.columns = ["Category", "Value"]

            chart_data = chart_data.sort_values(
                "Value",
                ascending=False
            ).head(15)

            fig_bar = px.bar(
                chart_data,
                x="Category",
                y="Value",
                title=f"{aggregation} of {selected_measure} by {selected_category}",
                color="Value",
                color_continuous_scale="Blues",
                template="plotly_white"
            )

            fig_bar.update_layout(
                title_x=0.02,
                xaxis_title=selected_category,
                yaxis_title=aggregation
            )

            st.plotly_chart(
                fig_bar,
                use_container_width=True
            )

        else:
            st.info(
                "Category-wise analysis requires at least "
                "one numerical and one categorical column."
            )

        # 3. RELATIONSHIP ANALYSIS

        st.markdown("### 3. Numerical Relationships")

        if len(numeric_cols) >= 2:

            scatter_col1, scatter_col2 = st.columns(2)

            with scatter_col1:
                x_axis = st.selectbox(
                    "Select X-axis",
                    numeric_cols,
                    index=0,
                    key="scatter_x"
                )

            available_y = [
                col for col in numeric_cols
                if col != x_axis
            ]

            with scatter_col2:
                y_axis = st.selectbox(
                    "Select Y-axis",
                    available_y,
                    key="scatter_y"
                )

            fig_scatter = px.scatter(
                df,
                x=x_axis,
                y=y_axis,
                title=f"{y_axis} vs {x_axis}",
                opacity=0.65,
                template="plotly_white"
            )

            fig_scatter.update_layout(title_x=0.02)

            st.plotly_chart(
                fig_scatter,
                use_container_width=True
            )

        else:
            st.info(
                "At least two numerical columns are required "
                "for relationship analysis."
            )


        # --------------------------------------------------
        # AUTOMATED BUSINESS INSIGHTS ENGINE
        # --------------------------------------------------

        st.markdown("---")
        st.markdown("## Automated Insights")
        st.caption(
            "Automatically generated observations based on "
            "patterns detected in your uploaded dataset."
        )

        insights = []

        # 1. GENERAL DATASET INSIGHTS

        insights.append(
            f"Your dataset contains {len(df):,} records "
            f"across {len(df.columns)} columns."
        )

                # Exclude identifiers and location codes
        excluded_numeric = ["id", "postal", "zip", "code"]

        meaningful_numeric_cols = [
            col for col in numeric_cols
            if not any(
                word in col.lower()
                for word in excluded_numeric
            )
        ]

        if meaningful_numeric_cols:
            for col in meaningful_numeric_cols[:5]:
                series = df[col].dropna()

                if len(series) > 0:
                    highest = series.max()
                    lowest = series.min()
                    average = series.mean()

                    insights.append(
                        f"**{col}:** Average value is "
                        f"{average:,.2f}, with a minimum of "
                        f"{lowest:,.2f} and maximum of "
                        f"{highest:,.2f}."
                    )

        # 2. CATEGORICAL PATTERN DETECTION

                # Exclude identifier columns from categorical insights
                excluded_categorical = [
            "id", "order id", "customer id",
            "product id", "row id",
            "customer name", "order date", "ship date"
        ]
        meaningful_categorical_cols = [
            col for col in categorical_cols
            if col.lower().strip() not in excluded_categorical
        ]

        if meaningful_categorical_cols:
            for col in meaningful_categorical_cols[:5]:

                counts = df[col].dropna().value_counts()

                if not counts.empty:
                    top_value = counts.index[0]
                    top_count = counts.iloc[0]

                    insights.append(
                        f"**{col}:** '{top_value}' is the most "
                        f"frequent value, appearing "
                        f"{top_count:,} times."
                    )
        # 3. CORRELATION ANALYSIS

        if len(numeric_cols) >= 2:

            corr_matrix = df[numeric_cols].corr()

            correlation_pairs = []

            for i in range(len(numeric_cols)):
                for j in range(i + 1, len(numeric_cols)):

                    value = corr_matrix.iloc[i, j]

                    if pd.notna(value):
                        correlation_pairs.append(
                            (
                                abs(value),
                                numeric_cols[i],
                                numeric_cols[j],
                                value
                            )
                        )

            correlation_pairs.sort(
                key=lambda x: x[0],
                reverse=True
            )

            if correlation_pairs:
                strength, col1, col2, value = correlation_pairs[0]

                if strength >= 0.7:
                    relationship = "strong"
                elif strength >= 0.4:
                    relationship = "moderate"
                else:
                    relationship = "weak"

                direction = (
                    "positive" if value > 0 else "negative"
                )

                insights.append(
                    f"**Correlation:** {col1} and {col2} "
                    f"have a {relationship} {direction} "
                    f"correlation (r = {value:.2f}). "
                    f"Correlation does not establish causation."
                )

        # 4. BUSINESS-SPECIFIC INSIGHTS

        normalized_columns = {
            str(col).strip().lower().replace("_", " ").replace("-", " "): col
            for col in df.columns
        }

        def find_column(keywords):
            for name, original in normalized_columns.items():
                if name in keywords:
                    return original
            return None

        sales_col = find_column(
            ["sales", "revenue", "total sales", "total revenue"]
        )

        profit_col = find_column(
            ["profit", "net profit", "total profit"]
        )

        discount_col = find_column(
            ["discount", "discount rate"]
        )

        category_col = find_column(
            ["category", "product category"]
        )

        segment_col = find_column(
            ["segment", "customer segment"]
        )

        subcategory_col = find_column(
            ["sub-category", "subcategory", "sub category"]
        )
        # Sales and profit analysis

        if sales_col and profit_col:

            valid_data = df[[sales_col, profit_col]].dropna()

            if not valid_data.empty:

                total_sales = valid_data[sales_col].sum()
                total_profit = valid_data[profit_col].sum()

                if total_sales != 0:

                    margin = (
                        total_profit / total_sales
                    ) * 100

                    insights.append(
                        f"**Overall Profit Margin:** "
                        f"{margin:.2f}% based on total "
                        f"profit divided by total sales."
                    )

                if category_col:

                    grouped = df.groupby(
                        category_col,
                        dropna=True
                    )[[sales_col, profit_col]].sum()

                    if not grouped.empty:

                        best_category = grouped[profit_col].idxmax()
                        worst_category = grouped[profit_col].idxmin()

                        insights.append(
                            f"**Most Profitable Product Category:** "
                            f"'{best_category}' generated the highest "
                            f"total profit of "
                            f"{grouped.loc[best_category, profit_col]:,.2f}."
                        )

                        insights.append(
                            f"**Lowest Profit Product Category:** "
                            f"'{worst_category}' generated the lowest "
                            f"total profit of "
                            f"{grouped.loc[worst_category, profit_col]:,.2f}."
                        )

                        loss_categories = grouped[
                            grouped[profit_col] < 0
                        ]

                        if not loss_categories.empty:
                            insights.append(
                                f"**Loss-making Product Categories:** "
                                f"{len(loss_categories)} categories "
                                f"have negative total profit."
                            )

                if segment_col:
                    segment_data = df.groupby(
                        segment_col
                    )[profit_col].sum().sort_values(ascending=False)

                    if not segment_data.empty:
                        insights.append(
                            f"**Highest Profit Customer Segment:** "
                            f"'{segment_data.index[0]}' generated "
                            f"{segment_data.iloc[0]:,.2f} in profit."
                        )

                # Discount and profit relationship

                if discount_col:

                    discount_data = df[
                        [discount_col, profit_col]
                    ].dropna()

                    if (
                        len(discount_data) >= 3
                        and discount_data[discount_col].nunique() > 1
                        and discount_data[profit_col].nunique() > 1
                    ):

                        discount_corr = discount_data[
                            discount_col
                        ].corr(discount_data[profit_col])

                        if pd.notna(discount_corr):

                            insights.append(
                                f"**Discount and Profit:** "
                                f"The correlation between "
                                f"{discount_col} and {profit_col} "
                                f"is {discount_corr:.2f}. "
                                f"This indicates an association, "
                                f"not necessarily a causal effect."
                            )

        # 5. DISPLAY INSIGHTS

        st.markdown("### Key Findings")

        if insights:

            for i, insight in enumerate(insights, start=1):

                st.markdown(
                    f"**{i}.** {insight}"
                )

        else:
            st.info(
                "Not enough suitable data was available "
                "to generate automatic insights."
            )

        st.caption(
            "These observations are generated from statistical "
            "patterns in the uploaded data. They should be "
            "interpreted in the context of the dataset."
        )

    except Exception as e:

        st.error(f"Unable to analyse this dataset: {e}")
