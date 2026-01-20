import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots

cmap_cv = plt.cm.coolwarm
cmap_data = plt.cm.Paired


def write_figures_to_html(figs, filename):
    with open(filename, 'w') as file:
        file.write("<html><head></head><body>" + "\n")
        file.write("<div>")
        for fig in figs:
            file.write("<button onclick=\"swipe({})\">{}</button>".format(figs.index(fig), figs.index(fig)))
        file.write("</div>")
        file.write("<script type='text/javascript'>" + "\n" +
        "document.addEventListener(\"DOMContentLoaded\", function(event) {" + "\n" +
            "var target = document.body.children;" + "\n" +
            "var figs = []" + "\n" +
            "for (let i = 1; i < target.length; i++) {" + "\n" +
                "const element = target[i];" + "\n" +
                "if(element.tagName === 'DIV') {" + "\n" +
                    "figs.push(element)" + "\n" +
                "}" + "\n" +
            "}" + "\n" +
            "for (let j = 0; j < figs.length; j++) {" + "\n" +
                "const element = figs[j];" + "\n" +
                "element.style = \"display:none;\"" + "\n" +
            "}" + "\n" +
            "figs[0].style = \"display:block\";" + "\n" +
        "});" + "\n" +
        "function swipe(farmland_id) {" + "\n" +
            "var target = document.body.children;" + "\n" +
            "var figs = []" + "\n" +
            "for (let i = 1; i < target.length; i++) {" + "\n" +
                "const element = target[i];" + "\n" +
                "if(element.tagName === 'DIV') {" + "\n" +
                    "figs.push(element)" + "\n" +
                "}" + "\n" +
            "}" + "\n" +
            "for (let j = 0; j < figs.length; j++) {" + "\n" +
                "const element = figs[j];" + "\n" +
                "element.style = \"display:none;\"" + "\n" +
            "}" + "\n" +
            "figs[farmland_id].style = \"display:block;\"" + "\n" +
        "}" + "\n" +
        "</script>")
        for fig in figs:
            inner_html = fig.to_html().split('<body>')[1].split('</body>')[0]
            file.write(inner_html)
        file.write("</body></html>" + "\n")

def plot_backtesting(x_index, x_test, y_test, y_pred, farmland_id, metrics, size):
    py_cit = pd.Series(x_test[:,2*size:3*size].reshape(-1))
    py_pred = pd.Series(y_pred.reshape(-1))
    py_test = pd.Series(y_test.reshape(-1))
    
    current = farmland_id
    fig = make_subplots(rows=2, cols=1, vertical_spacing=0.2, shared_xaxes=True, subplot_titles=['Ground-truth vs Prediction', 'Irrigation volume'])

    fig.add_trace(go.Scatter(x=x_index, y=py_test.values, mode='lines', name='ground-truth', line=dict(width=4)), row=1, col=1)
    fig.add_trace(go.Scatter(x=x_index, y=py_pred.values, mode='lines', name='prediction', line_color='black', line=dict(width=2)), row=1, col=1)
    fig.add_trace(go.Scatter(x=x_index, y=py_cit.values, mode='lines+markers', name='irrigation', line_color='green', line=dict(width=2)), row=2, col=1)
    
    fig.update_layout({'xaxis{}_rangeslider_visible'.format(1):True, 'xaxis{}_rangeslider_thickness'.format(1):0.05})
    fig.update_layout({'xaxis{}_rangeslider_visible'.format(2):True, 'xaxis{}_rangeslider_thickness'.format(2):0.05})

    metrics_text = " | ".join([f"<u>{k}</u>: {v:.2f}" if k != 'CV split index' else f"<u>{k}</u>: {v}" for k, v in metrics])

    fig.update_layout(height=800, title_text="<b>Backtesting predictions {}</b>".format(current), title_subtitle_text=metrics_text, template='seaborn', showlegend=False)

    # Add range slider
    fig.update_layout(
        xaxis=dict(
            autorange=True,
            rangeslider=dict(
                autorange=True,
            ),
            type="date"
        ),      
    )

    return fig

def plot_cv_indices(cv, X, y, group, ax, n_splits, lw=10):
    """Generates a plot of the cross-validation indices.
    This function visualizes the training and testing indices for each
    cross-validation split. It uses different colors to represent the
    training and testing samples, as well as the data classes and groups.

    Args:
        cv (KFold): K-Fold cross-validator.
        X (Matrix): X data.
        y (Matrix): y data.
        group (List[str]): Group labels for the samples.
        ax (Matplotlib Axes): Return value of fig.subplots.
        n_splits (int): Number of folds used in cv.
        lw (int, optional): Matplotlib line width. Defaults to 10.

    Returns:
        ax (Matplotlib Axes): Figure axes object. Could be used to make 
        further modifications to the plot.
    """
    use_groups = "Group" in type(cv).__name__
    groups = group if use_groups else None
    # Generate the training/testing visualizations for each CV split
    for ii, (tr, tt) in enumerate(cv.split(X=X, y=y, groups=groups)):
        # Fill in indices with the training/test groups
        indices = np.array([np.nan] * len(X))
        indices[tt] = 1
        indices[tr] = 0

        # Visualize the results
        ax.scatter(
            range(len(indices)),
            [ii + 0.5] * len(indices),
            c=indices,
            marker="_",
            lw=lw,
            cmap=cmap_cv,
            vmin=-0.2,
            vmax=1.2,
        )

    # Plot the data classes and groups at the end
    ax.scatter(
        range(len(X)), [ii + 1.5] * len(X), c=group, marker="_", lw=lw, cmap=cmap_data
    )

    # Formatting
    yticklabels = list(range(n_splits)) + ["group"]
    ax.set(
        yticks=np.arange(n_splits + 1) + 0.5,
        yticklabels=yticklabels,
        xlabel="Sample index",
        ylabel="CV iteration",
        ylim=[n_splits + 1.2, -0.2],
    )
    ax.set_title("{}".format(type(cv).__name__), fontsize=15)
    return ax