from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
from graphviz import Digraph
from textwrap import fill

# Input tables and output folder are relative to the repository root.
root = Path(__file__).resolve().parent.parent
data = root / 'data'
output = root / 'figures'
output.mkdir(exist_ok=True)



taxonomy = pd.read_csv(data / 'taxonomy.csv')
coverage = pd.read_csv(data / 'documented_coverage.csv')
problems = pd.read_csv(data / 'documented_open_problems.csv')

families = (taxonomy[['Primary code', 'Primary category']]
            .drop_duplicates().sort_values('Primary code'))
order = families['Primary category'].tolist()
labels = [fill(name.title(), 26) for name in order]

# Figure 1: taxonomy, without study counts.
dot = Digraph('Taxonomy')
dot.attr(rankdir='LR', bgcolor='white', ranksep='0.6', nodesep='0.25', dpi='300')
dot.attr('node', shape='box', style='rounded,filled', fontname='Helvetica',
         fontsize='12', margin='0.18,0.12')
dot.attr('edge', color='#64748B', arrowhead='none')
dot.node('root', 'Visual Sim-to-Real\nTransfer', fillcolor='#234E70', fontcolor='white')
for _, row in families.iterrows():
    code = row['Primary code']
    dot.node(code, fill(row['Primary category'].title(), 30),
             fillcolor='#E8F1F8', color='#527A99')
    dot.edge('root', code)
for extension in ['pdf', 'png']:
    dot.render(str(output / 'figure1_taxonomy'), format=extension, cleanup=True)

# Missing combinations remain NaN: no documented positive evidence in these inputs.
def matrix(table, column, column_order):
    if not set(table['Methodological family']).issubset(order):
        raise ValueError('Unexpected methodological family in figure data')
    if table.duplicated(['Methodological family', column]).any():
        raise ValueError('Duplicate family/category rows in figure data')
    if set(table[column]) != set(column_order):
        raise ValueError('Unexpected or missing evidence label in figure data')
    return (table.pivot(index='Methodological family', columns=column,
                        values='Supporting studies')
            .reindex(index=order, columns=column_order))


def save(fig, name):
    fig.savefig(output / f'{name}.pdf', bbox_inches='tight')
    fig.savefig(output / f'{name}.png', dpi=300, bbox_inches='tight')
    plt.close(fig)


plt.rcParams.update({'font.size': 10, 'pdf.fonttype': 42, 'figure.facecolor': 'white'})

# Figure 2: only capabilities with documented positive evidence are plotted.
capabilities = {
    'Unseen objects': 'Unseen\nobjects',
    'Unseen environments / scenes': 'Unseen\nenvironments',
    'Viewpoint / camera pose changes': 'Viewpoint /\ncamera pose',
    'Visual appearance / lighting / occlusion': 'Appearance /\nlighting /\nocclusion',
    'Cross-embodiment / hardware variation': 'Embodiment /\nhardware',
    'Zero-shot real-robot policy transfer': 'Zero-shot\nreal-robot\ntransfer',
    'Limited real-data adaptation': 'Limited real-\ndata adaptation',
    'Deployment-time adaptation': 'Deployment-\ntime adaptation',
    'Continual cross-task adaptation': 'Continual cross-\ntask adaptation',
}
coverage_grid = matrix(coverage, 'Capability', list(capabilities))
fig, ax = plt.subplots(figsize=(13.5, 5.5))
for i, row in enumerate(coverage_grid.to_numpy()):
    for j, value in enumerate(row):
        if pd.notna(value):
            ax.scatter(j, i, s=180 * value, color='#397CA5', zorder=3)
            ax.text(j, i, str(int(value)), ha='center', va='center', color='white', zorder=4)
ax.set_xticks(range(len(capabilities)), list(capabilities.values()), fontsize=8.5, rotation=0, ha='center')
ax.set_yticks(range(len(order)), labels)
ax.set_xlim(-0.5, len(capabilities)-0.5)
ax.set_ylim(len(order)-0.5, -0.5)
ax.set_axisbelow(True)
ax.grid(color='#E8E8E8', linewidth=0.7)
ax.tick_params(length=0)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.set_xlabel('Generalization and Adaptation Capabilities', labelpad=12)
for value in sorted(coverage['Supporting studies'].unique()):
    ax.scatter([], [], s=180*value, color='#397CA5', label=str(value))
ax.legend(title='Supporting Studies', loc='lower center', bbox_to_anchor=(0.5, 1.02),
          ncol=3, frameon=False)
fig.tight_layout()
fig.subplots_adjust(bottom=0.23)
save(fig, 'figure2_research_coverage')

# Figure 3: heatmap of documented research challenges.
challenges = {
    'Robust and interaction-aware perception': 'Robust and\ninteraction-aware\nperception',
    'Generalization and scalable interaction': 'Generalization\nand scalable\ninteraction',
    'Physical / temporal simulation consistency': 'Physical / temporal\nsimulation\nconsistency',
    'Autonomous continual adaptation': 'Autonomous\ncontinual\nadaptation',
    'Foundation-model reliability': 'Foundation-\nmodel reliability',
}
problem_grid = matrix(problems, 'Open problem', list(challenges))
values = problem_grid.to_numpy()
maximum = int(problems['Supporting studies'].max())
cmap = plt.get_cmap('Oranges', maximum+2).copy()
cmap.set_bad('white')
norm = BoundaryNorm(np.arange(0.5, maximum+1.5), cmap.N)
fig, ax = plt.subplots(figsize=(11, 5.5))
image = ax.imshow(np.ma.masked_invalid(values), cmap=cmap, norm=norm, aspect='auto')
for i, row in enumerate(values):
    for j, value in enumerate(row):
        if pd.notna(value):
            ax.text(j, i, str(int(value)), ha='center', va='center',
                    color='white' if value == maximum and maximum > 1 else '#202020')
ax.set_xticks(range(len(challenges)), list(challenges.values()), fontsize=8.5, rotation=0, ha='center')
ax.set_yticks(range(len(order)), labels)
ax.set_xticks(np.arange(-0.5, len(challenges), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(order), 1), minor=True)
ax.grid(which='minor', color='#DDDDDD', linewidth=0.7)
ax.tick_params(which='both', length=0)
for spine in ax.spines.values():
    spine.set_visible(False)
bar = fig.colorbar(image, ax=ax, ticks=range(1, maximum+1), shrink=0.85)
bar.set_label('Supporting Studies')
ax.set_xlabel('Open Research Challenges', labelpad=12)
fig.tight_layout()
fig.subplots_adjust(bottom=0.23)
save(fig, 'figure3_open_problems')

print(f'Figures saved in {output}')
print(f'Coverage paper–capability associations: {coverage["Supporting studies"].sum()}')
print(f'Open-problem paper–challenge associations: {problems["Supporting studies"].sum()}')
