"""Shared loader for the relayer1_* scripts (the re-reading of 3 December 2026 after the layer-1 rerun).

Usage in a script: `from relayer1_common import *`. `load(path)` returns the static (layer 1), trained (layer 2)
and attention (check B) fits of one planted_head_checks_rerun.json. NEW is the page's JSON at commit 076cf76;
OLD is the JSON at commit 9fa9515, which the original reading used, written out with
`git show 9fa9515:docs/generated/planted_head_checks_rerun.json > <file>` and named by the environment variable
RELAYER1_OLD_JSON.
"""
import collections, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NEW_PATH = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'generated', 'planted_head_checks_rerun.json'))
OLD_PATH = os.environ.get('RELAYER1_OLD_JSON')
REF = 'b: log_candidates, uniform, P_cancels'


def load(path):
    J = json.load(open(path))
    R = J['runs']
    ST = sorted([r for r in R if r.get('layer') == 'static'], key=lambda r: (r['num_training'], r['seed']))
    TR = [r for r in R if r.get('layer') == 'trained']
    AT = [r for r in R if r.get('check') == 'attention']
    return J, ST, TR, AT


def static(ST, n):
    return [r for r in ST if r['num_training'] == n]
