"""CISym abstract figure (fig:result): living-room return, one row, from the ORIGINAL 848x480 generations (2026-11-30).
Same tiles and style as the CVPR main paper's Fig. 8 (TokenSteer_CVPR/fig_scripts/make_fig_memory_1row.py, which crops
the 424x240 comparison video; that paper figure is frozen and not touched here). Images are embedded unresampled
(interpolation='none' in a vector PDF), so they print at full source resolution. A small red arrow on every tile marks
the fireplace, where the memory arms differ most.
  python make_fig_memory.py  -> fig_memory_hd.pdf (+ png preview)
"""
import os
import sys

import imageio.v2 as iio
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

VA = '/scratch/gilbreth/lwickrem/VideoAR'
sys.path.insert(0, VA + '/TokenSteer_CVPR/fig_scripts')
sys.path.insert(0, VA + '/geometry_control_exps')
from _common import paper_style  # noqa: E402
from make_prior_cache_comparison_videos import real_return  # noqa: E402

SID = '76621f74252ed3cf'
OUTS = f'{VA}/InfinityStar/validation_outputs/line2_revisit_memory/prior_cache/phase1_same_scene/outputs/{SID}/{SID}__s42__'
REAL = f'{VA}/geometry_control_exps/re10k_videos_heldout/{SID}.mp4'
FI = 40                                   # return frame index at t = 2.5 s (16 fps), as in the paper figure
TILES = [('real return', None), ('no memory', 'baseline'), ('88 KB, plain read', 'reencode_k10a11_m10'),
         ('88 KB + redraw', 'regen_k10a11_m10'), ('full ~1 MB', 'reencode_full_m10')]
MEM, RED = '#009E73', '#D62728'
ARROW = (0.66, 0.36)                      # arrow tip (fraction of tile width, height from top): the fireplace
HERE = os.path.dirname(os.path.abspath(__file__))


def frames():
    out = []
    for lab, arm in TILES:
        if arm is None:
            out.append(real_return(REAL)[FI])
        else:
            r = iio.get_reader(OUTS + arm + '.mp4'); out.append(r.get_data(FI)); r.close()
    return out


def main():
    paper_style(7)
    W, gap, head, lm = 6.875, 0.04, 0.13, 0.005
    tw = (W - 2 * lm - 4 * gap) / 5
    th = tw * 480 / 848
    H = th + head + 0.01
    fig = plt.figure(figsize=(W, H))
    for k, ((lab, _), im) in enumerate(zip(TILES, frames())):
        ax = fig.add_axes([(lm + k * (tw + gap)) / W, 0.005 / H, tw / W, th / H])
        ax.imshow(im, aspect='auto', interpolation='none'); ax.set_xticks([]); ax.set_yticks([])
        h, w = im.shape[:2]
        tip = (ARROW[0] * w, ARROW[1] * h)
        ax.annotate('', xy=tip, xytext=(tip[0] + 0.13 * w, tip[1] - 0.20 * h),
                    arrowprops=dict(arrowstyle='-|>,head_length=0.35,head_width=0.18', color=RED, lw=1.1,
                                    shrinkA=0, shrinkB=0))
        ours = 'redraw' in lab
        for sp in ax.spines.values():
            sp.set_linewidth(1.4 if ours else 0.4); sp.set_color(MEM if ours else '#888888')
        ax.set_title(lab, fontsize=7, pad=2.5, fontweight='bold' if ours else 'normal')
    out = os.path.join(HERE, 'fig_memory_hd.pdf')
    fig.savefig(out, facecolor='white')
    fig.savefig(out.replace('.pdf', '_preview.png'), dpi=300, facecolor='white')
    print('wrote', out, f'{W:.3f} x {H:.3f} in')


if __name__ == '__main__':
    main()
