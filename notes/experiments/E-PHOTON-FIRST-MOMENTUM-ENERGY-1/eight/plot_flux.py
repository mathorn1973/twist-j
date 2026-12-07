"""Plot physical endpoint events and reconstructed winding rates from compact data."""
import argparse
import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

STARTS = ('cold', 'hot', 'winding01', 'winding03')
LABELS = ('Chladný', 'Horký', 'Vinutí +01', 'Vinutí +03')


def plot(experiment, output):
    native = experiment/'sheets-eight/results'
    joined = json.loads((experiment/'joined/results/T8.json').read_text())
    bias = json.loads((experiment/'eight/results/long-biased/T8.json').read_text())
    if not (joined['gate'] == bias['gate'] == 'PASS'):
        raise ValueError('A winding reconstruction failed its controls')
    fig, (events, rates) = plt.subplots(1,2,figsize=(10.5,3.8),width_ratios=(1.7,1))
    fig.subplots_adjust(left=.10,right=.97,bottom=.25,top=.81,wspace=.14)
    fig.suptitle('Celkový magnetický tok na prostorové krychli 8³, T = 8',fontsize=16,y=.98)
    colors = ('#116d87', '#ba5422')
    for i,start in enumerate(STARTS):
        with (native/f'L8-T8-{start}-journeys.tsv').open() as f:
            rows = list(csv.DictReader(f,delimiter='\t'))
        for high,color,symbol,offset in ((1,colors[0],'^',-.12),(0,colors[1],'v',.12)):
            xp = [(int(row['segment'])/8-8192)/1000 for row in rows if int(row['return']) == high]
            events.scatter(xp,[i+offset]*len(xp),color=color,marker=symbol,s=34,zorder=3)
        rates.scatter(1e5*joined['tail'][i][0],i-.08,color='#116d87',s=44,zorder=3)
        rates.scatter(1e5*bias['spatial_high'][i],i+.08,color='#ae3e66',marker='D',s=35,zorder=3)
    for ax in (events,rates):
        ax.set_ylim(3.5,-.5)
        ax.set_yticks(range(4))
        ax.grid(axis='x',color='#dce1e3',lw=.7)
        for j in range(4):
            ax.axhline(j,color='#eceded',lw=.7,zorder=0)
        ax.spines[['top','right']].set_visible(False)
    events.set_yticklabels(LABELS)
    events.set(xlim=(-1.5,132.5), xlabel='Tisíce měřicích cyklů', title='Návraty do původní soustavy')
    events.legend([Line2D([],[],marker='^',color=colors[0],ls=''),Line2D([],[],marker='v',color=colors[1],ls='')],
                  ['Malý → silný tok','Silný → malý tok'],loc='upper left',bbox_to_anchor=(0,-.23),frameon=False,ncol=2,fontsize=9)
    rates.set_yticklabels([])
    rates.set(xlim=(0,6.2),xlabel='Případy na 100 000 konfigurací',title='Pravděpodobnost silného toku')
    rates.legend([Line2D([],[],marker='o',color='#116d87',ls=''),Line2D([],[],marker='D',color='#ae3e66',ls='')],
                 ['Spojená metoda','Samostatná okna'],loc='upper left',bbox_to_anchor=(-.03,-.23),frameon=False,ncol=2,fontsize=9)
    fig.savefig(output,dpi=200,bbox_inches='tight',facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    plot(Path(__file__).resolve().parent.parent,parser.parse_args().output)
