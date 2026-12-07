"""Apply the frozen contact-free filters to the neutral time-8/16 pair."""
import importlib.util
import json
import math
from pathlib import Path
import sys


def apply(summary, raw, library):
    if summary['ensemble']!='center-neutral-heated-s8' or summary['target']!='cube8':
        raise ValueError('Expected native neutral heated 8-cube summary')
    if not summary['qualifies']:
        return {'qualified':False,'reason':'sampling or purity-dominance gate failed'}
    spec=importlib.util.spec_from_file_location('edge_filters',library)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    short,long=module.load_native(raw)
    result=module.analyze(8,long,short,2,[],summary['pooled']['lower_P'])
    windows=result['windows']
    first=[(k,v) for k,v in windows.items() if v['distinct_rank_upper']==1 and v['single_line_weight_lower']>0]
    return {'qualified':True,'source_T':16,'neutral':True,'result':result,
            'windows_identifying_lowest':dict(first)}


if __name__=='__main__':
    s,raw,lib=sys.argv[1:]
    print(json.dumps(apply(json.loads(Path(s).read_text()),Path(raw),Path(lib)),indent=2,allow_nan=False))
