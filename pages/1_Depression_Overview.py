import plotly.graph_objects as go

render_section_header(5, "Main Visualisations")

DARK_TEXT = "#1F2937"
MUTED_TEXT = "#4B5563"
GRID_COLOR = "#E5E7EB"
FONT_FAMILY = "Arial, sans-serif"

# Shared light-theme legend (horizontal, above chart, Minimal -> Severe)
SHARED_LEGEND = dict(
    title=dict(text="BDI level", font=dict(size=13, color=DARK_TEXT)),
    orientation="h",
    yanchor="bottom",
    y=1.02,
    xanchor="center",
    x=0.5,
    traceorder="normal",
    font=dict(size=12, color=DARK_TEXT),
)

c1, c2 = st.columns(2)

# ------------------------------------------------------------------
# CHART 1: BDI Depression Severity Distribution (Counts & %)
# ------------------------------------------------------------------
dist_df = (
    filtered["bdi_level"]
    .value_counts()
    .reindex(BDI_ORDER, fill_value=0)
    .reset_index()
)
dist_df.columns = ["bdi_level", "count"]
dist_df["pct"] = (dist_df["count"] / n_filt * 100).round(1)

with c1:
    fig_bar = go.Figure()
    for level in BDI_ORDER:
        row = dist_df[dist_df["bdi_level"] == level].iloc[0]
        fig_bar.add_trace(
            go.Bar(
                name=level,
                x=[level],
                y=[row["count"]],
                marker_color=BDI_COLORS[level],
                text=[f"{int(row['count'])} ({row['pct']:.1f}%)"],
                textposition="outside",
                textfont=dict(size=12, color=DARK_TEXT),
                cliponaxis=False,
                hovertemplate=(
                    f"<b>BDI level:</b> {level}<br>"
                    "<b>Students:</b> %{y}<br>"
                    f"<b>Share:</b> {row['pct']:.1f}% (N = {n_filt})<extra></extra>"
                ),
            )
        )

    y_max_c1 = max(dist_df["count"].max() * 1.18, 1)
    fig_bar.update_layout(
        title=dict(
            text=f"BDI Depression Severity Distribution (N = {n_filt})",
            x=0.0,
            xanchor="left",
            font=dict(size=16, color=DARK_TEXT, family=FONT_FAMILY),
            pad=dict(b=12),
        ),
        font=dict(family=FONT_FAMILY, size=12, color=DARK_TEXT),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        legend=SHARED_LEGEND,
        barmode="group",
        bargap=0.25,
        margin=dict(t=105, r=20, b=55, l=55),
        xaxis=dict(
            title=dict(text="BDI level", font=dict(size=13, color=DARK_TEXT)),
            categoryorder="array",
            categoryarray=BDI_ORDER,
            tickfont=dict(size=12, color=DARK_TEXT),
            linecolor=GRID_COLOR,
            showgrid=False,
        ),
        yaxis=dict(
            title=dict(text="Number of Students", font=dict(size=13, color=DARK_TEXT)),
            range=[0, y_max_c1],
            rangemode="tozero",
            tickfont=dict(size=12, color=DARK_TEXT),
            gridcolor=GRID_COLOR,
            zerolinecolor=GRID_COLOR,
        ),
    )
    st.plotly_chart(fig_bar, use_container_width=True)
    st.markdown(
        f'<div class="caption-note" style="background:#FFFFFF; border:1px solid {GRID_COLOR}; '
        f'border-left:4px solid #2171B5; color:{DARK_TEXT};">'
        f"<strong>Sample size:</strong> N = {n_filt}. "
        "<strong>BDI version &amp; cut-offs:</strong> Not specified in the dataset or code "
        "(confirm the exact BDI version and numeric score thresholds from your data source before submission)."
        "</div>",
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------
# CHART 2: 100% Stacked Bar by Academic Year
# ------------------------------------------------------------------
yr_ct = (
    pd.crosstab(filtered["academic_year"], filtered["bdi_level"])
    .reindex(columns=BDI_ORDER, fill_value=0)
    .sort_index()
)
yr_totals = yr_ct.sum(axis=1)
yr_pct = yr_ct.div(yr_totals.replace(0, 1), axis=0) * 100
year_labels = [f"Year {int(y)}" for y in yr_ct.index]

with c2:
    fig_stack = go.Figure()
    for level in BDI_ORDER:
        pct_vals = yr_pct[level].tolist()
        cnt_vals = yr_ct[level].tolist()
        # High-contrast text: dark grey on light blues, white on dark blues
        seg_text_color = DARK_TEXT if level in ("Minimal", "Mild") else "#FFFFFF"
        fig_stack.add_trace(
            go.Bar(
                name=level,
                x=year_labels,
                y=pct_vals,
                customdata=cnt_vals,
                marker_color=BDI_COLORS[level],
                text=[f"{v:.1f}%" if v >= 7.0 else "" for v in pct_vals],
                textposition="inside",
                insidetextanchor="middle",
                textfont=dict(size=11, color=seg_text_color),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    f"<b>BDI level:</b> {level}<br>"
                    "<b>Share:</b> %{y:.1f}%<br>"
                    "<b>Count:</b> %{customdata}<extra></extra>"
                ),
            )
        )

    # Add n = ... above each bar
    for label, total in zip(year_labels, yr_totals.tolist()):
        fig_stack.add_annotation(
            x=label,
            y=101.5,
            text=f"n = {int(total)}",
            showarrow=False,
            yanchor="bottom",
            font=dict(size=12, color=DARK_TEXT, family=FONT_FAMILY),
        )

    fig_stack.update_layout(
        title=dict(
            text=f"Depression Severity by Academic Year (100% Stacked, N = {n_filt})",
            x=0.0,
            xanchor="left",
            font=dict(size=16, color=DARK_TEXT, family=FONT_FAMILY),
            pad=dict(b=12),
        ),
        font=dict(family=FONT_FAMILY, size=12, color=DARK_TEXT),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        legend=SHARED_LEGEND,
        barmode="stack",
        bargap=0.25,
        margin=dict(t=105, r=20, b=55, l=55),
        xaxis=dict(
            title=dict(text="Academic Year", font=dict(size=13, color=DARK_TEXT)),
            categoryorder="array",
            categoryarray=year_labels,
            tickfont=dict(size=12, color=DARK_TEXT),
            linecolor=GRID_COLOR,
            showgrid=False,
        ),
        yaxis=dict(
            title=dict(text="Percentage of Students (%)", font=dict(size=13, color=DARK_TEXT)),
            range=[0, 112],
            rangemode="tozero",
            tickvals=[0, 20, 40, 60, 80, 100],
            ticktext=["0%", "20%", "40%", "60%", "80%", "100%"],
            tickfont=dict(size=12, color=DARK_TEXT),
            gridcolor=GRID_COLOR,
            zerolinecolor=GRID_COLOR,
        ),
    )
    st.plotly_chart(fig_stack, use_container_width=True)

    chi = chi_square_summary(filtered, "academic_year", "bdi_level")
    if chi["valid"]:
        st.markdown(
            f'<div class="caption-note" style="background:#FFFFFF; border:1px solid {GRID_COLOR}; '
            f'border-left:4px solid #2171B5; color:{DARK_TEXT};">'
            "No statistically significant association between academic year and severity "
            f"(chi-square, p = {chi['p_value']:.3f})."
            "</div>",
            unsafe_allow_html=True,
        )
